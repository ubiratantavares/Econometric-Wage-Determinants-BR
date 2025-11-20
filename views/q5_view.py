from typing import Optional
from statsmodels.regression.linear_model import RegressionResultsWrapper

class Q5RobustView:
    """
    Classe responsável por formatar os resultados da Regressão com Erros-Padrão Robustos (Questão 5).
    """

    @staticmethod
    def display_results(robust_results: RegressionResultsWrapper, traditional_results: Optional[RegressionResultsWrapper] = None):
        """
        Exibe o sumário e a interpretação comparativa entre o modelo robusto e o tradicional.
        """
        print("\n" + "=" * 70)
        print("RESULTADOS OBTIDOS: QUESTÃO 5 (ERROS-PADRÃO ROBUSTOS)")
        print("=" * 70 + "\n")

        print("Sumário Estatístico (Robust HC1)\n")
        print(robust_results.summary())
        
        print("\n" + "=" * 70)
        print("INTERPRETAÇÃO DOS RESULTADOS")
        print("=" * 70)

        if traditional_results:
            # 1. Comparação dos Erros-Padrão
            print("\n1. Comparação com os erros-padrão da regressão tradicional:")
            print(f"{'Variável':<20} | {'SE Tradicional':<15} | {'SE Robusto':<15} | {'Variação (%)':<15}")
            print("-" * 75)

            params = robust_results.params.index
            se_robust = robust_results.bse
            se_trad = traditional_results.bse
            p_robust = robust_results.pvalues
            p_trad = traditional_results.pvalues

            changed_significance = []

            for name in params:
                se_r = se_robust[name]
                se_t = se_trad.get(name, float('nan'))
                
                if se_t > 0:
                    diff_pct = ((se_r - se_t) / se_t) * 100
                else:
                    diff_pct = 0.0

                # Tenta encurtar nomes longos
                display_name = name
                if "instrucao" in name: display_name = name.replace("C(instrucao)[T.", "Instr_").replace("]", "")
                if "ramo" in name: display_name = name.replace("C(ramo)[T.", "Ramo_").replace("]", "")
                
                print(f"{display_name:<20} | {se_t:.6f}        | {se_r:.6f}        | {diff_pct:+.2f}%")

                # Verifica mudança de significância (nível 5%)
                sig_trad = p_trad.get(name, 1.0) < 0.05
                sig_robust = p_robust[name] < 0.05

                if sig_trad != sig_robust:
                    status = "Perdeu significância" if sig_trad and not sig_robust else "Ganhou significância"
                    changed_significance.append(f"{display_name} ({status})")

            # 2. Mudança na significância
            print("\n2. Algum coeficiente deixou de ser significativo (a 5%)?")
            if changed_significance:
                print("   Sim. As seguintes variáveis mudaram seu status de significância estatística:")
                for item in changed_significance:
                    print(f"   - {item}")
            else:
                print("   Não. Todos os coeficientes mantiveram o mesmo status de significância (a 5%)")
                print("   que possuíam no modelo tradicional, apesar das mudanças nos erros-padrão.")

        else:
            print("\n(Resultados do modelo tradicional não fornecidos para comparação)")

        # 3. O que aprendemos sobre robustez
        print("\n3. O que aprendemos sobre robustez?")
        print("   A estimativa robusta altera apenas os erros-padrão (e consequentemente estatísticas t e p-valores),")
        print("   mantendo os coeficientes (betas) inalterados. Isso é crucial quando há heterocedasticidade,")
        print("   pois os erros-padrão tradicionais seriam viesados, levando a inferências incorretas.")
        print("   O uso de erros robustos torna a inferência válida mesmo na presença de heterocedasticidade.")
        print("-" * 70)
