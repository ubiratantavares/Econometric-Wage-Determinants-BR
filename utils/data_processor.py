import pandas as pd
from typing import Optional, List

class DataProcessor:

    def __init__(self, data: Optional[pd.DataFrame]):
        if data is None:
            raise ValueError("O DataFrame não foi carregado.")
        self.data = data

    def preprocess_data(self) -> pd.DataFrame:
        df = self.data.copy()

        # criando uma nova feature: "idade2"
        df.loc[:, "idade2"] = df["idade"] ** 2

        # removendo apenas NaN da variável dependente
        df_processed = df.dropna(subset=["logsalh"]).copy()

        # imputacao por categoria exclusiva (variáveis esplicativas)
        imputation_cols = ["instrucao", 'ramo', 'nao_branco']

        for col in imputation_cols:
            if df_processed[col].isnull().any():
                # substitui os NaNs por uma nova categoria "NaN_MISSING"
                df_processed.loc[:, col] = df_processed[col].fillna(f"{col}_NaN")

        # define as variáveis para o modelo preditivo
        required_cols_for_model: List[str] = [
            "logsalh", "idade", "idade2", "mulher", "n_pess_dom", "instrucao", "ramo",
            "rm", "nao_branco", "urbano", "pess_ocup", "form"]
        df_final = df_processed[required_cols_for_model].copy()
        categorical_cols: List[str] = ['instrucao', 'ramo', 'mulher', 'rm', 'nao_branco', 'urbano', 'form']

        for col in categorical_cols:
            numeric_series = pd.to_numeric(df_final[col], errors='coerce')

            if not numeric_series.isna().all():
                df_final.loc[:, col] = numeric_series.astype(pd.Int64Dtype())
            else:
                df_final.loc[:, col] = df_final[col].astype(str)
        df_final = df_final.reset_index(drop=True)
        return df_final

