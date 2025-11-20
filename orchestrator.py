from typing import Dict, Any, Optional
import pandas as pd

# Imports dos Controllers e Utilitários
from utils.data_loader import DataLoader
from utils.data_processor import DataProcessor
from control.q1_control import Q1SimpleOLSController
from control.q2_control import Q2FullOLSController
from control.q3_control import Q3LifeCycleController
from control.q4_control import Q4BreuschPaganTestController
from control.q5_control import Q5RobustController
from control.q6_control import Q6PredictionController

class Orchestrator:
    """
    Classe central para orquestrar o pipeline completo de Análise Econométrica.
    Gerencia dependências entre as etapas de forma modular.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.raw_data: Optional[pd.DataFrame] = None
        self.df_processed: Optional[pd.DataFrame] = None
        self.results_cache: Dict[str, Any] = {}

    # ... (Mantenha os métodos _load_and_validate_data e _run_preprocessing inalterados) ...
    def _load_and_validate_data(self) -> bool:
        try:
            print("--- Tentando carregar os dados... ---")
            data_loader = DataLoader(self.file_path)
            self.raw_data = data_loader.load_data()
            return True
        except (FileNotFoundError, IOError, Exception) as e:
            print(f"\n[ERRO DE CARREGAMENTO] Causa: {e}")
            return False

    def _run_preprocessing(self) -> bool:
        if self.raw_data is None: return False
        try:
            print("\n--- Iniciando Processamento de Dados... ---")
            data_processor = DataProcessor(self.raw_data)
            self.df_processed = data_processor.preprocess_data()
            print("Processamento de dados concluído com sucesso.")
            return True
        except Exception as e:
            print(f"\n[ERRO NO PROCESSAMENTO] Causa: {e}")
            return False

    def _run_q1(self):
        """Executa a lógica da Questão 1: Regressão Simples."""
        try:
            print("\n--- EXECUTANDO ETAPA: Q1 ---")
            controller = Q1SimpleOLSController(self.df_processed)
            results = controller.execute()
            
            if results and isinstance(results, dict):
                self.results_cache.update(results)
            else:
                print("[ALERTA] Q1 finalizada mas sem retorno de dados válido.")
                
        except Exception as e:
            print(f"[ERRO Q1]: {e}")

    def _run_q2(self) -> bool:
        """
        Executa a lógica da Questão 2: Regressão Múltipla.
        Retorna True se bem-sucedido (necessário para dependência da Q3).
        """
        try:
            print("\n--- EXECUTANDO ETAPA: Q2 ---")
            
            # Tenta recuperar resultados da Q1 para comparação
            q1_results = self.results_cache.get('Q1_OLS_Simple')
            
            controller = Q2FullOLSController(self.df_processed, q1_results)
            results = controller.execute()
            
            if results and isinstance(results, dict):
                self.results_cache.update(results)
                return True
            else:
                print("[ALERTA] Q2 finalizada mas sem retorno de dados válido.")
                return False

        except Exception as e:
            print(f"[ERRO Q2]: {e}")
            return False

    def _run_q3(self, dependency_satisfied: bool):
        """
        Executa a lógica da Questão 3: Ciclo de Vida.
        Verifica explicitamente se a dependência (Q2) foi satisfeita.
        """
        # Tenta recuperar o resultado da Q2 do cache
        q2_results = self.results_cache.get('Q2_OLS_Full')
        
        if dependency_satisfied and q2_results is not None:
            try:
                print("\n--- EXECUTANDO ETAPA: Q3 ---")
                # Injeção de dependência: Q3 precisa do objeto de resultados da Q2
                controller = Q3LifeCycleController(q2_results)
                results = controller.execute()
                
                if results:
                    self.results_cache.update(results)
            except Exception as e:
                print(f"[ERRO Q3]: {e}")
        else:
            print("\n[AVISO] Pulando Q3: Dependência (Q2) não satisfeita ou resultados indisponíveis.")

    def _run_q4(self, dependency_satisfied: bool):
        """
        Executa a lógica da Questão 4: Teste de Heterocedasticidade.
        Depende dos resultados da Q2.
        """
        q2_results = self.results_cache.get('Q2_OLS_Full')

        if dependency_satisfied and q2_results is not None:
            try:
                print("\n--- EXECUTANDO ETAPA: Q4 ---")
                controller = Q4BreuschPaganTestController(q2_results)
                results = controller.execute()

                if results:
                    self.results_cache.update(results)
            except Exception as e:
                print(f"[ERRO Q4]: {e}")
        else:
            print("\n[AVISO] Pulando Q4: Dependência (Q2) não satisfeita.")

    def _run_q5(self, dependency_satisfied: bool):
        """
        Executa a lógica da Questão 5: Erros-Padrão Robustos.
        Depende dos resultados da Q2 para comparação.
        """
        q2_results = self.results_cache.get('Q2_OLS_Full')

        if dependency_satisfied and q2_results is not None:
            try:
                print("\n--- EXECUTANDO ETAPA: Q5 ---")
                controller = Q5RobustController(self.df_processed, q2_results)
                results = controller.execute()

                if results:
                    self.results_cache.update(results)
            except Exception as e:
                print(f"[ERRO Q5]: {e}")
        else:
            print("\n[AVISO] Pulando Q5: Dependência (Q2) não satisfeita.")

    def _run_q6(self, dependency_satisfied: bool):
        """
        Executa a lógica da Questão 6: Previsão de Salário.
        Depende dos resultados da Q2.
        """
        q2_results = self.results_cache.get('Q2_OLS_Full')

        if dependency_satisfied and q2_results is not None:
            try:
                print("\n--- EXECUTANDO ETAPA: Q6 ---")
                controller = Q6PredictionController(self.df_processed, q2_results)
                results = controller.execute()

                if results:
                    self.results_cache.update(results)
            except Exception as e:
                print(f"[ERRO Q6]: {e}")
        else:
            print("\n[AVISO] Pulando Q6: Dependência (Q2) não satisfeita.")

    # --- ORQUESTRADOR SEQUENCIAL ---

    def _run_sequential_analysis(self):
        """
        Método mestre que define a ordem de execução e gerencia o fluxo.
        """
        if self.df_processed is None:
            return

        # 1. Executa Questão 1
        self._run_q1()

        # 2. Executa Questão 2 e captura o status de sucesso
        q2_success = self._run_q2()

        # 3. Executa Questão 3 passando o status da dependência
        self._run_q3(dependency_satisfied=q2_success)

        # 4. Executa Questão 4 passando o status da dependência
        self._run_q4(dependency_satisfied=q2_success)

        # 5. Executa Questão 5 passando o status da dependência
        self._run_q5(dependency_satisfied=q2_success)

        # 6. Executa Questão 6 passando o status da dependência
        self._run_q6(dependency_satisfied=q2_success)
        
    def execute_pipeline(self):
        if not self._load_and_validate_data(): return
        if not self._run_preprocessing(): return
        self._run_sequential_analysis()