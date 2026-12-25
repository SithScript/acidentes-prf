"""Camada Bronze: extrai o arquivo da PRF para data/bronze, sem alterar o conteudo."""

import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_ORIGEM = Path.home() / "Downloads" / "datatran2025.zip"
PASTA_BRONZE = RAIZ / "data" / "bronze"


def executar() -> None:
    if not ARQUIVO_ORIGEM.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {ARQUIVO_ORIGEM}. Baixe-o no portal da PRF"
        )

    PASTA_BRONZE.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(ARQUIVO_ORIGEM) as arquivo_zip:
        nomes = arquivo_zip.namelist()
        arquivo_zip.extractall(PASTA_BRONZE)

    print(f"Bronze: {nomes} extraído(s) em {PASTA_BRONZE}")


if __name__ == "__main__":
    executar()
