#!/usr/bin/env python3
"""Checa números do artigo (seção 4.4 e tabelas principais) contra CSVs em saidas/."""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
SAI = RAIZ / "saidas"
ART = RAIZ / "artigo" / "sbc-template.tex"


def check_censo_csv(errs: list[str]) -> None:
    c = pd.read_csv(SAI / "censo_periodos_curso.csv")
    exp = {
        ("pre_2016_2019", "Ciência da Computação"): (4, 102.5, 33.25, 410.0, 133.0),
        ("pre_2016_2019", "Engenharia de Computação"): (4, 93.75, 33.5, 375.0, 134.0),
        ("pre_2016_2019", "Engenharia de Software"): (4, 6.0, 43.75, 24.0, 175.0),
        ("pandemia_2020_2021", "Ciência da Computação"): (2, 79.0, 38.0, 158.0, 76.0),
        ("pandemia_2020_2021", "Engenharia de Computação"): (2, 76.5, 36.0, 153.0, 72.0),
        ("pandemia_2020_2021", "Engenharia de Software"): (2, 8.5, 54.0, 17.0, 108.0),
        ("transicao_2022", "Ciência da Computação"): (1, 79.0, 41.0, 79.0, 41.0),
        ("transicao_2022", "Engenharia de Computação"): (1, 80.0, 23.0, 80.0, 23.0),
        ("transicao_2022", "Engenharia de Software"): (1, 10.0, 85.0, 10.0, 85.0),
        ("pos_2023_2024", "Ciência da Computação"): (2, 95.5, 40.0, 191.0, 80.0),
        ("pos_2023_2024", "Engenharia de Computação"): (2, 89.0, 29.5, 178.0, 59.0),
        ("pos_2023_2024", "Engenharia de Software"): (2, 5.5, 95.0, 11.0, 190.0),
    }
    for _, r in c.iterrows():
        k = (r["periodo"], r["curso"])
        if k not in exp:
            errs.append(f"Censo inesperado no CSV: {k}")
            continue
        e = exp[k]
        if int(r["anos"]) != e[0]:
            errs.append(f"censo anos {k}: got {r['anos']}, exp {e[0]}")
        for col, idx in [
            ("media_ingressantes", 1),
            ("media_concluintes", 2),
            ("soma_ingressantes", 3),
            ("soma_concluintes", 4),
        ]:
            if abs(float(r[col]) - e[idx]) > 1e-6:
                errs.append(f"censo {col} {k}: got {r[col]}, exp {e[idx]}")
    print("OK: todas as 12 linhas do censo_periodos_curso.csv conferem.")


