# API de Previsão (FastAPI + scikit-learn)

**Resumo**  
Este repositorio demonstra um fluxo completo de machine learning:  preparação de dados, treino de pipeline scikit-learn, versionamento de artefatos e exposição de previsões via API (FastAPI). É um projeto de portfolio pesado para mostrar aplicações praticas e boas praticas operacionais para equipes de engenharia/ciência de dados.

**Principais componentes**
- `app/` : Codigo da API (FastAPI) — endpoints, validação com Pydantic e carregamento do modelo.
- `src/` : Scripts de treino e utilitários (ex.: `train.py` para treinar e salvar o pipeline).
- `models/` : Artefatos de modelo salvos (`model.joblib`, `metadata.json`).
- `data/` : Exemplos de datasets (pequenos, sem dados sensíveis).
- `tests/` : Testes de integração/Smoke tests.
- `Dockerfile` e `docker-compose.yml` : pronto para containerização.

**Por que este projeto é util para empresas**
- Entrega um fluxo reproduzivel: dados - treino - artefato - API.
- Codigo modular e facil de customizar para outros problmas de regressão/classificação.
- Boas praticas: metadata do modelo, validação de entrada, logging e scripts  reutilizaveis.

**Quickstart (Windows PowerShell)**
- Criar/ativar ambiente:
```powersheell
	python -m venv .venv
	pip install -r requirements.txt
```
- Rodar a API:
```powersheell
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
A documentação interativa estará em http://localhost:8000/docs.

**Treinar um modelo**
- Treinar com CSV/Parquet (features + target):
```powersheell
	python .\src\train.py --data .\data\train.csv --target target
```
- Treinar com dados sintéticos:
```powersheell
	python .\src\train.py
```
- Saida: models/model.joblib e models/metadata.json.

**Formato de dados esperado**
- CSV/Parquet com cabeçalho. Separa por , ou ; (o script tenta detectar).
- Exemplo mínimo (6 features + target):
```csv
	area;quartos;banheiros;idade;bairro_score;dist_centro;target
	40;2;1;1;87.21;1;174502
```
- Para series temporais (ex: previsão do dolar) use janelas(lags):
```csv
	date,lag_6,lag_5,lag_4,lag_3,lag_2,lag_1,target
	2025-12-01,5.60,5.61,5.62,5.63,5.64,5.65,5.66
```
**API — Uso**
- Endpoint: POST /predict
- Payload:
```json
{
  "features": [5.63, 5.42, 5.54, 5.43, 5.45, 5.39],
}
```
- Resposta:
```json
{
  "prediction": 5.476666666666667,
  "model_version": "rf-100-v1",
  "api_version": "1.0.0"
}
```

- Endpoint: GET /health
- Resposta:
```json
{
	"status": "ok",
	"service": "prediction-api",
	"version": "1.0.0"
}
```

**Metadata do modelo**
- models/metadata.json inclui:
	- model_version: versão do artefato
	- n_features: número de features
	- feature_names: ordem esperada das colunas
		Use feature_names para validar /mapear entradas antes da previsão.

**logging**
- Requisições e previsões gravadas via log (arquivo logs.log)
- Recomenda-se armazenar logs e metricas (latencia,erros, drift) em sistema centralizado(ELK/CloudWatch/Prometheus).

**Aplicações práticas**
- Previsão de cambio (dolar), commodities, preços imobiliarios.
- Previsão de demanda e gestão de estoque.
- Manutenção preditiva (sensores - tempo ate falha).
- Scoring de credito.