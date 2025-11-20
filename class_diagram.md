# Class Diagram - Econometric Wage Determinants BR

This diagram represents the interconnections between the classes of the project, highlighting the Model-View-Controller (MVC) architecture and the central role of the Orchestrator.

```mermaid
classDiagram
    %% Orchestrator
    class Orchestrator {
        -file_path: str
        -raw_data: DataFrame
        -df_processed: DataFrame
        -results_cache: Dict
        +__init__(file_path)
        +_load_and_validate_data()
        +_run_preprocessing()
        +_run_q1()
        +_run_q2()
        +_run_q3(dependency_satisfied)
        +_run_q4(dependency_satisfied)
        +_run_q5(dependency_satisfied)
        +_run_q6(dependency_satisfied)
        +_run_sequential_analysis()
        +execute_pipeline()
    }

    %% Controllers
    class Q1SimpleOLSController {
        -df_processed: DataFrame
        -model: Q1SimpleOLSModel
        -results: RegressionResultsWrapper
        +execute()
    }
    class Q2FullOLSController {
        -df_processed: DataFrame
        -q1_results: RegressionResultsWrapper
        -model: Q2FullOLSModel
        -results: RegressionResultsWrapper
        +execute()
    }
    class Q3LifeCycleController {
        -q2_results: RegressionResultsWrapper
        +execute()
    }
    class Q4BreuschPaganTestController {
        -q2_results: RegressionResultsWrapper
        +execute()
    }
    class Q5RobustController {
        -df_processed: DataFrame
        -q2_results: RegressionResultsWrapper
        +execute()
    }
    class Q6PredictionController {
        -df_processed: DataFrame
        -q2_results: RegressionResultsWrapper
        +execute()
    }

    %% Models
    class IModelEstimator {
        <<interface>>
        +fit()*
    }
    class Q1SimpleOLSModel {
        +fit()
    }
    class Q2FullOLSModel {
        +fit()
    }
    class Q3LifeCycleCalculator {
        -results: RegressionResultsWrapper
        +calculate_peak_age()
    }
    class Q4BreuschPaganTest {
        -results: RegressionResultsWrapper
        +perform_test()
    }
    class Q5RobustModel {
        +fit()
    }
    class Q6PredictionModel {
        -results: RegressionResultsWrapper
        +predict_wage(profile)
    }

    %% Views
    class Q1SimpleOLSView {
        +display_results(results)$
    }
    class Q2FullOLSView {
        +display_results(results, q1_results)$
    }
    class Q3LifeCycleView {
        +display_results(data)$
    }
    class Q4BreuschPaganTestView {
        +display_results(test_results)$
    }
    class Q5RobustView {
        +display_results(robust_results, q2_results)$
    }
    class Q6PredictionView {
        +display_results(prediction, sample_mean)$
    }

    %% Relationships
    Orchestrator --> Q1SimpleOLSController : uses
    Orchestrator --> Q2FullOLSController : uses
    Orchestrator --> Q3LifeCycleController : uses
    Orchestrator --> Q4BreuschPaganTestController : uses
    Orchestrator --> Q5RobustController : uses
    Orchestrator --> Q6PredictionController : uses

    Q1SimpleOLSController --> Q1SimpleOLSModel : uses
    Q1SimpleOLSController --> Q1SimpleOLSView : uses
    
    Q2FullOLSController --> Q2FullOLSModel : uses
    Q2FullOLSController --> Q2FullOLSView : uses

    Q3LifeCycleController --> Q3LifeCycleCalculator : uses
    Q3LifeCycleController --> Q3LifeCycleView : uses

    Q4BreuschPaganTestController --> Q4BreuschPaganTest : uses
    Q4BreuschPaganTestController --> Q4BreuschPaganTestView : uses

    Q5RobustController --> Q5RobustModel : uses
    Q5RobustController --> Q5RobustView : uses

    Q6PredictionController --> Q6PredictionModel : uses
    Q6PredictionController --> Q6PredictionView : uses

    %% Inheritance
    Q1SimpleOLSModel --|> IModelEstimator
    Q2FullOLSModel --|> IModelEstimator
    Q5RobustModel --|> Q2FullOLSModel
```

## Descrição da Arquitetura

### Padrão MVC (Model-View-Controller)

O projeto segue rigorosamente o padrão MVC:

- **Models** (`models/`): Contêm a lógica de negócio e cálculos econométricos
- **Views** (`views/`): Responsáveis pela apresentação dos resultados
- **Controllers** (`control/`): Orquestram a comunicação entre Models e Views

### Componentes Principais

#### Orchestrator
Classe central que gerencia todo o pipeline de análise:
- Carrega e processa os dados
- Executa as questões em ordem sequencial
- Gerencia dependências entre as etapas
- Mantém cache de resultados

#### Controllers (Q1-Q6)
Cada controller orquestra uma questão específica:
- **Q1**: Regressão Linear Simples
- **Q2**: Regressão Linear Múltipla
- **Q3**: Cálculo do Ciclo de Vida (depende de Q2)
- **Q4**: Teste de Heterocedasticidade de Breusch-Pagan (depende de Q2)
- **Q5**: Modelo com Erros-Padrão Robustos (depende de Q2)
- **Q6**: Previsão de Salário (depende de Q2)

#### Models
- **IModelEstimator**: Interface abstrata para modelos de estimação
- **Q1SimpleOLSModel**: Implementa regressão simples
- **Q2FullOLSModel**: Implementa regressão múltipla
- **Q5RobustModel**: Herda de Q2FullOLSModel e adiciona erros robustos
- **Q3LifeCycleCalculator**: Calcula a idade de pico salarial
- **Q4BreuschPaganTest**: Executa teste de heterocedasticidade
- **Q6PredictionModel**: Realiza previsões de salário

#### Views
Cada view é responsável por formatar e exibir os resultados de sua respectiva questão.

### Fluxo de Dependências

```
Q1 (independente)
Q2 (independente, mas usa Q1 para comparação)
  ├── Q3 (depende de Q2)
  ├── Q4 (depende de Q2)
  ├── Q5 (depende de Q2)
  └── Q6 (depende de Q2)
```
