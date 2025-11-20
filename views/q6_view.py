from typing import Dict

class Q6PredictionView:
    """
    Classe responsável por formatar e exibir os resultados da previsão de salário (Questão 6).
    """

    @staticmethod
    def display_results(prediction_data: Dict[str, float], sample_mean_wage: float):
        """
        Exibe a previsão e a interpretação comparativa com a média da amostra.
        
        Args:
            prediction_data: Dict com 'log_wage_pred' e 'wage_pred'.
            sample_mean_wage: Média do salário-hora na amostra original.
        """
        log_wage = prediction_data['log_wage_pred']
        wage = prediction_data['wage_pred']

        print("\n" + "=" * 70)
        print("RESULTADOS OBTIDOS: QUESTÃO 6 (PREVISÃO DE SALÁRIO-HORA)")
        print("=" * 70 + "\n")

        print("### Perfil do Indivíduo ###")
        print("- 30 anos, Mulher, Superior Completo, Setor Informação/Comunicação")
        print("- Residente em RM, Não Branca, Urbana, Formal")

        print("\n### Resultados da Previsão ###")
        
        # 1. Qual é o log-salário e o salário-hora previsto?
        print(f"1. Previsão do Modelo:")
        print(f"   - Log do Salário-Hora Previsto: {log_wage:.4f}")
        print(f"   - Salário-Hora Previsto (R$):   {wage:.2f}")

        # 2. Compare com a média da amostra
        print(f"\n2. Comparação com a Média da Amostra:")
        print(f"   - Média da Amostra (R$):        {sample_mean_wage:.2f}")
        
        diff = wage - sample_mean_wage
        diff_pct = (diff / sample_mean_wage) * 100
        
        comparison_str = "acima" if diff > 0 else "abaixo"
        print(f"   -> O salário previsto para este perfil é {abs(diff_pct):.1f}% {comparison_str} da média geral.")

        # 3. O que isso mostra sobre o uso de regressões para previsão?
        print("\n3. O que isso mostra sobre o uso de regressões para previsão?")
        print("   Isso demonstra a capacidade do modelo de regressão de gerar previsões CONDICIONAIS.")
        print("   Ao invés de usar apenas a média geral (que ignora características individuais),")
        print("   o modelo ajusta a estimativa com base nos atributos específicos do indivíduo")
        print("   (escolaridade, setor, experiência, etc.), resultando em uma previsão muito mais")
        print("   precisa e personalizada para aquele perfil específico.")
        print("-" * 70)
