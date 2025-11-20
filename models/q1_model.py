import statsmodels.formula.api as smf
import pandas as pd
from statsmodels.regression.linear_model import RegressionResultsWrapper

from model_estimator import IModelEstimator

class Q1SimpleOLSModel(IModelEstimator):

    def __init__(self, data:pd.DataFrame):
        simple_formula = 'logsalh ~ C(intrucao)'
        super().__init__(formula=simple_formula, data=data)

    def fit(self) -> RegressionResultsWrapper:
        print("\n--- Executando Estimação: Q1 Regressão Simples ---")
        model = smf.ols(self.formula, data=self.data)
        results = model.fit()
        print(f"Estimação OLS Simples concluída. Fórmulas: {self.formula}")
        return results