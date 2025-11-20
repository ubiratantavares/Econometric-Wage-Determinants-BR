import pandas as pd
import numpy as np
from typing import Dict, Any, Optional
from statsmodels.regression.linear_model import RegressionResultsWrapper

from models.q6_model import Q6PredictionModel
from views.q6_view import Q6PredictionView

class Q6PredictionController:
    """
    CLASSE CONTROLLER: Orquestra a resolução da Questão 6 (Previsão de Salário).
    """

    def __init__(self, df_processed: pd.DataFrame, q2_results: RegressionResultsWrapper):
        """
        Args:
            df_processed: DataFrame com os dados (para calcular a média amostral).
            q2_results: Resultados do modelo ajustado (Q2) para fazer a previsão.
        """
        self.df_processed = df_processed
        self.q2_results = q2_results

    def execute(self) -> Dict[str, Any]:
        """
        Executa o fluxo: Definição do Perfil -> Previsão -> Visualização.
        """
        print("\n" + "="*70)
        print("INICIANDO EXECUÇÃO: QUESTÃO 6 (PREVISÃO)")
        print("="*70)

        # 1. Definir o perfil do indivíduo conforme o enunciado
        # - 30 anos, mulher, superior completo (instrucao = 6), setor 08 (informação/comunicação),
        # - residente em RM, não branco, urbano e formal.
        profile = {
            'idade': 30,
            'mulher': 1,
            'instrucao': 6,  # Superior completo
            'ramo': 8,       # Informação/comunicação
            'rm': 1,
            'nao_branco': 1,
            'urbano': 1,
            'form': 1
        }

        # 2. Model: Realizar a previsão
        predictor = Q6PredictionModel(self.q2_results)
        prediction_data = predictor.predict_wage(profile)

        # 3. Calcular a média da amostra para comparação
        # A média deve ser do salário real (exp(logsalh)), não do log
        sample_mean_wage = np.mean(np.exp(self.df_processed['logsalh']))

        # 4. View: Exibir resultados
        Q6PredictionView.display_results(prediction_data, sample_mean_wage)

        return {'Q6_Prediction': prediction_data}
