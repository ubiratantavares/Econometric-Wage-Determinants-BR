import pandas as pd
from typing import Optional, Dict, Any
from statsmodels.regression.linear_model import RegressionResultsWrapper

from models.q2_model import Q2FullOLSModel
from views.q2_view import Q2FullOLSView

class Q2FullOLSController:
    """
    Esta classe orquestra a execução, estimação e visualização da Questão 2 (Regressão Linear Completa).
    """

    def __init__(self, df_processed: pd.DataFrame, q1_results: Optional[RegressionResultsWrapper] = None):
        """
        inicializa o Controller da Q2 com o DataFrame limpo e processado.
        """
        self.df_processed = df_processed
        self.q1_results = q1_results
        self.model = None
        self.results: Optional[RegressionResultsWrapper] = None

    def execute(self) -> Dict[str, Any]:
            print("\n" + "="*70)
            print("INICIANDO EXECUÇÃO: QUESTÃO 2 (REGRESSÃO MÚLTIPLA)")
            print("="*70)

            q2_model = Q2FullOLSModel(self.df_processed)
            results = q2_model.fit()
         
            # criando a visualização com os resultados e interpretações
            Q2FullOLSView.display_results(results, self.q1_results)

            # 3. RETORNO CRUCIAL
            return {'Q2_OLS_Full': results}