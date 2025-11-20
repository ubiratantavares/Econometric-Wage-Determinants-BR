import pandas as pd
import os
from typing import Optional, Any
import pyreadr

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

class DataLoader:

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.data: Optional[pd.DataFrame] = None

    def load_data(self) -> pd.DataFrame:
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Erro: Arquivo não encontraddo no caminho {self.file_path}")

        try:
            read_result: dict[str, Any] = pyreadr.read_r(self.file_path)

            df_name: str = list(read_result.keys())[0]
            self.data = read_result[df_name]

            print(f"Dados da PNADc de MG carregados com sucesso.\nTotal de {self.data.shape[0]} linhas e {self.data.shape[1]} colunas.")

            return self.data
        except Exception as e:
            raise IOError(f"Erro ao tentar ler o arquivo RData: {e}")

