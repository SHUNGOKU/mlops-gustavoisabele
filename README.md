# Classificador de Spam — MLOps e Deploy

Projeto desenvolvido em dupla para a disciplina **MLOps e Deploy**, do curso técnico em Inteligência Artificial.

O objetivo é disponibilizar um modelo de Machine Learning que classifica mensagens em português como **spam** ou **não spam**, por meio de uma API e de uma interface web.

A atividade enfatiza a disponibilização, implantação, monitoramento e operação do modelo, e não apenas a melhoria de sua acurácia.

## Aplicação publicada

O projeto está disponível na internet por meio da plataforma Render.

**Link da aplicação:**

https://mlops-gustavoisabele-ix4w.onrender.com/

**Tecnologia de hospedagem:** Render  
**Versão:** v1  
**Ambiente:** produção (prod)

## Funcionalidades e andamento

| Funcionalidade | Situação |
|---|---|
| Modelo de classificação treinado | Concluído |
| API FastAPI com GET /health | Implementada e testada |
| API FastAPI com POST /predict | Implementada e testada |
| Validação de entrada | Implementada |
| Autenticação por chave de API | Implementada |
| Página HTML integrada à API | Implementada |
| Testes locais de classificação | Concluídos |
| Publicação na internet | Concluída |
| Teste da API em produção | Aprovado |
| Docker | Implementado e testado |
| CI/CD com GitHub Actions | Implementado |
| Deploy automatizado no Render | Implementado |
| Painel de operação e métricas | Implementado |
| Logs estruturados em JSON | Implementados |
| Documentação | Concluída |
| Tag de versão v1 no Git | Pendente |

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem de programação |
| FastAPI | Desenvolvimento da API |
| scikit-learn | Pipeline de Machine Learning |
| joblib | Carregamento do modelo treinado |
| HTML, CSS e JavaScript | Interface web |
| Uvicorn | Servidor da aplicação |
| Render | Hospedagem e implantação |
| python-dotenv | Carregamento das variáveis do arquivo .env |
| Docker | Empacotamento da aplicação |
| GitHub Actions | Automação do CI/CD |
| logging e json | Registro estruturado de logs |

O modelo utiliza TF-IDF e Regressão Logística para classificar as mensagens.

## Estrutura do projeto

```text
mlops-gustavoisabele/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   └── main.py
├── front/
│   └── index.html
├── data/
│   └── mensagens.csv
├── docs/
│   └── modelo_de_pagina.md
├── model/
│   ├── modelo.joblib
│   ├── train.py
│   └── exemplo_uso.py
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
├── requirements-treino.txt
└── README.md
```

A pasta `logs/` é criada automaticamente pela aplicação durante a execução local. Ela contém o arquivo `servico.log`, que não é enviado ao GitHub.

## Como executar localmente

### 1. Pré-requisitos

- Python instalado.
- Git.
- VS Code ou outro editor de código.
- Docker (opcional, para executar a aplicação em contêiner).

### 2. Clonar o repositório

```bash
git clone https://github.com/SHUNGOKU/mlops-gustavoisabele.git
cd mlops-gustavoisabele
```

### 3. Criar o ambiente virtual

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na pasta principal, utilizando o `.env.example` como referência.

Exemplo:

```env
APP_ENV=dev
MODEL_VERSION=v1
API_KEY=sua-chave-de-teste
```

O arquivo `.env` não deve ser enviado ao GitHub. Utilize chaves fictícias nos exemplos da documentação.

A aplicação utiliza `load_dotenv()` para carregar as configurações locais.

As chaves de API devem ser fortes, geradas de forma segura e diferentes entre os ambientes local e de produção. No Render, a chave é configurada diretamente nas variáveis de ambiente do serviço.

### 6. Iniciar a aplicação

Na pasta principal do projeto, execute:

```bash
python -m uvicorn app.main:app --reload
```

Acesse os seguintes endereços:

| Endereço | Finalidade |
|---|---|
| http://127.0.0.1:8000/ | Interface web |
| http://127.0.0.1:8000/health | Verificação da API |
| http://127.0.0.1:8000/docs | Documentação interativa |
| http://127.0.0.1:8000/metrics | Métricas da aplicação |

## Configurações e variáveis de ambiente

| Variável | Finalidade |
|---|---|
| APP_ENV | Identifica o ambiente de execução |
| MODEL_VERSION | Identifica a versão do modelo |
| API_KEY | Define a chave de autenticação |
| MODEL_PATH | Define o caminho do arquivo do modelo |

Quando a variável `API_KEY` está configurada, o endpoint `/predict` exige a chave no cabeçalho `X-API-Key`.

Na hospedagem, as variáveis são configuradas diretamente no painel do Render.

