from typing import Dict, Any
from statsmodels.regression.linear_model import RegressionResultsWrapper
from models.q3_model import Q3LifeCycleCalculator
from views.q3_view import Q3LifeCycleView

class Q3LifeCycleController:
    """
    CLASSE CONTROLLER: Orquestra a resolução da Questão 3.
    """

    def __init__(self, q2_results: RegressionResultsWrapper):
        self.q2_results = q2_results
        

    def execute(self) -> Dict[str, Any]:
        """
        Executa o fluxo: Extração de Coeficientes -> Cálculo -> Visualização.
        """
        # 1. Model: Realizar cálculos
        calculator = Q3LifeCycleCalculator(self.q2_results)
        lifecycle_data = calculator.calculate_peak_age()

        # 2. View: Exibir interpretação
        Q3LifeCycleView.display_results(lifecycle_data)

        return {'Q3_LifeCycle': lifecycle_data}
