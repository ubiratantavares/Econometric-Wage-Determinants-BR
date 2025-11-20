from typing import Dict, Union
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.regression.linear_model import RegressionResultsWrapper

class Q4BreuschPaganTest:
    """
    Classe responsável por realizar o teste de heterocedasticidade de Breusch-Pagan.
    """

    def __init__(self, model_results: RegressionResultsWrapper):
        """
        Args:
            model_results: O objeto de resultados do Statsmodels (vindo da Q2).
        """
        self.results = model_results

    def perform_test(self) -> Dict[str, float]:
        """
        Executa o teste de Breusch-Pagan.
        
        Retorna:
            Dict com as estatísticas do teste:
            - lm_stat: Multiplicador de Lagrange (Lagrange Multiplier statistic)
            - lm_pvalue: p-valor do teste LM
            - f_stat: Estatística F do teste
            - f_pvalue: p-valor do teste F
        """
        # Obtém os resíduos e as variáveis exógenas (X) do modelo ajustado
        resid = self.results.resid
        exog = self.results.model.exog
        
        # Realiza o teste
        lm_stat, lm_pvalue, f_stat, f_pvalue = het_breuschpagan(resid, exog)
        
        return {
            "lm_stat": lm_stat,
            "lm_pvalue": lm_pvalue,
            "f_stat": f_stat,
            "f_pvalue": f_pvalue
        }