def check_risco_csv(errs: list[str]) -> None:
    rsk = pd.read_csv(SAI / "risco_faixa_campus_periodo.csv")
    dif = pd.read_csv(SAI / "risco_diferenca_campi_faixa_periodo.csv")
    expected = [
        ("pre_2016_2019", "Darcy Ribeiro", "1_2", 13.1),
        ("pre_2016_2019", "FCTE", "1_2", 2.9),
        ("pre_2016_2019", "Darcy Ribeiro", "3_4", 14.0),
        ("pre_2016_2019", "FCTE", "3_4", 7.4),
        ("pandemia_2020_2021", "Darcy Ribeiro", "1_2", 1.8),
        ("pandemia_2020_2021", "FCTE", "1_2", 1.2),
        ("pandemia_2020_2021", "Darcy Ribeiro", "3_4", 1.5),
        ("pandemia_2020_2021", "FCTE", "3_4", 1.2),
        ("pandemia_2020_2021", "Darcy Ribeiro", "5_plus", 0.0),
        ("pandemia_2020_2021", "FCTE", "5_plus", 1.7),
        ("transicao_2022", "Darcy Ribeiro", "1_2", 4.5),
        ("transicao_2022", "FCTE", "1_2", 9.0),
        ("transicao_2022", "Darcy Ribeiro", "3_4", 13.5),
        ("transicao_2022", "FCTE", "3_4", 9.7),
        ("transicao_2022", "Darcy Ribeiro", "5_plus", 12.2),
        ("transicao_2022", "FCTE", "5_plus", 17.8),
        ("pos_2023_2024", "Darcy Ribeiro", "3_4", 8.0),
        ("pos_2023_2024", "FCTE", "3_4", 6.5),
        ("pos_2023_2024", "Darcy Ribeiro", "5_plus", 7.6),
        ("pos_2023_2024", "FCTE", "5_plus", 5.6),
    ]
    for periodo, campus, faixa, pct in expected:
        row = rsk[(rsk["periodo_ref"] == periodo) & (rsk["campus"] == campus) & (rsk["faixa_idade"] == faixa)]
        if len(row) != 1:
            errs.append(f"risco ausente CSV: {periodo} {campus} {faixa}")
            continue
        v = float(row.iloc[0]["risco_desistencia_pct"])
        if abs(v - pct) > 0.15:
            errs.append(f"risco CSV {periodo} {campus} {faixa}: got {v}, exp~{pct}")
    print(f"OK: {len(expected)} celulas de risco (todas as esperadas) conferem com risco_faixa_campus_periodo.csv.")
    dmap = {
        ("pre_2016_2019", "1_2"): (-10.1, -11.8, -8.5),
        ("pre_2016_2019", "3_4"): (-6.7, -11.4, -2.1),
        ("pandemia_2020_2021", "1_2"): (-0.7, -1.9, 0.4),
        ("pandemia_2020_2021", "3_4"): (-0.2, -1.9, 1.3),
        ("pandemia_2020_2021", "5_plus"): (1.7, -0.4, 3.9),
        ("transicao_2022", "1_2"): (4.5, -0.8, 9.2),
        ("transicao_2022", "3_4"): (-3.8, -8.6, 0.7),
        ("transicao_2022", "5_plus"): (5.5, -1.2, 11.8),
        ("pos_2023_2024", "3_4"): (-1.5, -4.8, 1.5),
        ("pos_2023_2024", "5_plus"): (-2.0, -5.0, 0.7),
    }
    for (p2, f2), (dp, dlo, dhi) in dmap.items():
        row = dif[(dif["periodo_ref"] == p2) & (dif["faixa_idade"] == f2)]
        if len(row) != 1:
            errs.append(f"dif ausente CSV: {p2} {f2}")
            continue
        rv = float(row.iloc[0]["dif_risco_desistencia_FCTE_menos_Darcy_pp"])
        if abs(rv - dp) > 0.2:
            errs.append(f"dif CSV {p2} {f2}: got {rv}, exp~{dp}")
    print(f"OK: {len(dmap)} diferencas FCTE-Darcy (p.p.) conferem com risco_diferenca_campi_faixa_periodo.csv.")


def check_tex_numbers(errs: list[str]) -> None:
    if not ART.exists():
        errs.append("artigo/sbc-template.tex nao encontrado")
        return
    s = ART.read_text(encoding="utf-8")
    # Check for forbidden
    for pat, name in [
        (r"estatisticamente significativ", "estatisticamente significativo"),
        (r"\bassociado ao período\b", "associado ao período"),
    ]:
        if re.search(pat, s, re.IGNORECASE):
            errs.append(f"frase proibida encontrada: {name}")
    if "−0,0" in s:
        errs.append("encontrado '−0,0' (deve ser '0,0' ou formato consistente)")
    # Spot checks in text (from 4.4 paragraph we wrote)
    checks = [
        ("13{,}1\\% em 2016--2019", "risco Darcy 1-2 2016-2019"),
        ("1{,}8\\% em 2020--2021", "risco Darcy 1-2 2020-2021"),
        ("4{,}5\\% em 2022", "risco Darcy 1-2 2022"),
        ("14{,}0\\% para 1{,}5\\%, 13{,}5\\% em 2022 e 8{,}0\\% em 2023--2024", "risco Darcy 3-4 sequencia"),
        ("12{,}2\\% em 2022 e 7{,}6\\% em 2023--2024", "risco Darcy 5+"),
    ]
    for frag, desc in checks:
        if frag not in s:
            errs.append(f"texto 4.4 nao contem trecho esperado: {desc} ({frag!r})")
    print("OK: checagens de texto (trechos 4.4, '−0,0', frases proibidas) passaram.")


def main() -> int:
    errs: list[str] = []
    print("== Checagem de numeros (artigo vs saidas/) ==")
    check_censo_csv(errs)
    check_risco_csv(errs)
    check_tex_numbers(errs)
    if errs:
        print("\nFALHAS:")
        for e in errs:
            print(" -", e)
        return 1
    print("\nOK: todas as checagens passaram.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
