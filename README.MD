# 📈 Bank Marketing Recommendation System using Thompson Sampling

Projeto desenvolvido para o **Datathon da Pós-Tech FIAP** na disciplina de **MLOPS**.

O objetivo do projeto é construir um sistema inteligente capaz de recomendar dinamicamente ofertas bancárias utilizando **Multi-Armed Bandits**, especificamente o algoritmo **Thompson Sampling**, buscando maximizar a taxa de conversão de campanhas de marketing.

---

# Objetivo

Em campanhas de marketing tradicionais, normalmente todos os clientes recebem a mesma oferta.

Neste projeto foi desenvolvida uma estratégia adaptativa onde o algoritmo aprende continuamente qual produto possui maior probabilidade de conversão.

As ofertas consideradas foram:

- Premium Credit Card
- Personal Loan
- Term Deposit

A estratégia foi comparada com um modelo Baseline de política fixa.

---

# Por que Thompson Sampling?

O problema proposto pelo Datathon consiste em recomendar ofertas bancárias de forma dinâmica, buscando maximizar a taxa de conversão dos clientes. Diferentemente de um problema tradicional de classificação, em que o modelo é treinado uma única vez e utilizado apenas para inferência, esse cenário envolve um processo contínuo de tomada de decisão, no qual cada recomendação gera uma nova informação sobre o comportamento do cliente.

Nesse contexto, o algoritmo **Thompson Sampling** foi escolhido por ser uma das abordagens mais conhecidas para problemas de **Multi-Armed Bandits**. Seu principal diferencial é equilibrar automaticamente o dilema entre **exploração** (testar ofertas ainda pouco conhecidas) e **exploração do conhecimento adquirido** (priorizar ofertas com melhor desempenho observado). Essa característica permite que o algoritmo aprenda continuamente qual produto possui maior probabilidade de conversão, adaptando suas recomendações conforme novas interações são observadas.

Outra vantagem da abordagem é sua simplicidade computacional e facilidade de atualização. Como o algoritmo mantém distribuições de probabilidade para cada oferta, novos resultados podem ser incorporados de forma incremental, sem a necessidade de reprocessar toda a base de dados ou realizar um novo treinamento completo. Essa característica torna o Thompson Sampling especialmente adequado para aplicações em marketing, recomendação de produtos e sistemas que operam em tempo real.

Neste projeto, o algoritmo foi utilizado para selecionar entre três ofertas bancárias simuladas (**Premium Credit Card**, **Personal Loan** e **Term Deposit**), sendo comparado com uma política fixa (Baseline). Os resultados demonstraram um ganho de aproximadamente **17,12%** na taxa de conversão em relação à estratégia tradicional, evidenciando o potencial da abordagem para otimização de campanhas de marketing.

---

# Dataset

Foi utilizada a base pública **Bank Marketing Dataset**.

A base contém informações demográficas, financeiras e históricas de clientes de uma instituição bancária portuguesa.

Variável alvo:

```
y
```

- yes → cliente aceitou a oferta
- no → cliente recusou

---

# Estrutura do Projeto

```
datathon-bank-marketing-bandit/

│

├── api/
│   ├── main.py
│   ├── schemas.py
│   └── service.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── images/
│
├── mlflow/
│
├── models/
│
├── notebooks/
│
├── src/
│
├── requirements.txt
│
└── README.md
```

---

# Tecnologias

- Python 3.11
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- FastAPI
- MLflow
- Pickle

---

# Metodologia

## Notebook 01 — EDA

Análise exploratória dos dados.

Principais atividades:

- análise das variáveis
- distribuição da variável alvo
- valores ausentes
- correlações
- visualizações

---

## Notebook 02 — Pré-processamento

- limpeza
- One-Hot Encoding
- transformação da variável alvo
- geração do dataset final

Arquivo produzido:

```
bank_processed.csv
```

---

## Notebook 03 — Baseline

Implementação de uma política fixa.

A mesma oferta é enviada para todos os clientes.

Métricas:

- Taxa de Conversão
- Reward acumulada

---

## Notebook 04 — Thompson Sampling

Implementação do algoritmo Multi-Armed Bandit.

O algoritmo aprende continuamente a melhor oferta utilizando distribuições Beta.

Modelo salvo em:

