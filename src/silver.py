"""Camada Silver: limpa e tipa os acidentes da PRF com Pandas e grava em Parquet"""

from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_BRONZE = RAIZ / "data" / "bronze" / "datatran2025.csv"
ARQUIVO_SILVER = RAIZ / "data" / "silver" / "acidentes.parquet"

COLUNAS = {
    "id": "id",
    "data_inversa": "data",
    "dia_semana": "dia_semana",
    "horario": "horario",
    "uf": "uf",
    "br": "br",
    "km": "km",
    "municipio": "municipio",
    "causa_acidente": "causa_acidente",
    "tipo_acidente": "tipo_acidente",
    "classificacao_acidente": "classificacao_acidente",
    "fase_dia": "fase_dia",
    "condicao_metereologica": "condicao_meteorologica",
    "pessoas": "pessoas",
    "mortos": "mortos",
    "feridos_leves": "feridos_leves",
    "feridos_graves": "feridos_graves",
    "veiculos": "veiculos",
    "latitude": "latitude",
    "longitude": "longitude",
}


def ler() -> pd.read_csv:
    return pd.read_csv(
        ARQUIVO_BRONZE,
        sep=";",
        encoding="latin-1",
        decimal=",",
        na_values=["NA"],
    )


def transformar(df: pd.DataFrame) -> pd.DataFrame:
    df = df[list(COLUNAS)].rename(columns=COLUNAS)

    df["data"] = pd.to_datetime(df["data"], format="%Y-%m-%d")
    df["hora"] = pd.to_datetime(df["horario"], format="%H:%M:%S").dt.hour
    df = df.drop(columns="horario")

    df["br"] = df["br"].astype("Int64")

    for coluna in df.select_dtypes(include="str").columns:
        df[coluna] = df[coluna].str.strip()

    df = df.drop_duplicates(subset="id")
    return df


def gravar(df: pd.DataFrame) -> None:
    ARQUIVO_SILVER.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(ARQUIVO_SILVER, index=False)


def executar() -> None:
    bruto = ler()
    limpo = transformar(bruto)
    gravar(limpo)
    print(
        f"Silver: {len(bruto)} linhas lidas, {len(limpo)} gravadas em {ARQUIVO_SILVER}"
    )


if __name__ == "__main__":
    executar()
