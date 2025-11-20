import pandas as pd
from typing import Optional, Dict, Any
from statsmodels.regression.linear_model import RegressionResultsWrapper

from models.q1_model import Q1SimpleOLSModel
from views.q1_view import Q1SimpleOLSView

class Q1SimpleOLSController:
    """
    Esta classe orquestra a execução, estimação e visualização da Questão 1 (Regressão Linear Simples).
    """

    def __init__(self, df_processed: pd.DataFrame):
        """
        inicializa o Controller da Q1 com o DataFrame limpo e processado.
        """
        self.df_processed = df_processed
        self.model = None
        self.results: Optional[RegressionResultsWrapper] = None

    def execute(self) -> Dict[str, Any]:
            print("\n" + "="*70)
            print("INICIANDO EXECUÇÃO: QUESTÃO 1 (REGRESSÃO SIMPLES)")
            print("="*70)

            # 1. Modelagem
            q1_model = Q1SimpleOLSModel(self.df_processed)
            # O método fit() retorna [model, results] conforme sua refatoração anterior
            results = q1_model.fit() 

            # 2. Visualização
            Q1SimpleOLSView.display_results(results)
            
            print("-" * 70)

            # 3. RETORNO CRUCIAL (Correção do erro NoneType)
            return {'Q1_OLS_Simple': results}
