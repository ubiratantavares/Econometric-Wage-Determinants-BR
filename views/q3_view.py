from typing import Dict, Union

class Q3LifeCycleView:
    """
    CLASSE VIEW (SRP): Formata e exibe a interpretação do Ciclo de Vida.
    """

    @staticmethod
    def display_results(data: Dict[str, Union[float, str]]):
        beta1 = data['beta_idade']
        beta2 = data['beta_idade2']
        peak = data['peak_age']
        shape = data['shape']

        print("\n" + "="*70)
        print("RESULTADOS: QUESTÃO 3 (EXPERIÊNCIA E CICLO DE VIDA)")
        print("="*70)
        
        print("\n### Análise dos Coeficientes ###")
        print(f"Coeficiente Idade (Linear):     {beta1:.6f}")
        print(f"Coeficiente Idade^2 (Quadrático): {beta2:.6f}")
        
        print("\n### Interpretação Econômica ###")
        
        if beta2 < 0:
            print(f"1. Forma Funcional: O termo quadrático negativo indica uma curva {shape}.")
            print("   Isso sugere que os salários aumentam com a experiência até um certo ponto,")
            print("   estagnam e depois tendem a cair (depreciação do capital humano).")
             # O diagrama abaixo ajuda a visualizar a curva de U invertido típica de salários vs idade.
            print("") 
        else:
             print(f"1. Forma Funcional: O termo quadrático positivo indica uma curva {shape}, o que é atípico para funções de salário.")

        print(f"\n2. Ponto de Máximo:")
        print(f"   O rendimento máximo estimado é alcançado aos {peak:.2f} anos.")
        print("-" * 70)