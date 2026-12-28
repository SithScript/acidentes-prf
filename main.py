"""Executa o pipeline completo: Bronze -> Silver -> Gold."""

from src import bronze, gold, silver

def main() -> None:
    bronze.executar()
    silver.executar()
    gold.executar()
    print("Pipeline concluído.")

if __name__ == "__main__":
    main()