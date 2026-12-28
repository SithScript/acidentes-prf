# Acidentes nas Rodovias Federais

Pipeline de dados em **arquitetura medalhão** (Bronze → Silver → Gold) sobre os
**72.529 acidentes** registrados pela Polícia Rodoviária Federal (PRF) nas
rodovias federais em 2025.

## Perguntas

1. Quais rodovias e estados concentram mais mortes?
2. Em que dia da semana e horário os acidentes são mais letais?
3. Quais causas mais matam?

Cada resposta traz o **total de mortos** e a **letalidade** (mortos a cada 100
acidentes): o total mostra onde há mais mortes; a letalidade, onde cada acidente
é mais grave.

## Resultados

### Rodovias

| UF | BR | Acidentes | Mortos | Mortos a cada 100 acidentes |
|---|---:|---:|---:|---:|
| MG | 381 | 2.845 | 158 | 5,6 |
| MG | 40 | 1.972 | 153 | 7,8 |
| BA | 101 | 956 | 153 | 16,0 |
| PR | 277 | 2.157 | 152 | 7,0 |
| SP | 116 | 3.249 | 152 | 4,7 |

A BR-101 na Bahia tem quase tantas mortes quanto a BR-381 em Minas Gerais, com
um terço dos acidentes: cada acidente ali é mais de três vezes mais letal que na
BR-116 em São Paulo.

### Dia e horário

- **Fim de semana:** domingo (10,3) e sábado (9,7) são os dias mais letais;
  de segunda a quinta, cerca de 7,4.
- **Madrugada:** a letalidade chega a 16,5 às 3h, mesmo com poucos acidentes.
- **Fim da tarde:** o maior número de mortes ocorre entre 18h e 19h, quando o
  volume de acidentes é alto.

### Causas

| Causa | Acidentes | Mortos | Mortos a cada 100 acidentes |
|---|---:|---:|---:|
| Transitar na contramão | 2.475 | 961 | 38,8 |
| Ausência de reação do condutor | 11.469 | 855 | 7,5 |
| Reação tardia ou ineficiente do condutor | 10.799 | 597 | 5,5 |
| Velocidade incompatível | 4.088 | 470 | 11,5 |
| Ultrapassagem indevida | 1.770 | 404 | 22,8 |

Acidentes com pedestres são os mais graves: "pedestre andava na pista" tem
letalidade de 41,6.

## Arquitetura

```
PRF (CSV em .zip)
      │
      ▼
┌──────────┐   pandas (ETL)   ┌──────────┐   SQL/DuckDB (ELT)   ┌──────────┐
│  BRONZE  │ ───────────────▶ │  SILVER  │ ───────────────────▶ │   GOLD   │
│ CSV bruto│                  │ Parquet  │                      │ Parquet  │
└──────────┘                  └──────────┘                      └──────────┘
```

| Camada | Conteúdo |
|---|---|
| **Bronze** | O CSV original da PRF, sem alterações (21 MB) |
| **Silver** | Dados limpos e tipados: codificação, datas, horas, decimais, sem duplicatas (Parquet, 2,6 MB) |
| **Gold** | Uma tabela por pergunta, com totais e letalidade |

**Decisões técnicas:**

- **Silver em pandas (ETL):** a limpeza exige lógica de programação (codificação
  Latin-1, separador `;`, vírgula decimal, conversão de datas e horas).
- **Gold em SQL (ELT):** agregações sobre dados já organizados, executadas pelo
  DuckDB diretamente sobre o Parquet.
- **Parquet:** guarda os tipos e ocupa cerca de 8 vezes menos que o CSV.
- **Idempotência:** cada etapa sobrescreve o que gera; rodar o pipeline de novo
  produz o mesmo resultado.

## Stack

Python 3.14 · pandas · PyArrow · DuckDB · Git

## Estrutura

```
acidentes-prf/
├── data/              (não versionada)
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── src/
│   ├── bronze.py      extrai o arquivo da PRF
│   ├── silver.py      limpa e tipa com pandas
│   └── gold.py        agrega com SQL no DuckDB
├── main.py            executa Bronze → Silver → Gold
└── requirements.txt
```

## Como executar

1. Clone o repositório e instale as dependências:

```powershell
git clone https://github.com/SithScript/acidentes-prf.git
cd acidentes-prf
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Baixe **"Acidentes 2025 (Agrupados por ocorrência)"** no
   [portal de dados abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf)
   e deixe o arquivo `datatran2025.zip` na pasta **Downloads**.

3. Execute o pipeline:

```powershell
python main.py
```

## Limitações

- Os dados cobrem apenas os acidentes registrados pela PRF em **rodovias
  federais**; não incluem rodovias estaduais nem vias urbanas.
- A causa é a **causa presumível** registrada no boletim de ocorrência.

## Fonte

[Polícia Rodoviária Federal: dados abertos de acidentes](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf)

## Autor

**Leofredo Junior**
[LinkedIn](https://www.linkedin.com/in/leofredomrjunior) · [GitHub](https://github.com/SithScript)