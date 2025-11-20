from typing import Dict, Any
from statsmodels.regression.linear_model import RegressionResultsWrapper
from models.q4_model import Q4BreuschPaganTest
from views.q4_view import Q4BreuschPaganTestView

class Q4BreuschPaganTestController:
    """
    Orquestra a resolução da Questão 4 (Teste de Heterocedasticidade).
    """

    def __init__(self, q2_results: RegressionResultsWrapper):
        self.q2_results = q2_results

    def execute(self) -> Dict[str, Any]:
        """
        Executa o fluxo: Teste BP -> Visualização.
        """
        # 1. Model: Realizar o teste
        tester = Q4BreuschPaganTest(self.q2_results)
        test_results = tester.perform_test()

        # 2. View: Exibir resultados e interpretação
        Q4BreuschPaganTestView.display_results(test_results)

        return {'Q4_BreuschPagan': test_results}
