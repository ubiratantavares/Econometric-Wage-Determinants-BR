from models.q2_model import Q2FullOLSModel
import statsmodels.formula.api as smf

class Q5RobustModel(Q2FullOLSModel):
    """
    Classe responsável por estimar o modelo de regressão linear múltipla
    utilizando erros-padrão robustos (Heteroskedasticity Consistent Covariance).
    """

    def fit(self):
        """
        Ajusta o modelo OLS completo com erros-padrão robustos (HC1).
        HC1 é a especificação padrão em muitos softwares (ex: Stata , robust).
        """
        # cria o objeto do modelo OLS (instância)
        model = smf.ols(self.formula, data=self.data)

        # ajusta o modelo com matriz de covariância robusta (HC1)
        results = model.fit(cov_type='HC1')

        return results
