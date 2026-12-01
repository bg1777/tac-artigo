#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análise do período pandêmico (Tarefa 1, instruções atualizadas).
Períodos (ano de referência): pré 2016–2019, pandemia 2020–2021, transição 2022, pós 2023–2024.
Saídas em saidas/. Nenhum número digitado à mão: calculado a partir de dados_tratados/.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
TRAT = RAIZ / "dados_tratados"
SAI = RAIZ / "saidas"
SAI.mkdir(exist_ok=True)

CURSO_TO_CAMPUS = {
    "Ciência da Computação": "Darcy Ribeiro",
    "Engenharia de Computação": "Darcy Ribeiro",
    "Engenharia de Software": "FCTE",
}


def wilson(k, n, z=1.96):
    k = np.asarray(k, dtype=float)
    n = np.asarray(n, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        p = np.where(n > 0, k / n, np.nan)
    out_p, out_lo, out_hi = [], [], []
    for ki, ni, pi in zip(k, n, p):
        if ni <= 0 or np.isnan(pi):
            out_p.append(np.nan)
            out_lo.append(np.nan)
            out_hi.append(np.nan)
            continue
        d = 1 + z * z / ni
        c = (pi + z * z / (2 * ni)) / d
        h = z * np.sqrt(pi * (1 - pi) / ni + z * z / (4 * ni * ni)) / d
        lo = max(0.0, c - h)
        hi = min(1.0, c + h)
        out_p.append(100.0 * pi)
        out_lo.append(100.0 * lo)
        out_hi.append(100.0 * hi)
    return np.array(out_p), np.array(out_lo), np.array(out_hi)


def newcombe(k1, n1, k2, n2):
    # k1,n1 = FCTE; k2,n2 = Darcy
    if n1 <= 0 or n2 <= 0:
        return (np.nan, np.nan, np.nan)
    p1, l1, u1 = wilson(np.array([k1]), np.array([n1]))
    p2, l2, u2 = wilson(np.array([k2]), np.array([n2]))
    p1f, l1f, u1f = float(p1[0]) / 100.0, float(l1[0]) / 100.0, float(u1[0]) / 100.0
    p2f, l2f, u2f = float(p2[0]) / 100.0, float(l2[0]) / 100.0, float(u2[0]) / 100.0
    if any(np.isnan(x) for x in [p1f, l1f, u1f, p2f, l2f, u2f]):
        return (np.nan, np.nan, np.nan)
    d = p1f - p2f
    lo = d - np.sqrt((p1f - l1f) ** 2 + (u2f - p2f) ** 2)
    hi = d + np.sqrt((u1f - p1f) ** 2 + (p2f - l2f) ** 2)
    return 100.0 * d, 100.0 * lo, 100.0 * hi


def fmt_pct(p, lo, hi):
    if pd.isna(p):
        return "NA"
    return f"{p:.1f} [{lo:.1f}; {hi:.1f}]".replace(".", ",")


def periodo_censo(y):
    if 2016 <= y <= 2019:
        return "pre_2016_2019"
    if 2020 <= y <= 2021:
        return "pandemia_2020_2021"
    if y == 2022:
        return "transicao_2022"
    if 2023 <= y <= 2024:
        return "pos_2023_2024"
    return None


def periodo_ref(y):
    if 2016 <= y <= 2019:
        return "pre_2016_2019"
    if 2020 <= y <= 2021:
        return "pandemia_2020_2021"
    if y == 2022:
        return "transicao_2022"
    if 2023 <= y <= 2024:
        return "pos_2023_2024"
    return None


def main():
    t = pd.read_csv(TRAT / "base_trajetoria.csv")
    c = pd.read_csv(TRAT / "censo_unb_3cursos.csv")

    # (a) Censo por 4 períodos
    c2 = c.copy()
    c2["periodo"] = c2["NU_ANO_CENSO"].map(periodo_censo)
    c2 = c2[c2["periodo"].notna()].copy()
    censo_agg = (
        c2.groupby(["periodo", "curso"], as_index=False)
        .agg(
            anos=("NU_ANO_CENSO", "nunique"),
            media_ingressantes=("QT_ING", "mean"),
            media_concluintes=("QT_CONC", "mean"),
            soma_ingressantes=("QT_ING", "sum"),
            soma_concluintes=("QT_CONC", "sum"),
        )
        .sort_values(["periodo", "curso"])
    )
    c2["campus"] = c2["curso"].map(CURSO_TO_CAMPUS)
    censo_agg_campus = (
        c2.groupby(["periodo", "campus"], as_index=False)
        .agg(
            anos=("NU_ANO_CENSO", "nunique"),
            media_ingressantes=("QT_ING", "mean"),
            media_concluintes=("QT_CONC", "mean"),
            soma_ingressantes=("QT_ING", "sum"),
            soma_concluintes=("QT_CONC", "sum"),
        )
        .sort_values(["periodo", "campus"])
    )
    censo_agg.to_csv(SAI / "censo_periodos_curso.csv", index=False)
    censo_agg_campus.to_csv(SAI / "censo_periodos_campus.csv", index=False)
    print("Wrote saidas/censo_periodos_curso.csv, saidas/censo_periodos_campus.csv")

    # Build annual risk table
    t2 = t.copy().sort_values(["CO_CURSO", "NU_ANO_INGRESSO", "NU_ANO_REFERENCIA"])
    risco_rows = []
    for (_co_curso, co_ing), g in t2.groupby(["CO_CURSO", "NU_ANO_INGRESSO"]):
        g = g.sort_values("NU_ANO_REFERENCIA").reset_index(drop=True)
        for idx, row in g.iterrows():
            t_ref = int(row["NU_ANO_REFERENCIA"])
            idade = int(row["NU_ANO_REFERENCIA"] - row["NU_ANO_INGRESSO"])
            curso = row["curso"]
            campus = row["campus"]
            if idx == 0:
                at_risk = int(row["QT_INGRESSANTE"])
            else:
                prev = g.loc[idx - 1]
                at_risk = int(prev["QT_PERMANENCIA"])
            desist_t = int(row["QT_DESISTENCIA"])
            concl_t = int(row["QT_CONCLUINTE"])
            if at_risk <= 0:
                risco_desist = np.nan
                risco_concl = np.nan
            else:
                risco_desist = desist_t / at_risk
                risco_concl = concl_t / at_risk
            risco_rows.append(
                {
                    "CO_CURSO": _co_curso,
                    "NU_ANO_INGRESSO": int(co_ing),
                    "NU_ANO_REFERENCIA": t_ref,
                    "idade_coorte": idade,
                    "curso": curso,
                    "campus": campus,
                    "at_risk_start": at_risk,
                    "desistencias_ano": desist_t,
                    "conclusoes_ano": concl_t,
                    "risco_desistencia_anual": risco_desist,
                    "risco_conclusao_anual": risco_concl,
                    "periodo_ref": periodo_ref(t_ref),
                }
            )
    risco_df = pd.DataFrame(risco_rows)
    risco_df.to_csv(SAI / "risco_anual_coorte.csv", index=False)
    print("Wrote saidas/risco_anual_coorte.csv")
    # faixa 1_2,3_4,5_plus
    def faixa_idade(a):
        if a <= 2:
            return "1_2"
        if a <= 4:
            return "3_4"
        return "5_plus"

    risco_df["faixa_idade"] = risco_df["idade_coorte"].map(faixa_idade)
    risco_faixa = risco_df[risco_df["periodo_ref"].notna()].copy()
    agg = (
        risco_faixa.groupby(["periodo_ref", "campus", "faixa_idade"], as_index=False)
        .agg(
            at_risk_soma=("at_risk_start", "sum"),
            desist_soma=("desistencias_ano", "sum"),
            concl_soma=("conclusoes_ano", "sum"),
            n_observacoes=("at_risk_start", "count"),
        )
        .sort_values(["periodo_ref", "campus", "faixa_idade"])
    )
    p_des, lo_des, hi_des = wilson(agg["desist_soma"].values, agg["at_risk_soma"].values)
    p_con, lo_con, hi_con = wilson(agg["concl_soma"].values, agg["at_risk_soma"].values)
    agg["risco_desistencia_pct"] = p_des
    agg["risco_desistencia_ic_lo"] = lo_des
    agg["risco_desistencia_ic_hi"] = hi_des
    agg["risco_desistencia_fmt"] = [fmt_pct(a, b, c) for a, b, c in zip(p_des, lo_des, hi_des)]
    agg["risco_conclusao_pct"] = p_con
    agg["risco_conclusao_ic_lo"] = lo_con
    agg["risco_conclusao_ic_hi"] = hi_con
    agg["risco_conclusao_fmt"] = [fmt_pct(a, b, c) for a, b, c in zip(p_con, lo_con, hi_con)]
    agg["aviso_baixa_precisao_at_risk_menor_30"] = agg["at_risk_soma"] < 30
    agg.to_csv(SAI / "risco_faixa_campus_periodo.csv", index=False)
    print("Wrote saidas/risco_faixa_campus_periodo.csv")

    # diferenças FCTE - Darcy
    dif_rows = []
    for (periodo, faixa), g in agg.groupby(["periodo_ref", "faixa_idade"]):
        gf = g[g["campus"] == "FCTE"]
        gd = g[g["campus"] == "Darcy Ribeiro"]
        if len(gf) == 0 or len(gd) == 0:
            continue
        gf = gf.iloc[0]
        gd = gd.iloc[0]
        d_des, lo_des, hi_des = newcombe(
            int(gf["desist_soma"]), int(gf["at_risk_soma"]), int(gd["desist_soma"]), int(gd["at_risk_soma"])
        )
        d_con, lo_con, hi_con = newcombe(
            int(gf["concl_soma"]), int(gf["at_risk_soma"]), int(gd["concl_soma"]), int(gd["at_risk_soma"])
        )
        dif_rows.append(
            {
                "periodo_ref": periodo,
                "faixa_idade": faixa,
                "dif_risco_desistencia_FCTE_menos_Darcy_pp": d_des,
                "dif_risco_desistencia_ic_lo": lo_des,
                "dif_risco_desistencia_ic_hi": hi_des,
                "dif_risco_desistencia_fmt": fmt_pct(d_des, lo_des, hi_des),
                "dif_risco_conclusao_FCTE_menos_Darcy_pp": d_con,
                "dif_risco_conclusao_ic_lo": lo_con,
                "dif_risco_conclusao_ic_hi": hi_con,
                "dif_risco_conclusao_fmt": fmt_pct(d_con, lo_con, hi_con),
                "at_risk_FCTE": int(gf["at_risk_soma"]),
                "at_risk_Darcy": int(gd["at_risk_soma"]),
            }
        )
    dif_df = pd.DataFrame(dif_rows).sort_values(["periodo_ref", "faixa_idade"])
    dif_df.to_csv(SAI / "risco_diferenca_campi_faixa_periodo.csv", index=False)
    print("Wrote saidas/risco_diferenca_campi_faixa_periodo.csv")
    # Figura: tons de cinza, marcadores/linhas distintas por coorte
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), sharey=True)
    estilos = ["o-", "s--", "^:", "D-.", "v-", "P--", "*:", "X-."]
    for ax_i, campus in enumerate(["Darcy Ribeiro", "FCTE"]):
        ax = axes[ax_i]
        rd = risco_df[risco_df["campus"] == campus]
        coortes = sorted(rd["NU_ANO_INGRESSO"].unique())
        for ci, co_ing in enumerate(coortes):
            g = rd[rd["NU_ANO_INGRESSO"] == co_ing].sort_values("NU_ANO_REFERENCIA")
            estilo = estilos[ci % len(estilos)]
            ax.plot(
                g["NU_ANO_REFERENCIA"],
                g["risco_desistencia_anual"] * 100,
                estilo,
                ms=4,
                color="0.15",
                markerfacecolor="white" if "-" in estilo and estilo != "o-" else "0.15",
                label=f"ing. {int(co_ing)}",
            )
        ax.axvspan(2020, 2021, color="0.85", alpha=1.0, label="2020–2021 (pandemia)")
        ax.axvspan(2022, 2022, color="0.92", alpha=1.0, label="2022 (transição)")
        ax.set_title(campus)
        ax.set_xlabel("Ano de referência")
        if ax_i == 0:
            ax.set_ylabel("Risco anual de desistência (%)")
        ax.set_xticks(sorted(risco_df["NU_ANO_REFERENCIA"].unique()))
        ax.tick_params(axis="x", rotation=45)
    axes[0].legend(fontsize=6, ncol=2)
    fig.tight_layout()
    fig.savefig(SAI / "fig_risco_desistencia_anual.png", dpi=200, facecolor="white")
    plt.close(fig)
    print("Wrote saidas/fig_risco_desistencia_anual.png")
    # (f) hipótese de adiamento: coortes 2019 e 2020 em pós 2023–2024 vs coortes anteriores (<2019) na mesma idade,
    # base de comparação exclui observações de 2020–2021 (periodo_ref pandemia_2020_2021 fora; base usa pre_2016_2019 e transicao_2022? Or only pre? "A base de comparação do adiamento deve excluir observações de 2020–2021" — so base = periodo_ref in {pre_2016_2019, transicao_2022, pos_2023_2024} except foco years? better: base = earlier cohorts (< foco) seen at same idade with periodo_ref != pandemia_2020_2021; foco = coortes 2019,2020 in periodo_ref == pos_2023_2024
    adi_rows = []
    foco_coortes = [2019, 2020]
    for idade in sorted(risco_df["idade_coorte"].unique()):
        base = risco_df[
            (risco_df["idade_coorte"] == idade)
            & (risco_df["NU_ANO_INGRESSO"] < 2019)
            & (risco_df["periodo_ref"].isin(["pre_2016_2019", "transicao_2022", "pos_2023_2024"]))
        ]
        foco = risco_df[
            (risco_df["idade_coorte"] == idade)
            & (risco_df["NU_ANO_INGRESSO"].isin(foco_coortes))
            & (risco_df["periodo_ref"] == "pos_2023_2024")
        ]
        if len(base) == 0 or len(foco) == 0:
            continue
        base_agg = base.groupby("campus").agg(at_risk=("at_risk_start", "sum"), desist=("desistencias_ano", "sum")).reset_index()
        foco_agg = foco.groupby(["campus", "NU_ANO_INGRESSO"]).agg(at_risk=("at_risk_start", "sum"), desist=("desistencias_ano", "sum")).reset_index()
        for _, fb in foco_agg.iterrows():
            campus = fb["campus"]
            bb = base_agg[base_agg["campus"] == campus]
            if len(bb) == 0:
                continue
            bb = bb.iloc[0]
            r_base = (bb["desist"] / bb["at_risk"] * 100) if bb["at_risk"] > 0 else np.nan
            r_foco = (fb["desist"] / fb["at_risk"] * 100) if fb["at_risk"] > 0 else np.nan
            if bb["at_risk"] > 0 and fb["at_risk"] > 0:
                dpp, dlo, dhi = newcombe(int(fb["desist"]), int(fb["at_risk"]), int(bb["desist"]), int(bb["at_risk"]))
            else:
                dpp, dlo, dhi = (np.nan, np.nan, np.nan)
            adi_rows.append(
                {
                    "idade_coorte": idade,
                    "campus": campus,
                    "coorte_foco": int(fb["NU_ANO_INGRESSO"]),
                    "periodo_foco": "pos_2023_2024",
                    "risco_desistencia_foco_pct": r_foco,
                    "at_risk_foco": int(fb["at_risk"]),
                    "desist_foco": int(fb["desist"]),
                    "risco_desistencia_base_coortes_anteriores_excl_2020_2021_pct": r_base,
                    "at_risk_base": int(bb["at_risk"]),
                    "desist_base": int(bb["desist"]),
                    "dif_foco_menos_base_pp": dpp,
                    "dif_ic_lo": dlo,
                    "dif_ic_hi": dhi,
                    "dif_fmt": fmt_pct(dpp, dlo, dhi) if not pd.isna(dpp) else "NA",
                }
            )
    adi_df = pd.DataFrame(adi_rows)
    adi_df.to_csv(SAI / "adiamento_coortes_2019_2020.csv", index=False)
    print("Wrote saidas/adiamento_coortes_2019_2020.csv")
    # Sensibilidade 2020-2022
    def periodo_ref_sens(y):
        if 2016 <= y <= 2019:
            return "sens_pre_2016_2019"
        if 2020 <= y <= 2022:
            return "sens_pand_2020_2022"
        if 2023 <= y <= 2024:
            return "sens_pos_2023_2024"
        return None

    risco_df2 = risco_df.copy()
    risco_df2["periodo_ref_sens"] = risco_df2["NU_ANO_REFERENCIA"].map(periodo_ref_sens)
    risco_faixa_sens = risco_df2[risco_df2["periodo_ref_sens"].notna()].copy()
    agg_sens = (
        risco_faixa_sens.groupby(["periodo_ref_sens", "campus", "curso", "faixa_idade"], as_index=False)
        .agg(
            at_risk_soma=("at_risk_start", "sum"),
            desist_soma=("desistencias_ano", "sum"),
            concl_soma=("conclusoes_ano", "sum"),
        )
        .sort_values(["periodo_ref_sens", "campus", "curso", "faixa_idade"])
    )
    p_des_s, lo_des_s, hi_des_s = wilson(agg_sens["desist_soma"].values, agg_sens["at_risk_soma"].values)
    agg_sens["risco_desistencia_pct"] = p_des_s
    agg_sens["risco_desistencia_ic_lo"] = lo_des_s
    agg_sens["risco_desistencia_ic_hi"] = hi_des_s
    agg_sens["risco_desistencia_fmt"] = [fmt_pct(a, b, c) for a, b, c in zip(p_des_s, lo_des_s, hi_des_s)]
    agg_sens["aviso_baixa_precisao_at_risk_menor_30"] = agg_sens["at_risk_soma"] < 30
    agg_sens.to_csv(SAI / "risco_sensibilidade_2020_2022_por_curso.csv", index=False)
    print("Wrote saidas/risco_sensibilidade_2020_2022_por_curso.csv")

    # Tabelas LaTeX a partir dos CSVs (geração automática)
    ctex = pd.read_csv(SAI / "censo_periodos_curso.csv")
    ordem_periodo = ["pre_2016_2019", "pandemia_2020_2021", "transicao_2022", "pos_2023_2024"]
    ctex["ord"] = ctex["periodo"].map({p: i for i, p in enumerate(ordem_periodo)})
    ctex = ctex.sort_values(["ord", "curso"]).drop(columns=["ord"])
    linhas = []
    linhas.append(r"\begin{table}[ht]")
    linhas.append(r"  \centering")
    linhas.append(r"  \caption{Censo da Educa\c{c}\~ao Superior (UnB), m\'edias anuais por curso e per\'iodo de anos de refer\^encia (dados tratados do projeto). Ingressantes de Engenharia de Software no Censo n\~ao s\~ao diretamente compar\'aveis entre per\'iodos em raz\~ao do ingresso por \'Area B\'asica de Ingresso em parte do recorte; o aumento de concluintes em 2022--2024 pode refletir a matura\c{c}\~ao do curso, n\~ao exclusivamente o contexto pand\^emico.}")
    linhas.append(r"  \label{tab:censo_pandemia}")
    linhas.append(r"  \small")
    linhas.append(r"  \begin{tabular}{@{}llrrrr@{}}")
    linhas.append(r"    \toprule")
    linhas.append(r"    \textbf{Per\'iodo} & \textbf{Curso} & \textbf{Anos} & \textbf{M\'edia ing.} & \textbf{M\'edia conc.} & \textbf{Soma ing./conc.} \\")
    linhas.append(r"    \midrule")
    periodo_label = {
        "pre_2016_2019": "2016--2019",
        "pandemia_2020_2021": "2020--2021",
        "transicao_2022": "2022",
        "pos_2023_2024": "2023--2024",
    }
    for _, r in ctex.iterrows():
        pl = periodo_label.get(r["periodo"], str(r["periodo"]))
        linhas.append(
            f"    {pl} & {r['curso']} & {int(r['anos'])} & "
            f"{r['media_ingressantes']:.1f}".replace(".", "{,}") + " & "
            f"{r['media_concluintes']:.1f}".replace(".", "{,}") + " & "
            f"{int(r['soma_ingressantes'])}/{int(r['soma_concluintes'])} \\\\"
        )
    linhas.append(r"    \bottomrule")
    linhas.append(r"  \end{tabular}")
    linhas.append(r"\end{table}")
    (SAI / "tabela_censo_pandemia.tex").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("Wrote saidas/tabela_censo_pandemia.tex")

    rtab = pd.read_csv(SAI / "risco_faixa_campus_periodo.csv")
    ordem_p = ["pre_2016_2019", "pandemia_2020_2021", "transicao_2022", "pos_2023_2024"]
    ordem_f = ["1_2", "3_4", "5_plus"]
    rtab["ordp"] = rtab["periodo_ref"].map({p: i for i, p in enumerate(ordem_p)})
    rtab["ordf"] = rtab["faixa_idade"].map({f: i for i, f in enumerate(ordem_f)})
    rtab = rtab.sort_values(["ordp", "ordf", "campus"]).drop(columns=["ordp", "ordf"])
    # pivot: for each periodo,faixa get Darcy and FCTE
    linhas2 = []
    linhas2.append(r"\begin{table}[ht]")
    linhas2.append(r"  \centering")
    linhas2.append(r"  \caption{Risco anual de desist\^encia por faixa et\'aria da coorte ($t-T$), campus e per\'iodo (anos de refer\^encia), com IC 95\% de Wilson; diferen\c{c}a FCTE menos Darcy Ribeiro em p.p. com IC 95\% de Newcombe. Fonte: agrega\c{c}\~oes a partir da base de trajet\'oria do projeto. An\'alise descritiva. C\'elulas ``---'' indicam aus\^encia de observa\c{c}\~oes no recorte (por exemplo, faixa 1--2 ap\'os 2022 e faixa 5+ antes de 2020, conforme estrutura da base).}")
    linhas2.append(r"  \label{tab:risco_pandemia_faixas}")
    linhas2.append(r"  \small")
    linhas2.append(r"  \begin{tabular}{@{}llccc@{}}")
    linhas2.append(r"    \toprule")
    linhas2.append(r"    \textbf{Per\'iodo} & \textbf{Faixa} & \textbf{Darcy (risco \% [IC])} & \textbf{FCTE (risco \% [IC])} & \textbf{$\Delta$ FCTE$-$Darcy (p.p. [IC])} \\")
    linhas2.append(r"    \midrule")
    plabel = periodo_label
    flabel = {"1_2": "1--2", "3_4": "3--4", "5_plus": "5+"}
    for periodo in ordem_p:
        for faixa in ordem_f:
            sub = rtab[(rtab["periodo_ref"] == periodo) & (rtab["faixa_idade"] == faixa)]
            dr = sub[sub["campus"] == "Darcy Ribeiro"]
            ft = sub[sub["campus"] == "FCTE"]
            if len(dr) == 0 or len(ft) == 0:
                linhas2.append(f"    {plabel[periodo]} & {flabel[faixa]} & --- & --- & --- \\\\")
                continue
            dr = dr.iloc[0]
            ft = ft.iloc[0]
            # find diff row
            drow = dif_df[(dif_df["periodo_ref"] == periodo) & (dif_df["faixa_idade"] == faixa)]
            if len(drow) == 0:
                difs = "---"
            else:
                drow = drow.iloc[0]
                difs = drow["dif_risco_desistencia_fmt"].replace("[", "[").replace("]", "]")
                # format p.p. with {,}
                difs = difs.replace(".", "{,}")
            drs = dr["risco_desistencia_fmt"].replace(".", "{,}")
            fts = ft["risco_desistencia_fmt"].replace(".", "{,}")
            linhas2.append(f"    {plabel[periodo]} & {flabel[faixa]} & {drs} & {fts} & {difs} \\\\")
    linhas2.append(r"    \bottomrule")
    linhas2.append(r"  \end{tabular}")
    linhas2.append(r"\end{table}")
    (SAI / "tabela_risco_pandemia_faixas.tex").write_text("\n".join(linhas2) + "\n", encoding="utf-8")
    print("Wrote saidas/tabela_risco_pandemia_faixas.tex")
    # Validation and report
    t3 = pd.read_csv(TRAT / "base_trajetoria.csv")
    soma = t3["TAP"].fillna(0) + t3["TCA"].fillna(0) + t3["TDA"].fillna(0)
    soma_diff_max = float((soma - 100.0).abs().max()) if len(soma) else float("nan")
    if "TADA" in t3.columns and "TDA" in t3.columns:
        tada_diff_max = float((t3["TADA"].fillna(0) - t3["TDA"].fillna(0)).abs().max())
    else:
        tada_diff_max = float("nan")
    tcan_diff_max = float("nan")
    if "TCAN" in t3.columns and "TCA" in t3.columns:
        tcan_diff_max = float((t3["TCAN"].fillna(0) - t3["TCA"].fillna(0)).abs().max())

    anos_ref = sorted(risco_df["NU_ANO_REFERENCIA"].unique().tolist())
    coortes = sorted(risco_df["NU_ANO_INGRESSO"].unique().tolist())
    coortes_2021_plus = [c for c in coortes if c >= 2021]
    has_2021_plus = len(coortes_2021_plus) > 0

    lines = []
    lines.append("# Relatório — Análise do período pandêmico (regenerado)\n")
    lines.append("Gerado automaticamente a partir de `dados_tratados/` via `scripts/analise_pandemia.py`. Nenhum número digitado manualmente.\n")
    lines.append("## Períodos (anos de referência)\n")
    lines.append("- Pré: **2016–2019** (`pre_2016_2019`).")
    lines.append("- Pandemia: **2020–2021** (`pandemia_2020_2021`).")
    lines.append("- Transição: **2022** (`transicao_2022`).")
    lines.append("- Pós: **2023–2024** (`pos_2023_2024`).")
    lines.append("\nSemestres letivos não coincidem com anos de referência; periodização é descritiva.\n")
    lines.append("## Arquivos gerados\n")
    lines.append("- `saidas/censo_periodos_curso.csv`, `saidas/censo_periodos_campus.csv`")
    lines.append("- `saidas/risco_anual_coorte.csv`")
    lines.append("- `saidas/risco_faixa_campus_periodo.csv`, `saidas/risco_diferenca_campi_faixa_periodo.csv`")
    lines.append("- `saidas/fig_risco_desistencia_anual.png` (tons de cinza, marcadores/linhas distintas por coorte)")
    lines.append("- `saidas/adiamento_coortes_2019_2020.csv` (foco 2019/2020 em `pos_2023_2024`; base exclui `pandemia_2020_2021`)")
    lines.append("- `saidas/risco_sensibilidade_2020_2022_por_curso.csv`")
    lines.append("- `saidas/tabela_censo_pandemia.tex`, `saidas/tabela_risco_pandemia_faixas.tex`\n")
    lines.append("## Validação\n")
    lines.append(f"- Soma TAP+TCA+TDA máx |dif−100| (p.p.): **{soma_diff_max:.6f}**.")
    lines.append(f"- máx |TADA−TDA| na base: **{tada_diff_max:.6f}** (colunas presentes; interpretação depende do dicionário Inep).")
    if not np.isnan(tcan_diff_max):
        lines.append(f"- máx |TCAN−TCA|: **{tcan_diff_max:.6f}**.")
    lines.append(f"\nCoortes na trajetória: {coortes}. Coortes >=2021: {coortes_2021_plus if has_2021_plus else 'nenhuma (limitação)'}.\n")
    lines.append("## Nota Censo (Eng. Software)\n")
    lines.append("Ingressantes de Engenharia de Software no Censo refletem em parte o ingresso via Área Básica de Ingresso; contagens por código de curso não são comparáveis diretamente como ingressantes diretos em todos os anos. A elevação de concluintes em 2022–2024 pode refletir maturação do curso.")
    (SAI / "relatorio_pandemia.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Wrote saidas/relatorio_pandemia.md")

    print("done")


if __name__ == "__main__":
    main()
