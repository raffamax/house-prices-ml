from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
import joblib
import re

DATA_PATH = Path("data/ames_housing.csv")
ARTIFACTS_DIR = Path("artifacts")
ARTIFACTS_DIR.mkdir(exist_ok=True, parents=True)
MODEL_PATH = ARTIFACTS_DIR / "model.pkl"

def canonical(col: str) -> str:
    col = col.strip()
    col = re.sub(r"[\s/\-]+", "", col)
    return col

NUM_COLS_CANDIDATES = [
    "LotArea","OverallQual","OverallCond","YearBuilt","YearRemodAdd",
    "MasVnrArea","BsmtFinSF1","BsmtFinSF2","BsmtUnfSF","TotalBsmtSF",
    "1stFlrSF","2ndFlrSF","LowQualFinSF","GrLivArea","BsmtFullBath",
    "BsmtHalfBath","FullBath","HalfBath","BedroomAbvGr","KitchenAbvGr",
    "TotRmsAbvGrd","Fireplaces","GarageCars","GarageArea","GarageYrBlt",
    "WoodDeckSF","OpenPorchSF","EnclosedPorch","3SsnPorch","ScreenPorch",
    "PoolArea","MiscVal","MoSold","YrSold"
]
CAT_COLS_CANDIDATES = [
    "MSSubClass","MSZoning","Street","Alley","LotShape","LandContour",
    "Utilities","LotConfig","LandSlope","Neighborhood","Condition1",
    "Condition2","BldgType","HouseStyle","RoofStyle","RoofMatl",
    "Exterior1st","Exterior2nd","MasVnrType","ExterQual","ExterCond",
    "Foundation","BsmtQual","BsmtCond","BsmtExposure","BsmtFinType1",
    "BsmtFinType2","Heating","HeatingQC","CentralAir","Electrical",
    "KitchenQual","Functional","FireplaceQu","GarageType","GarageFinish",
    "GarageQual","GarageCond","PavedDrive","PoolQC","Fence",
    "MiscFeature","SaleType","SaleCondition"
]

TARGET = "SalePrice"

def main():
    df_raw = pd.read_csv(DATA_PATH)
    df = df_raw.rename(columns={c: canonical(c) for c in df_raw.columns})

    if TARGET not in df.columns:
        raise ValueError(f"Coluna alvo '{TARGET}' não encontrada após normalização.")

    num_cols = [c for c in NUM_COLS_CANDIDATES if c in df.columns]
    cat_cols = [c for c in CAT_COLS_CANDIDATES if c in df.columns]

    y = df[TARGET]
    X = df[num_cols + cat_cols]

    num_pipe = Pipeline([("imp", SimpleImputer(strategy="median"))])
    cat_pipe = Pipeline([
        ("imp", SimpleImputer(strategy="most_frequent")),
        ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])

    pre = ColumnTransformer([
        ("num", num_pipe, num_cols),
        ("cat", cat_pipe, cat_cols),
    ], remainder="drop", n_jobs=1)

    model = RandomForestRegressor(
        n_estimators=400,
        max_depth=None,
        n_jobs=1,            # evita pico de RAM no Render Free
        random_state=42,
    )

    pipe = Pipeline([("pre", pre), ("model", model)])
    pipe.fit(X, y)

    joblib.dump({
        "pipeline": pipe,
        "num_cols": num_cols,
        "cat_cols": cat_cols,
        "canonicalized": True
    }, MODEL_PATH)

    print("✅ Treino concluído. Features usadas:")
    print({"num": num_cols, "cat": cat_cols})
    print(f"✅ Modelo salvo em {MODEL_PATH.resolve()}")

if __name__ == "__main__":
    main()
