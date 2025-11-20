import pandas as pd
from typing import Any
import statsmodels.formula.api as smf
from models.model_estimator import IModelEstimator


class Q2FullOLSModel(IModelEstimator):
    """
    Classe responsável por estimar o modelo de regressão linear múltipla (MRLM) completo.
    """

    def __init__(self, data: pd.DataFrame):
        # Fórmula do modelo completo com base nas informações do arquivo da atividade prática
        formula = 'logsalh ~ idade + idade2 + mulher + C(instrucao) + C(ramo) + rm + nao_branco + urbano + form'

        # chamando o construtor da classe base
        super().__init__(formula=formula, data=data)

    def fit(self):
        """
        ajusta o modelo OLS completo e retorna uma lista contendo a instância do modelo
        e o objeto de resultados ajustados.
        """

        # cria o objeto do modelo OLS (instância)
        model = smf.ols(self.formula, data=self.data)

        # ajusta o modelo (estima os coeficientes MQO)
        results = model.fit()

        return results