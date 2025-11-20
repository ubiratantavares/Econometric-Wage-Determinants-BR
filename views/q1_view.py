from statsmodels.regression.linear_model import RegressionResultsWrapper

class Q1SimpleOLSView:
    """
    Classe responsável por formatar e interpretar os resultados da Regressão Linear Simples
    Questão 1: logsalh ~ instrucao
    """

    @staticmethod
    def display_results(results: RegressionResultsWrapper):
        """
        Gera o sumário estatístico e a interpretação textual para a Questão 1
        """
        print("\n" + "=" * 70)
        print(" RESULTADOS E INTERPRETAÇÃO: QUESTÃO 1 (REGRESSÃO SIMPLES)")
        print("=" * 70 + "\n")

        # exibe o sumário
        print("--- Sumário Estatístico: Regressão Simples (logsalh ~ instrucao) ---")
        print(results.summary())
        print("-" * 70)
        Q1SimpleOLSView._interpret_coefficients(results)

    @staticmethod
    def _interpret_coefficients(results: RegressionResultsWrapper):
        """
        Interpreta a significância e o significado salarial dos coeficientes de instrução.
        """
        print("\n### Interpretação da Questão 1 ###")

        # analisando a significância (pode-se usar o teste F geral (ANOVA) ou checar os p-valores individuais)

        # verificando a significância de um nível alto de instrução
        try:
            # O nome da coluna dummy para instrução 6 é tipicamente 'C(instrucao)[T.6]'
            coef_instrucao_6 = results.params.get('C(instrucao)[T.6]')
            p_value_instrucao_6 = results.pvalues.get('C(instrucao)[T.6]')

            # Verifica se o p-valor é baixo (ex: < 0.05 ou < 0.001)
            if p_value_instrucao_6 is not None and p_value_instrucao_6 < 0.05:
                sig_text = "significativo (p < 0.05)."
            else:
                sig_text = "não significativo (p > 0.05)."

            print(f"Significância: O coeficiente para Superior Completo (Instrução 6) é {sig_text}")
            print("Geralmente, os níveis de instrução mais altos são altamente significativos.")

            #  realizando a interpretação salarial (em termos de \%)
            if coef_instrucao_6 is not None:
                percent_increase = 100 * coef_instrucao_6
                print("Diferença Salarial:")
                print(
                    f"  - O coeficiente ($\hat{{\\beta}}$) é a diferença média no log-salário entre o nível "
                    f"{results.model.data.param_names[0]} e o nível base (Fund. Incompleto).")
                print(
                    f"  - Um indivíduo com Superior Completo (Nível 6) ganha, em média, aproximadamente "
                    f"{percent_increase:.2f}% a mais do que o grupo de referência (nível 1), "
                    f"**sem controle por outras variáveis**.")
                print("  - Esta é uma **interpretação bruta** e é sujeita a **Viés de Variável Omitida "
                    "(VVO)**, que será corrigida na Questão 2.")
        except Exception as e:
            print(f"Não foi possível extrair coeficientes específicos para interpretação: {e}")
            print(
                "Conclusão: A diferença entre níveis de educação é medida pelo coeficiente de cada categoria, "
                "indicando o retorno percentual no salário em relação ao grupo base (o nível de instrução omitido).")

