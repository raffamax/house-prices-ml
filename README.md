# House Prices API

Serviço de **predição de preços de imóveis (Ames Housing)** com **FastAPI** e **scikit-learn**, pensado para ser **leve em produção** (somente inferência).  
Você **treina localmente** e publica apenas o artefato `artifacts/model.pkl`. O projeto inclui:

- **Treino local** com normalização dos nomes das colunas (remove espaços, `/` e `-`, ex.: `1st Flr SF` → `1stFlrSF`);
- **API de inferência** que aceita **payload parcial** e normaliza nomes quando o modelo foi treinado em modo “canônico”;
- **Swagger/OpenAPI** em `http://127.0.0.1:8000/docs`;
- **Render** pronto via `render.yaml` (opcional).

---

## ✨ O que você recebe

- **Treino (`src/train.py`)**

  - Pré-processamento: `SimpleImputer(median)` (numéricos) e `SimpleImputer(most_frequent)` + `OneHotEncoder(handle_unknown="ignore")` (categóricos);
  - Modelo: `RandomForestRegressor(n_estimators=400, n_jobs=1, random_state=42)`;
  - Normalização de nomes (colunas com espaço/`/`/`-` viram **canônicas**);
  - Artefato salvo em `artifacts/model.pkl` com metadados: `num_cols`, `cat_cols`, `canonicalized=True`.

- **API (`app/main.py`)**

  - Carrega o artefato **uma única vez** no startup;
  - `GET /health` e `POST /predict` (recebe JSON, monta automaticamente colunas faltantes com `NaN`);
  - Se `canonicalized=True`, normaliza nomes do payload (ex.: `"Year Remod/Add"` → `YearRemodAdd`);
  - **Swagger/OpenAPI** em `/docs`.

- **Schema (`app/schemas.py`)**

  - Campos descritos para o Swagger;
  - **Aliases** para nomes com espaço (compatível com CSVs do Kaggle).

- **Deploy Render (`render.yaml`)** (opcional)
  - Build/Start prontos com `gunicorn + uvicorn`;
  - Variáveis para limitar threads de BLAS (evita picos de RAM no plano Free).

---

## 📁 Estrutura de Pastas

```
house-prices/
├─ app/
│  ├─ main.py                 # API: carrega model.pkl e expõe /predict
│  └─ schemas.py              # Pydantic schemas + descriptions + example p/ Swagger
├─ src/
│  └─ train.py                # Treino local (gera artifacts/model.pkl)
├─ artifacts/
│  └─ model.pkl               # artefato do modelo (gerado pelo treino)
├─ data/
│  └─ train.csv               # dataset local
├─ requirements.txt
├─ render.yaml
├─ .gitignore
└─ README.md
```

---

🧠 Como o modelo é treinado
Numéricos: SimpleImputer(strategy="median")

Categóricos: SimpleImputer(strategy="most_frequent") + OneHotEncoder(handle_unknown="ignore")

Regressor: RandomForestRegressor(n_estimators=400, n_jobs=1, random_state=42)

Seleção de features: usa apenas as colunas existentes no seu CSV (lista de candidatos ampla e típica do Ames).

O artefato salva num_cols e cat_cols para garantir a mesma ordem de colunas na inferência.

## Treinar localmente

1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `python scripts/generate_dataset.py` -> cria `data/ames_housing.csv`
4. `python src/train.py` → cria `artifacts/model.pkl`.
5. `uvicorn app.main:app --reload --port 8000`

abra http://127.0.0.1:8000/docs