```
models/thompson_model.pkl
```

---

## Notebook 05 — Avaliação

Comparação entre:

- Baseline
- Thompson Sampling

Métricas avaliadas:

- Conversion Rate
- Cumulative Reward
- Relative Gain

---

## Notebook 06 — MLflow

Registro de experimentos contendo:

- parâmetros
- métricas
- artefatos
- modelo treinado

---

## API

Foi desenvolvida uma API utilizando FastAPI.

Endpoints:

GET /

GET /health

POST /recommend

A API carrega o modelo treinado e retorna a oferta recomendada.

---

# Resultados

| Modelo | Conversão |
|---------|----------:|
| Baseline | 11,33% |
| Thompson Sampling | 13,27% |

Ganho relativo:

```
17,12%
```

---

# Como Executar

## 1. Clonar o projeto

```bash
git clone https://github.com/SEU-USUARIO/datathon-bank-marketing-bandit.git

cd datathon-bank-marketing-bandit
```

---

## 2. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 3. Executar os notebooks


Execute os notebooks na seguinte ordem:

```
01_EDA.ipynb

02_Preprocessamento.ipynb

03_Baseline.ipynb

04_ThompsonSampling.ipynb

05_Avaliacao.ipynb

06_MLflow.ipynb
```

---

## 4. Iniciar o MLflow

```bash
python -m mlflow ui --backend-store-uri sqlite:///C:/datathon-bank-marketing-bandit/mlflow/mlflow.db
```

Acesse:

```
http://127.0.0.1:5000
```

---

## 5. Executar a API

```bash
python -m uvicorn api.main:app --reload
```

Swagger:

```
http://127.0.0.1:8000/docs
```

Health Check:

```
http://127.0.0.1:8000/health
```

---

## Arquitetura em Nuvem (Proposta)

Embora a solução tenha sido desenvolvida e validada em ambiente local, sua arquitetura foi projetada para permitir implantação em nuvem utilizando serviços gerenciados da Amazon Web Services (AWS). Em um cenário de produção, a API desenvolvida em FastAPI seria hospedada no Amazon ECS, responsável por processar as requisições dos clientes e disponibilizar recomendações em tempo real. O modelo treinado (thompson_model.pkl) seria armazenado em um bucket Amazon S3, permitindo o versionamento e a atualização dos artefatos sem necessidade de alterações na aplicação. O acesso à API seria realizado por meio de um Application Load Balancer (ALB), garantindo distribuição de carga, alta disponibilidade e escalabilidade horizontal conforme o aumento do volume de requisições.

                    ┌──────────────────────┐
                    │   Cliente / CRM /    │
                    │  Aplicação Web/App   │
                    └──────────┬───────────┘
                               │
                               ▼
               Application Load Balancer (ALB)
                               │
                               ▼
                    Amazon ECS (FastAPI)
                               │
                               ▼
               Modelo Thompson Sampling (.pkl)
                               │
                               ▼
                         Amazon S3
                               │
                               ▼
                 Oferta Recomendada ao Cliente

                 ───────────────────────────────

          MLflow + Amazon RDS + Amazon S3
                 (Experimentos e Artefatos)

          Amazon CloudWatch
        (Logs, Métricas e Monitoramento)

Além da camada de inferência, o ciclo de vida do modelo seria gerenciado pelo MLflow, utilizando um banco Amazon RDS PostgreSQL para armazenar parâmetros, métricas e metadados dos experimentos, enquanto os artefatos e versões dos modelos permaneceriam no Amazon S3. O monitoramento operacional seria realizado pelo Amazon CloudWatch, permitindo acompanhar disponibilidade da API, tempo de resposta, utilização de recursos e registros de execução. Essa arquitetura favorece escalabilidade, rastreabilidade dos experimentos e facilidade na atualização dos modelos, aproximando a solução das boas práticas de MLOps utilizadas em ambientes corporativos.

---

# Próximos Passos

- Implementação de Contextual Thompson Sampling
- Atualização online do modelo
- Integração com CRM bancário
- Deploy em ambiente cloud

---

# Autores

Projeto desenvolvido para o Datathon da Pós-Tech FIAP pelo aluno Rafael Sobral Souza Martins, rm368492.



MLFLOW
![alt text](images\mlflow.png)
