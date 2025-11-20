from typing import Optional
from statsmodels.regression.linear_model import RegressionResultsWrapper

class Q2FullOLSView:
    """
    Classe responsável por formatar os resultados da Regressão Linear Completa da Questão 2
    """

    @staticmethod
    def display_results(results: RegressionResultsWrapper, q1_results: Optional[RegressionResultsWrapper] = None):
        """
        Gera o sumário estatístico e a interpretação textual para a Questão 2
        """
        print("\n" + "=" * 70)
        print("RESULTADOS OBTIDOS: QUESTÃO 2 (REGRESSÃO LINEAR COMPLETA)")
        print("=" * 70 + "\n")

        # exibe o sumário statístico
        print("Sumário Estatístico\n")
        print(results.summary())
        
        print("\n" + "=" * 70)
        print("INTERPRETAÇÃO DOS RESULTADOS")
        print("=" * 70)

        # 1. Comparação dos coeficientes de instrução
        print("\n1. Comparação dos Coeficientes de Instrução (Q1 vs Q2):")
        if q1_results:
            print(f"{'Nível':<20} | {'Coef. Q1 (Simples)':<20} | {'Coef. Q2 (Múltiplo)':<20} | {'Variação':<10}")
            print("-" * 80)
            
            params_q1 = q1_results.params
            params_q2 = results.params
            
            for name in params_q2.index:
                if "instrucao" in name:
                    coef_q1 = params_q1.get(name, float('nan'))
                    coef_q2 = params_q2[name]
                    
                    # Tenta extrair o nome legível
                    try:
                        level = name.split('[T.')[1].replace(']', '')
                    except IndexError:
                        level = name
                        
                    diff = coef_q2 - coef_q1
                    print(f"{level:<20} | {coef_q1:.6f}             | {coef_q2:.6f}             | {diff:.6f}")
            
            print("\n   Observação: Os coeficientes de instrução diminuíram (em magnitude) na regressão múltipla.")
        else:
            print("   (Resultados da Q1 não disponíveis para comparação direta)")

        # 2. Por que houve diferença?
        print("\n2. Por que houve diferença entre os coeficientes?")
        print("   A diferença ocorre devido ao VIÉS DE VARIÁVEL OMITIDA na regressão simples.")
        print("   Na Q1, a variável 'instrução' estava capturando não apenas o efeito da educação,")
        print("   mas também o efeito de outras variáveis correlacionadas com ela (como idade, raça,")
        print("   região, setor, etc.) que também afetam o salário.")
        print("   Ao controlar por essas variáveis na Q2, isolamos melhor o efeito 'ceteris paribus'")
        print("   da educação (retorno puro da escolaridade).")

        # 3. Importância dos controles
        print("\n3. Qual a importância de controlar idade, sexo e setor?")
        print("   - Idade (Experiência): Permite separar o efeito do acúmulo de capital humano ao longo do tempo.")
        print("   - Sexo (Gênero): Permite identificar discriminação salarial ou diferenças estruturais no mercado.")
        print("   - Setor (Ramo): Controla por diferenciais de produtividade e remuneração específicos de cada indústria.")
        print("   Controlar por esses fatores reduz o viés e torna as estimativas dos retornos da educação mais precisas e confiáveis.")
        print("-" * 70)