**Importante:** não publique chaves reais ou o arquivo `.env` no GitHub.

## Contrato da API

### GET /health

Verifica se a aplicação está funcionando.

Resposta em produção:

```json
{
  "status": "ok",
  "versao": "v1",
  "ambiente": "prod"
}
```

### POST /predict

Recebe uma mensagem e retorna a classificação realizada pelo modelo.

Exemplo de requisição:

```json
{
  "texto": "Parabéns! Você ganhou um prêmio. Clique para receber!"
}
```

Exemplo de resposta:

```json
{
  "rotulo": "spam",
  "probabilidade": 0.68,
  "versao": "v1"
}
```

A resposta pode apresentar:

- HTTP 200: classificação realizada.
- HTTP 401: chave de API inválida ou ausente.
- HTTP 422: dados inválidos ou texto vazio.

### GET /metrics

Disponibiliza métricas operacionais da aplicação, como:

- Quantidade de requisições.
- Quantidade de erros HTTP 5xx.
- Latência média das requisições.

Essas informações também são apresentadas no painel de operação da interface web.

## Implantação no Render

A aplicação foi publicada utilizando a plataforma Render, conectada ao repositório do GitHub.

Configurações utilizadas:

| Campo | Configuração |
|---|---|
| Serviço | Web Service |
| Linguagem | Python 3 |
| Branch | main |
| Build Command | pip install -r requirements.txt |
| Start Command | uvicorn app.main:app --host 0.0.0.0 --port $PORT |
| Plano | Free |

As variáveis de ambiente foram configuradas no painel do Render.

**Endereço público:**

https://mlops-gustavoisabele-ix4w.onrender.com/

## Docker

O projeto possui um `Dockerfile` para empacotar a aplicação em uma imagem Docker.

A imagem foi construída e testada localmente, permitindo executar a API em um contêiner.

Exemplo de construção da imagem:

```bash
docker build -t classificador-spam .
```

Exemplo de execução do contêiner:

```bash
docker run -p 8000:8000 classificador-spam
```

Após iniciar o contêiner, a aplicação pode ser acessada em:

http://localhost:8000/

## Integração e entrega contínua (CI/CD)

O projeto utiliza GitHub Actions para automatizar etapas do processo de integração e entrega contínua.

O fluxo de automação inclui:

- Execução dos testes.
- Empacotamento da aplicação.
- Deploy automatizado no Render.

O workflow está localizado em:

```text
.github/workflows/ci.yml
```

O deploy é acionado pelo GitHub Actions utilizando um segredo configurado no repositório, sem expor informações sensíveis no código.

## Observabilidade e logs

A aplicação possui um sistema de registro de eventos em formato JSON, implementado com as bibliotecas nativas `logging` e `json` do Python.

Os registros são gerados durante a execução da aplicação e incluem informações como:

- Data e hora do evento.
- Nível do registro (INFO, WARNING ou ERROR).
- Descrição do evento.
- Rota acessada.
- Código HTTP de resposta.
- Tempo de processamento em milissegundos.
- Versão do modelo.
- Detalhes do erro, quando necessário.

Os registros são armazenados localmente no arquivo:

```text
logs/servico.log
```

O arquivo utiliza o formato JSON Lines (NDJSON), em que cada linha representa um registro JSON independente.

Exemplo de registro:

```json
{"hora":"2026-11-28T20:00:00+00:00","nivel":"INFO","mensagem":"requisicao finalizada","rota":"/health","status":200,"ms":4.28,"versao":"v1"}
```

Os logs também são encaminhados ao console, permitindo acompanhar a execução da aplicação e consultar os registros disponibilizados pelo Render.

**Observação:** o sistema de arquivos do plano gratuito do Render não garante a persistência dos arquivos locais após reinicializações ou novos deploys. Por isso, os registros encaminhados ao console são importantes para acompanhar a aplicação em produção.

O diretório `logs/` está incluído no `.gitignore`, evitando o envio dos arquivos de log ao repositório.

## Testes realizados

Foram realizados testes locais e online para verificar o funcionamento do classificador.

### Testes locais

**Teste 1 — Mensagem de spam**

Mensagem: "PARABÉNS! Você ganhou um prêmio. Clique agora para receber!"

Resultado: spam.

Probabilidade: 0,68 (68%).

Tempo de resposta: 64 ms.

**Teste 2 — Mensagem comum**

Mensagem: "Olá, tudo bem? Gostaria de confirmar nossa reunião de amanhã."

Resultado: não spam.

Probabilidade: 0,58 (58%).

Tempo de resposta: 17 ms.

**Testes de observabilidade**

Foram realizados testes para validar os diferentes níveis de registro:

