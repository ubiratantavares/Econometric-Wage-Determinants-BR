# Econometric-Wage-Determinants-BR

Análise econométrica dos determinantes salariais em Minas Gerais (PNADc) utilizando Ordinary Least Squares (OLS) robusto. Este projeto foi implementado seguindo a arquitetura **Model-View-Controller (MVC)** e princípios **SOLID** em Python, visando modularidade, escalabilidade e facilidade de manutenção.

## 📋 Sobre o Projeto

O objetivo deste projeto é realizar uma análise sequencial de diferentes modelos econométricos para entender os fatores que influenciam o salário horário (`logsalh`). O sistema é orquestrado para carregar dados brutos, processá-los e executar uma série de controladores de análise (Q1, Q2, etc.), cada um responsável por uma questão específica de pesquisa.

### Questões Analisadas

- **Q1**: Análise simples do retorno da instrução no salário (`logsalh ~ instrucao`).

- **Q2**: Modelo completo com controles adicionais (gênero, raça, idade, etc.).

## 🚀 Arquitetura

O projeto está estruturado da seguinte forma:

- **`main.py`**: Ponto de entrada da aplicação.

- **`orchestrator.py`**: Gerencia o fluxo de dados, desde o carregamento até a execução sequencial dos controladores.

- **`control/`**: Controladores que coordenam a interação entre Modelos e Visualizações para cada questão.

- **`models/`**: Definições dos modelos econométricos (usando `statsmodels`) e lógica de estimativa.

- **`views/`**: Responsável pela apresentação dos resultados (formatação de tabelas, gráficos, logs).

- **`utils/`**: Utilitários para carregamento de dados (`.RData`) e pré-processamento.

- **`data/`**: Diretório para armazenamento dos datasets.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**

- **Pandas**: Manipulação e análise de dados.

- **Statsmodels**: Modelagem estatística e econometria.

- **Pyreadr**: Leitura de arquivos de dados do R (`.RData`).

## 📦 Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/ubiratantavares/Econometric-Wage-Determinants-BR.git
   cd Econometric-Wage-Determinants-BR
   ```

2. Crie e ative um ambiente virtual (recomendado):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # ou
   .venv\Scripts\activate  # Windows
   ```

3. Instale as dependências:
   ```bash
   pip install pandas statsmodels pyreadr
   ```

## ▶️ Como Executar

Certifique-se de que o arquivo de dados `banco.RData` esteja localizado no diretório `data/`.

Execute o arquivo principal:

```bash
python main.py
```

O orquestrador irá:

1. Carregar os dados de `data/banco.RData`.

2. Executar o pré-processamento.

3. Rodar as análises Q1 e Q2 sequencialmente, exibindo os resultados no console.

## 📂 Estrutura de Diretórios

```
Econometric-Wage-Determinants-BR/
├── control/        # Controladores (Q1, Q2...)
├── data/           # Arquivos de dados
├── models/         # Modelos econométricos
├── utils/          # Carregamento e processamento de dados
├── views/          # Visualização de resultados
├── main.py         # Entry point
├── orchestrator.py # Orquestrador do pipeline
└── README.md       # Documentação
```

## 📄 Licença

Este projeto está sob a licença [MIT](LICENSE).
