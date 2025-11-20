from abc import ABC, abstractmethod
import pandas as pd
from statsmodels.regression.linear_model import RegressionResultsWrapper

class IModelEstimator(ABC):

    def __init__(self, formula: str, data: pd.DataFrame):
        self.formula = formula
        self.data = data

    @abstractmethod
    def fit(self):
        raise NotImplementedError
