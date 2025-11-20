import statsmodels.formula.api as smf
import pandas as pd
from models.model_estimator import IModelEstimator

class Q1SimpleOLSModel(IModelEstimator):

    def __init__(self, data:pd.DataFrame):
        formula = 'logsalh ~ C(instrucao)'
        super().__init__(formula=formula, data=data)

    def fit(self):
        model = smf.ols(self.formula, data=self.data)
        results = model.fit()
        return results