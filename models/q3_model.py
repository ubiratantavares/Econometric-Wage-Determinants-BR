from statsmodels.regression.linear_model import RegressionResultsWrapper
from typing import Dict, Union, Tuple

class Q3LifeCycleCalculator:
    """
    CLASSE MODEL (SRP): Responsável exclusivamente pela lógica de cálculo 
    do Ciclo de Vida e Idade de Rendimento Máximo baseada em um modelo já ajustado.
    """

    def __init__(self, model_results: RegressionResultsWrapper):
        """
        Args:
            model_results: O objeto de resultados do Statsmodels (vindo da Q2).
        """
        self.results = model_results

    def calculate_peak_age(self) -> Dict[str, Union[float, str]]:
        """
        Calcula o ponto de máximo da função quadrática de salário.
        Fórmula: Age_max = -beta1 / (2 * beta2)
        """
        try:
            # Tenta recuperar os coeficientes. 
            # O nome depende de como a fórmula foi escrita (idade2 ou I(idade**2))
            beta_idade = self.results.params.get('idade')
            
            # Verifica variações comuns de nome para o termo quadrático
            beta_idade2 = self.results.params.get('idade2')
            if beta_idade2 is None:
                beta_idade2 = self.results.params.get('idade2')

            if beta_idade is None or beta_idade2 is None:
                raise ValueError("Coeficientes de 'idade' ou 'idade2' não encontrados no modelo.")

            # Verifica a forma da curva (Côncava ou Convexa)
            shape = "Côncava (U Invertido)" if beta_idade2 < 0 else "Convexa (U)"

            # Cálculo do vértice da parábola (Ponto de Máximo ou Mínimo)
            # Derivada de b1*Age + b2*Age^2 em relação a Age = b1 + 2*b2*Age = 0
            peak_age = -beta_idade / (2 * beta_idade2)

            return {
                "beta_idade": beta_idade,
                "beta_idade2": beta_idade2,
                "shape": shape,
                "peak_age": peak_age
            }

        except Exception as e:
            raise ValueError(f"Erro ao calcular ciclo de vida: {e}")