- INFO: registro de requisições processadas normalmente.
- WARNING: registro de requisições com resposta HTTP 401.
- ERROR: registro de falhas inesperadas com resposta HTTP 500.

Os três níveis foram testados localmente, e os registros foram confirmados no arquivo `logs/servico.log` e no console da aplicação.

### Teste de incidente e rollback

Foi realizada uma simulação controlada de incidente no ambiente local, com o objetivo de verificar o comportamento da API diante de uma falha inesperada.

**Etapa 1 — Simulação do incidente**

Foi introduzida temporariamente uma exceção na rota `POST /predict`, provocando uma falha HTTP 500 durante a classificação de mensagens.

O painel de operação foi utilizado para acompanhar as métricas do serviço.

Resultados observados durante o incidente:
- Requisições: 11.
- Erros 5xx: 5.
- Latência média: 6,49 ms.

**Etapa 2 — Recuperação do serviço (rollback)**

Após o registro do incidente, a falha simulada foi removida do código, restaurando o funcionamento normal da rota de classificação.

Foi realizado um novo teste de classificação, que retornou o resultado esperado.

Resultados após a recuperação:
- Classificação realizada com sucesso.
- Erros 5xx: 0.
- Latência média: 46,66 ms.

**Resultado:** aprovado. A simulação demonstrou a capacidade de identificar uma falha HTTP 500 por meio dos logs e das métricas operacionais, além de recuperar o funcionamento da aplicação após a remoção da falha simulada.

**Observação:** o procedimento de recuperação foi realizado no ambiente local, sem alteração da aplicação publicada no Render.

### Testes em produção

**Verificação da API**

O endereço `/health` foi acessado e retornou:

```json
{
  "status": "ok",
  "versao": "v1",
  "ambiente": "prod"
}
```

Resultado: aprovado.

**Teste de classificação online**

A mesma mensagem utilizada no primeiro teste local foi enviada pela interface publicada.

Resultado: spam.

Probabilidade: 0,68 (68%).

Tempo de resposta: 292 ms.

Os resultados demonstraram que o modelo conseguiu realizar a classificação tanto no ambiente local quanto no ambiente de produção.

O tempo de resposta online foi maior devido à execução da aplicação em um servidor remoto.

Também foram realizados testes operacionais com requisições à API, verificando o funcionamento das métricas e do painel de operação.

**Teste de carga em produção**

Foi realizado um teste de carga na aplicação publicada no Render, utilizando o botão “Enviar 50 requisições de teste” disponível no painel de operação.

**Resultados obtidos:**
- Total de requisições no painel: 53.
- Requisições de teste concluídas: 50 de 50.
- Erros 5xx: 0.
- Latência média: 567,82 ms.

**Resultado:** aprovado. Todas as 50 requisições foram concluídas com sucesso, sem registro de erros HTTP 5xx. O teste demonstrou que a aplicação conseguiu processar as chamadas realizadas durante a verificação em produção.

## Modelo e limitações

O classificador utiliza um pipeline composto por TF-IDF e Regressão Logística.

A base de treinamento disponibilizada para a atividade contém 66 mensagens em português, classificadas entre `spam` e `nao_spam`.

Como o conjunto de dados é pequeno, o modelo pode apresentar classificações incorretas e probabilidades pouco confiáveis.

O projeto possui finalidade educacional e demonstra as etapas de desenvolvimento, disponibilização, implantação e operação de um modelo de Machine Learning.

## Próximas etapas

- [x] Desenvolver a API.
- [x] Integrar o modelo de Machine Learning.
- [x] Criar a interface web.
- [x] Realizar testes locais.
- [x] Empacotar as dependências.
- [x] Publicar a aplicação no Render.
- [x] Testar a API em produção.
- [x] Testar a classificação online.
- [x] Implementar Docker.
- [x] Implementar CI/CD com GitHub Actions.
- [x] Implementar painel de operação e métricas.
- [x] Implementar logs estruturados em JSON.
- [x] Simular incidente e realizar a recuperação local do serviço.
- [x] Finalizar a documentação.
- [x] Criar e registrar a tag v1 no Git.

## Considerações finais

O projeto permitiu colocar em prática conhecimentos de Machine Learning e MLOps, desde a integração do modelo com uma API até sua publicação em um ambiente de produção.

A utilização do Docker facilitou o empacotamento da aplicação, enquanto o GitHub Actions automatizou etapas de testes e implantação.

A implementação de métricas operacionais e logs estruturados ampliou a capacidade de acompanhar o funcionamento da aplicação, contribuindo para a observabilidade do serviço.

Dessa forma, o projeto demonstra não apenas a disponibilização de um modelo de Machine Learning, mas também práticas importantes para sua implantação, operação e acompanhamento.