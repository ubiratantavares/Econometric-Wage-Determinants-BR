from typing import Dict

class Q4BreuschPaganTestView:
    """
    Formata e exibe os resultados do teste de Breusch-Pagan.
    """

    @staticmethod
    def display_results(results: Dict[str, float]):
        lm_stat = results['lm_stat']
        lm_pvalue = results['lm_pvalue']
        f_stat = results['f_stat']
        f_pvalue = results['f_pvalue']

        print("\n" + "="*70)
        print("RESULTADOS: QUESTÃO 4 (TESTE DE HETEROCEDASTICIDADE DE BREUSCH-PAGAN)")
        print("="*70)

        print("\n### Estatísticas do Teste ###")
        print(f"Lagrange Multiplier (LM) Statistic: {lm_stat:.4f}")
        print(f"LM p-value:                         {lm_pvalue:.4e}")
        print(f"F Statistic:                        {f_stat:.4f}")
        print(f"F p-value:                          {f_pvalue:.4e}")

        print("\n### Interpretação ###")
        print("Hipótese Nula (H0): Homocedasticidade (Variância dos erros é constante).")
        print("Hipótese Alternativa (H1): Heterocedasticidade (Variância dos erros não é constante).")
        
        print("\nConclusão (nível de significância de 5%):")
        if lm_pvalue < 0.05:
            print("-> O p-valor é menor que 0.05.")
            print("-> REJEITAMOS a hipótese nula.")
            print("-> Há evidências estatísticas de HETEROCEDASTICIDADE nos resíduos.")
            print("-> Implicação: Os erros-padrão tradicionais (OLS) podem ser viesados,")
            print("   invalidando testes t e F. Recomenda-se usar erros-padrão robustos.")
        else:
            print("-> O p-valor é maior ou igual a 0.05.")
            print("-> NÃO REJEITAMOS a hipótese nula.")
            print("-> Não há evidências estatísticas suficientes de heterocedasticidade.")
            print("-> Implicação: Os erros-padrão tradicionais (OLS) são válidos.")
        
        print("-" * 70)
