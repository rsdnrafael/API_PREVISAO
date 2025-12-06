import argparse
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.datasets import make_regression

OUT_DIR = Path("models")
OUT_DIR.mkdir(exist_ok=True)

def load_dataset(path: str):
    from csv import Sniffer
    p = Path(path)
    if p.suffix.lower() in [".csv"]:
        with p.open("r", encoding="utf-8", newline="") as f:
            sample = f.read(4096)
            try:
                dialect = Sniffer().sniff(sample, delimiters=",;|\t")
                sep = dialect.delimiter
            except Exception:
                sep = ","
        df = pd.read_csv(p, sep=sep)
        if df.shape[1] == 1 and sep != ";":
            df = pd.read_csv(p, sep=";")
        df.columns = df.columns.str.strip()
        df.columns = df.columns.str.replace("\ufeff", "", regex=False)
        return df

    if p.suffix.lower() in [".parquet"]:
        df = pd.read_parquet(p)
        df.columns = df.columns.str.strip()
        df.columns = df.columns.str.replace("\ufeff", "", regex=False)
        return df

    raise ValueError("Formato de arquivo não suportado. Use .csv ou .parqut")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=str, default=None, help="Caminho para CSV/Parquet com features + target")
    parser.add_argument("--target", type=str, default="target", help="Nome da coluna target")
    parser.add_argument("--out", type=str, default="models/model.joblib", help="Caminho de saida do modelo")
    args = parser.parse_args()

    if args.data:
        df = load_dataset(args.data)
        if args.target not in df.columns:
            raise ValueError(f"Coluna target '{args.target}' não encontrada no dataset")
        feature_cols = [c for c in df.columns if c != args.target]
        X = df[feature_cols].values
        y = df[args.target].values
    else:
        X, y = make_regression(n_samples=2000, n_features=6, noise=0.2, random_state=42)
        feature_cols = [f"f{i+1}" for i in range(X.shape[1])]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("rf", RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
    ])

    pipe.fit(X_train, y_train)

    MODEL_PATH = Path(args.out)
    joblib.dump(pipe, MODEL_PATH)

    metadata = {
        "model_version": "rf-100-v1",
        "n_features": X.shape[1],
        "feature_names": feature_cols
    }
    with open(MODEL_PATH.parent / "metadata.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    print(f"Modelo salvo em {MODEL_PATH}")
    print(f"Metadata salva em {MODEL_PATH.parent / 'metadata.json'}")

if __name__ == "__main__":
    main()