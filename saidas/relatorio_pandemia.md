# Relatório — Análise do período pandêmico (regenerado)

Gerado automaticamente a partir de `dados_tratados/` via `scripts/analise_pandemia.py`. Nenhum número digitado manualmente.

## Períodos (anos de referência)

- Pré: **2016–2019** (`pre_2016_2019`).
- Pandemia: **2020–2021** (`pandemia_2020_2021`).
- Transição: **2022** (`transicao_2022`).
- Pós: **2023–2024** (`pos_2023_2024`).

Semestres letivos não coincidem com anos de referência; periodização é descritiva.

## Arquivos gerados

- `saidas/censo_periodos_curso.csv`, `saidas/censo_periodos_campus.csv`
- `saidas/risco_anual_coorte.csv`
- `saidas/risco_faixa_campus_periodo.csv`, `saidas/risco_diferenca_campi_faixa_periodo.csv`
- `saidas/fig_risco_desistencia_anual.png` (tons de cinza, marcadores/linhas distintas por coorte)
- `saidas/adiamento_coortes_2019_2020.csv` (foco 2019/2020 em `pos_2023_2024`; base exclui `pandemia_2020_2021`)
- `saidas/risco_sensibilidade_2020_2022_por_curso.csv`
- `saidas/tabela_censo_pandemia.tex`, `saidas/tabela_risco_pandemia_faixas.tex`

## Validação

- Soma TAP+TCA+TDA máx |dif−100| (p.p.): **0.000000**.
- máx |TADA−TDA| na base: **58.947368** (colunas presentes; interpretação depende do dicionário Inep).
- máx |TCAN−TCA|: **55.395683**.

Coortes na trajetória: [2015, 2016, 2017, 2018, 2019, 2020]. Coortes >=2021: nenhuma (limitação).

## Nota Censo (Eng. Software)

Ingressantes de Engenharia de Software no Censo refletem em parte o ingresso via Área Básica de Ingresso; contagens por código de curso não são comparáveis diretamente como ingressantes diretos em todos os anos. A elevação de concluintes em 2022–2024 pode refletir maturação do curso.
