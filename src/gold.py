"""Camada Gold: agrega os acidentes com SQL no DuckDB, uma tabela por pergunta."""

from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_SILVER = RAIZ / "data" / "silver" / "acidentes.parquet"
PASTA_GOLD = RAIZ / "data" / "gold"

CONSULTAS = {
    "mortes_por_rodovia": """
        SELECT
            uf,
            br,
            COUNT(*) AS acidentes,
            SUM(mortos) AS mortos,
            ROUND(100.0 * SUM(mortos) / COUNT(*), 1) AS mortos_por_100_acidentes
        FROM silver
        WHERE br IS NOT NULL
        GROUP BY uf, br
        ORDER BY mortos DESC
    """,
    "letalidade_por_dia": """
        SELECT
            ISODOW(data) AS numero_dia,
            dia_semana,
            COUNT(*) AS acidentes,
            SUM(mortos) AS mortos,
            ROUND(100.0 * SUM(mortos) / COUNT(*), 1) AS mortos_por_100_acidentes
        FROM silver
        GROUP BY numero_dia, dia_semana
        ORDER BY numero_dia
    """,
    "letalidade_por_hora": """
        SELECT
            hora,
            COUNT(*) AS acidentes,
            SUM(mortos) AS mortos,
            ROUND(100.0 * SUM(mortos) / COUNT(*), 1) AS mortos_por_100_acidentes
        FROM silver
        GROUP BY hora
        ORDER BY hora
    """,
    "mortes_por_causa": """
        SELECT
            causa_acidente,
            COUNT(*) AS acidentes,
            SUM(mortos) AS mortos,
            ROUND(100.0 * SUM(mortos) / COUNT(*), 1) AS mortos_por_100_acidentes
        FROM silver
        GROUP BY causa_acidente
        ORDER BY mortos DESC
    """,
}

def executar() -> None:
    PASTA_GOLD.mkdir(parents=True, exist_ok=True)

    with duckdb.connect() as con:
        con.execute(
            f"CREATE VIEW silver AS SELECT * FROM read_parquet('{ARQUIVO_SILVER.as_posix()}')"
        )
        for nome, consulta in CONSULTAS.items():
            destino = PASTA_GOLD / f"{nome}.parquet"
            con.execute(f"COPY ({consulta}) TO '{destino.as_posix()}' (FORMAT parquet)")
            print(f"Gold: {destino.name} gravado")

if __name__ == "__main__":
    executar()
