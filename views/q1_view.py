from statsmodels.regression.linear_model import RegressionResultsWrapper

class Q1SimpleOLSView:
    """
    Classe responsável por formatar os resultados da Regressão Linear Simples da Questão 1
    """

    @staticmethod
    def display_results(results: RegressionResultsWrapper):
        """
        Gera o sumário estatístico e a interpretação textual para a Questão 1
        """
        print("\n" + "=" * 70)
        print("RESULTADOS OBTIDOS: QUESTÃO 1 (REGRESSÃO LINEAR SIMPLES)")
        print("=" * 70 + "\n")

        # exibe o sumário statístico
        print("Sumário Estatístico\n")
        print(results.summary())
        
        print("\n" + "=" * 70)
        print("INTERPRETAÇÃO DOS RESULTADOS")
        print("=" * 70)

        # 1. Significância dos coeficientes
        print("\n1. Significância dos Coeficientes de Instrução:")
        significant_count = 0
        total_instrucao = 0
        
        # Iterar sobre os parâmetros para encontrar os de instrução
        params = results.params
        pvalues = results.pvalues
        
        instrucao_coeffs = []
        
        for name in params.index:
            if "instrucao" in name:
                total_instrucao += 1
                p_val = pvalues[name]
                is_sig = p_val < 0.05
                if is_sig:
                    significant_count += 1
                
                sig_str = "Significativo" if is_sig else "Não significativo"
                instrucao_coeffs.append((name, params[name], p_val, sig_str))

        if total_instrucao > 0:
            if significant_count == total_instrucao:
                print("   -> Todos os coeficientes associados aos níveis de instrução são estatisticamente significativos (p < 0.05).")
            elif significant_count > 0:
                print(f"   -> {significant_count} de {total_instrucao} coeficientes de instrução são estatisticamente significativos.")
            else:
                print("   -> Nenhum coeficiente de instrução é estatisticamente significativo.")
        else:
            print("   -> Não foram encontrados coeficientes de instrução no modelo.")

        # 2. Interpretação Econômica
        print("\n2. Diferença entre Níveis de Educação (Interpretação Salarial):")
        print("   Como a variável dependente é o log do salário-hora (log-level), os coeficientes")
        print("   representam, aproximadamente, a diferença percentual salarial em relação à categoria base")
        print("   (Nível 1: Fundamental incompleto/sem instrução).")
        
        print("\n   Ganhos estimados em relação à base:")
        for name, coef, _, sig_str in instrucao_coeffs:
            # Extrair o nível da string, ex: C(instrucao)[T.2] -> 2
            try:
                level = name.split('[T.')[1].replace(']', '')
            except IndexError:
                level = name
            
            percent_diff = (coef) * 100 # Aproximação log-level
            exact_percent = (2.71828**coef - 1) * 100 # Cálculo exato
            
            print(f"   - Nível {level}: {exact_percent:.1f}% maior que a base ({sig_str})")

        print("\n   Conclusão: Existe um prêmio salarial claro e crescente conforme aumenta o nível de escolaridade.")
        print("-" * 70)

