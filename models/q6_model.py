import pandas as pd
import numpy as np
from typing import Dict, Union
from statsmodels.regression.linear_model import RegressionResultsWrapper

class Q6PredictionModel:
    """
    Classe responsável por realizar previsões com base no modelo ajustado (Q2).
    """

    def __init__(self, model_results: RegressionResultsWrapper):
        """
        Args:
            model_results: O objeto de resultados do modelo de regressão múltipla (Q2).
        """
        self.results = model_results

    def predict_wage(self, profile: Dict[str, Union[int, float]]) -> Dict[str, float]:
        """
        Realiza a previsão do salário-hora para um perfil específico.

        Args:
            profile: Dicionário com as características do indivíduo.
                     Ex: {'idade': 30, 'mulher': 1, ...}

        Returns:
            Dict contendo:
            - log_wage_pred: Logaritmo do salário previsto.
            - wage_pred: Salário-hora previsto (exp(log_wage)).
        """
        # Cria um DataFrame com uma única linha contendo o perfil
        df_profile = pd.DataFrame([profile])

        # Feature Engineering: Garante que idade2 exista se idade for fornecida
        if 'idade' in profile and 'idade2' not in profile:
            df_profile['idade2'] = df_profile['idade'] ** 2

        # Realiza a previsão do log do salário
        # O statsmodels lida automaticamente com as transformações C() se os tipos estiverem corretos
        log_wage_pred = self.results.predict(df_profile)[0]

        # Reverte o log para obter o salário em reais
        wage_pred = np.exp(log_wage_pred)

        return {
            "log_wage_pred": log_wage_pred,
            "wage_pred": wage_pred
        }
