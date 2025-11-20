import pandas as pd
from typing import Dict, Any, Optional
from statsmodels.regression.linear_model import RegressionResultsWrapper

from models.q5_model import Q5RobustModel
from views.q5_view import Q5RobustView

class Q5RobustController:
    """
    CLASSE CONTROLLER: Orquestra a resolução da Questão 5 (Erros-Padrão Robustos).
    """

    def __init__(self, df_processed: pd.DataFrame, q2_results: Optional[RegressionResultsWrapper] = None):
        """
        Args:
            df_processed: DataFrame com os dados processados.
            q2_results: Resultados do modelo tradicional (Q2) para comparação.
        """
        self.df_processed = df_processed
        self.q2_results = q2_results

    def execute(self) -> Dict[str, Any]:
        """
        Executa o fluxo: Estimação Robusta -> Visualização Comparativa.
        """
        print("\n" + "="*70)
        print("INICIANDO EXECUÇÃO: QUESTÃO 5 (ERROS-PADRÃO ROBUSTOS)")
        print("="*70)

        # 1. Model: Estimar modelo com erros robustos
        model = Q5RobustModel(self.df_processed)
        robust_results = model.fit()

        # 2. View: Exibir resultados e comparação
        Q5RobustView.display_results(robust_results, self.q2_results)

        return {'Q5_Robust': robust_results}
