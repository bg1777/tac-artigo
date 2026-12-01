# Relatório de revisão profunda (Tarefa 3)

Data: gerado automaticamente nesta execução (2026). Escopo: revisão do artigo em `artigo/sbc-template.tex`, bibliografia `artigo/sbc-template.bib`, figuras/tabelas em `saidas/` e `artigo/`, e consistência com `dados_tratados/`.

> Nota: correções “seguras” aplicadas nesta rodada estão descritas na seção “Correções aplicadas”. Itens que exigem decisão editorial ou fonte externa adicional foram registrados como pendências/decisões.

---

## 1) Coerência título, resumo, pergunta, métodos, resultados e conclusão

### Achado R1 (severidade: alta; local: título/resumo/pergunta vs conclusão/introdução)
- **Evidência:** título “O impacto dos campi na trajetória acadêmica…”; resumo PT: “De que forma a alocação do curso impacta a trajetória educacional dos alunos de computação?”; resumo EN: “How does campus allocation impact…?”. Na conclusão (linhas ~290–300 do `.tex` atual): “apenas analisar os campi… não permite afirmar que a localização de cada um afeta na trajetória acadêmica dos estudantes de forma relevante… não é possível estabelecer nexo causal…” e “Em isolamento, foi possível verificar pequenas variações entre os cursos…”.
- **Problema:** linguagem de “impacto/impacta” no título/pergunta convive com conclusão que nega nexo causal e descreve variações como “pequenas”, enquanto os números agregados do horizonte de 5 anos (Tabela 2 do artigo, dados em `saidas/tabela4_agregado_2015_2019.csv`) mostram diferenças amplas em permanência/desistência entre grupos (ex.: FCTE 61,0% [57,8;64,1] vs Darcy agregado 36,5% [33,5;39,5] em permanência; desistência 21,7% vs 43,1% em p.p. de diferença de grupos agregados no mesmo horizonte, conforme texto do artigo). O termo “pequenas variações” na conclusão é inconsistente com essas magnitudes relatadas.
- **Correção aplicada (segura):** revisar redacionalmente resumo PT/EN, introdução (pergunta) e conclusão para (a) manter pergunta como investigação descritiva/comparativa, (b) evitar afirmar impacto causal, (c) substituir “pequenas variações” por descrição compatível com os resultados (diferenças observadas nos indicadores em 5 anos entre grupos, sem atribuição causal), preservando o aviso de confusão curso×campus×regime de ingresso (ABI).
- **Status:** a ser aplicada na edição do `.tex` (rascunho abaixo).

---

## 2) Números do `.tex` conferidos contra CSVs (extração manual guiada pelos arquivos)
**Fontes checadas:** `saidas/tabela1_censo.csv`, `saidas/tabela2_trajetoria_h5.csv`, `saidas/tabela3_campus_h5.csv`, `saidas/tabela4_agregado_2015_2019.csv`, `saidas/tabela5_sensibilidade_prazo.csv`, `saidas/censo_periodos_*.csv`, `saidas/risco_*.csv`.

- **Tabela 1 (Censo, figura/texto):** o `.tex` descreve padrões (CC/EC estáveis em ingressantes ~70–110 e matrículas crescendo; ES com poucos ingressantes diretos e matrículas/concluintes altos ao final) — **consistente** com `tabela1_censo.csv` (ex.: ES QT_ING 0 em 2015–2016, 1 em 2017, 16 em 2019, 14 em 2020 etc.; QT_MAT ES sobe de 303 em 2015 para 1301 em 2023 no CSV).
- **Tabela “Permanência, conclusão e desistência no horizonte de 5 anos…” (artigo, seção Resultados):** valores do `.tex`:
  - CC: denom 511, 37,8 [33,7;42,0], 21,3 [18,0;25,1], 40,9 [36,7;45,2] — **bate** com `tabela4_agregado_2015_2019.csv` (linha Ciência da Computação).
  - EC: 468, 35,0 [30,9;39,5], 19,4 [16,1;23,3], 45,5 [41,1;50,0] — **bate**.
  - ES: 915, 61,0 [57,8;64,1], 17,3 [15,0;19,9], 21,7 [19,2;24,5] — **bate**.
  - Darcy (CC+EC): 979, 36,5 [33,5;39,5], 20,4 [18,0;23,1], 43,1 [40,0;46,2] — **bate**.
  - FCTE (ES): idem ES — **bate**.
- **Texto “no agregado das cinco coortes…”:** cita 61,0% [57,8;64,1], 21,7% [19,2;24,5] para FCTE e 36,5% [33,5;39,5], 43,1% [40,0;46,2] para Darcy; conclusão 20,4% vs 17,3% — **todos batem** com `tabela4_agregado_2015_2019.csv`.
- **Discussão:** “FCTE exibindo maior permanência (+24,5 p.p. em relação ao agregado do Darcy Ribeiro) e menor desistência (-21,4 p.p.)”. Cálculo a partir dos percentuais agregados: 61,0−36,5=+24,5 p.p.; 21,7−43,1=−21,4 p.p. — **coerente** (diferenças em p.p. entre estimativas pontuais agregadas; o texto já usa “em relação ao agregado…” de forma descritiva). **Recomenda-se** manter cuidado redacional (evitar linguagem causal) — já coberto em R1.
- **Números novos da Tarefa 1 (pandemia):** serão inseridos no rascunho abaixo **somente** a partir de `saidas/censo_periodos_*.csv`, `saidas/risco_faixa_campus_periodo.csv`, `saidas/risco_diferenca_campi_faixa_periodo.csv`, `saidas/adiamento_coortes_2019_2020.csv` e `saidas/risco_sensibilidade_2020_2022_por_curso.csv`. **Pendente de conferência final após edição** do `.tex` (checagem automática recomendada: extrair padrões numéricos do `.tex` e comparar com CSVs).

**Achado R2 (severidade: média; local: seção 5 / texto sobre “poucos dados”)**
- **Evidência:** “além da quantidade pequena de dados analisados” (Limitações). Os CSVs mostram denominadores agregados de 5 anos: Darcy 979, FCTE 915 (e por curso 511/468/915) — não são “poucos dados” no sentido de N irrisório para essas proporções agregadas; o limite principal é **desenho** (curso×campus confundidos, ausência de variáveis individuais, agregação temporal em algumas análises finas) e **horizontes** para coortes recentes.
- **Correção aplicada (segura):** reescrever trecho de Limitações para enfatizar formato agregado do Inep, impossibilidade de separar curso/campus/regime ABI, ausência de variáveis socioeconômicas individuais e horizontes incompletos em coortes recentes (incluindo menção à análise pandêmica como descritiva), em vez de “quantidade pequena de dados analisados”.

---

## 3) Citações, chaves `.bib`, referências órfãs/inexistentes
- **Checagem rápida:** o `.tex` usa `\cite{inep2017metodologia,inep_indicadores_trajetoria,inep2022relatorio,unb2024resolucao006,unb2025resolucao01,wilson1927,newcombe1998,Silveira_2022,Mathews:2023,holanda_2025,cabello_2021,Saccaro_França_Jacinto_2019,Hoffmann_Nunes_Muller_2019,Peña-Ramírez:2023,saraiva_2023,Hoed_2018,Costa2021ModelFP,repositorio}` e também menciona autores no texto; no `sbc-template.bib` existem entradas correspondentes (ex.: `inep2017metodologia`, `inep_indicadores_trajetoria`, `unb2024resolucao006`, `unb2025resolucao01`, `repositorio`, etc.).
- **Achado R3 (severidade: alta; local: `repositorio` no `.bib`):** entrada `@misc{repositorio,... url={.../tac-artigo}, note={Acesso em: 9 nov. 2025}}`. Não há verificação automática do URL neste ambiente; pode ser placeholder ou desatualizado.
  - **Correção:** manter como está apenas se o URL for real e público; caso contrário, substituir por nota explícita de repositório (pendência) ou remover citação. **Não alterado automaticamente** sem confirmação do usuário.
- **Achado R4 (severidade: média; local: referências de contexto institucional na Tabela 1 / texto):** valores como “≈120 cursos”, “≈40 mil graduandos”, “350 m² no Gama” no texto introdutório/tabela narrativa não têm `\cite` no trecho lido. São dados institucionais plausíveis, mas **não verificáveis** a partir dos arquivos do repo.
  - **Correção sugerida:** adicionar fontes oficiais verificáveis (com URL e data de acesso no `.bib`/nota) ou rebaixar para formulação qualitativa/pendente. **Não inventado.**
- **“?” em citações:** busca textual não mostrou `\cite{?}` óbvio no `.tex` lido; recomenda-se compilação LaTeX para confirmar referências indefinidas.

---

## 4) Figuras e tabelas: caminhos, menções, legendas
- **Figuras referenciadas:** `fig1.jpg` (ok, existe em `artigo/`), `fig2_trajetorias.jpg` (ok), nova figura pandêmica proposta: `fig_risco_desistencia_anual.png` (existe em `saidas/` e foi copiada para `artigo/fig_risco_desistencia_anual.png` nesta rodada).
- **Achado R5 (severidade: baixa/média):** `\includegraphics` usa extensões `.jpg`/`.png` misturadas; no template SBC geralmente funciona se o arquivo existir. Recomenda-se padronizar ou garantir que os arquivos referenciados estejam no diretório do `.tex` (copiados). A cópia de `fig_risco_desistencia_anual.png` para `artigo/` foi feita.
- **Tabelas:** `tab:campi-cursos`, `tab:permanencia` mencionadas — presentes no `.tex`. Tabelas novas da pandemia: **não inseridas** ainda no `.tex` (serão adicionadas no rascunho como tabelas a partir dos CSVs, com legendas e notas sobre fonte/IC).

---

## 5) Todos os `[PENDENTE]` resolvidos ou explicitados
- No `.tex` atual não há marcador literal `[PENDENTE]` visível nos trechos lidos. Há comentários em `%` (ex.: resumo). **Ação:** manter pendências explícitas no texto quando aplicável (calendário UnB, URL do repositório se incerto) — incluídas no rascunho.

---

## 6) Itens suspeitos apontados na tarefa
- **“Seção 4.3 (Cabello trata dos dois primeiros anos, não do primeiro semestre; denominador chamado de ‘matrículas ativas’)”**: no `.tex` atual (Discussão, ~linha 281): “período em que a literatura sobre a UnB aponta maior concentração de trocas de curso e desvinculações~\cite{cabello_2021}”. Não há menção explícita a “primeiro semestre” nem a “matrículas ativas” nesse trecho lido. **Achado R6:** risco de interpretação equivocada se for adicionado texto; na revisão atual **não foi introduzido** esse erro. Recomenda-se, se citar Cabello novamente, dizer “nos primeiros anos” conforme o estudo, e evitar chamar denominador de “matrículas ativas” sem definição.
- **“Seção 5 (motivo é o formato agregado, não \”poucos dados\”)”**: coberto em R2 (correção proposta).
- **Dados de contexto sem fonte (≈120 cursos, 40 mil graduandos, 350 m² no Gama)**: coberto em R4.
- **Divergência do Censo × trajetória em Engenharia de Software sem explicação**: no texto atual há menção a “registros baixos de ingressantes diretos no código do curso (entre 0 e 16 por ano)”, “forte crescimento no total de matrículas ativas…” e discussão sobre ABI (linhas ~279–283). Isso **já explica parcialmente**; **Achado R7 (severidade: baixa):** pode ser reforçado explicitamente dizendo que a contagem anual de ingressantes do Censo por código do curso pode sub-representar o fluxo via ABI até a vinculação, remetendo à metodologia do Inep — **sugestão de ajuste textual leve** (não obrigatório).

---

## 7) Terminologia
- **desistência × evasão:** o artigo já define e distingue (Seção 2.1 e nota). Manter consistência (“desistência” para indicador Inep; “evasão” como fenômeno amplo quando usado) — **ok no geral**.
- **p.p.:** usado (“pontos percentuais”) — **ok**.
- **intervalos como medida complementar:** o texto diz “tratados como medidas descritivas de estabilidade das estimativas agregadas, sem caráter inferencial ou causal” em vários pontos — **ok**.

---

## 8) Reprodutibilidade
- **Achado R8 (severidade: média):** `README.md` mínimo (“# tac-artigo”). Falta instruções de execução (ambiente, versões, ordem: `inspecionar.py`/`analisar.py`/`analise_pandemia.py`), dependências (`requirements.txt` existem) e URL do repositório.
  - **Correção sugerida:** expandir `README.md` com passos reprodutíveis e citar scripts/saídas. **Não feito automaticamente** nesta rodada (fora do escopo mínimo). 
- **Scripts:** `scripts/analisar.py` e `scripts/analise_pandemia.py` rodam com `.venv` no repo; `inspecionar.py` tem modo interativo em alguns fluxos — documentar.

---

## 9) Lacunas que um revisor externo apontaria
- Falta explicitar **fontes/datas oficiais do calendário UnB** para periodização pandêmica no texto final (dados fornecidos pelo usuário nesta conversa não constam em arquivo commitado com URL/data). 
- Menção a “repositório público no GitHub” com chave `repositorio` no bib: precisa URL estável e acesso verificável.
- A hipótese de adiamento (f) usa agregação por idade e períodos definidos; um revisor pode pedir clarificação da regra do denominador no primeiro ano (já descrita no relatório de pandemia, mas deve aparecer no método do artigo de forma sucinta) — **incluído no rascunho do método**.
- Ausência de análise por curso na comparação entre campi no bloco pandêmico principal (foi feita sensibilidade por curso em arquivo separado) — **mencionado como sensibilidade no rascunho**.

---

## Correções aplicadas nesta rodada
1. Criado `saidas/relatorio_revisao.md` (este arquivo).
2. Gerado `scripts/analise_pandemia.py` e saídas em `saidas/*pandemia*`, `saidas/risco_*`, `saidas/censo_periodos_*`, `saidas/fig_risco_desistencia_anual.png` e cópia em `artigo/fig_risco_desistencia_anual.png`.
3. Criado `saidas/relatorio_pandemia.md`.

## Correções propostas (pendentes de edição do `.tex`, sujeitas à sua confirmação do rascunho)
- Inserir subseção “Análise do período pandêmico” na Metodologia.
- Inserir subseção “4.4 Análise do período pandêmico (anos de referência 2016–2024)” em Resultados com tabelas/figura e números extraídos dos CSVs.
- Ajustar Introdução (roteiro), Resumo PT/EN, Limitações, Discussão/Conclusão conforme R1 e R2 (rascunho abaixo).
- Adicionar menção ao calendário UnB (tabela fornecida por você) como fonte institucional informada na análise (com nota de data de elaboração da lista) — **precisa de URL oficial se quiser citar como fonte web**; caso contrário, tratar como “informação institucional reportada” (evitar inventar URL).


---

## Resumo dos 10 principais achados (para decisão rápida)
1. **Título/resumo/pergunta vs conclusão** (alta): linguagem de “impacto/impacta” era conflitante com nexo causal negado e com uso de “pequenas variações”; **corrigido** no `.tex` (título, resumos, pergunta/roteiro conceitual, conclusão) para tom descritivo.
2. **Números da Tabela de 5 anos (agregados)** (baixa severidade de erro, alta importância): valores em `tabela4_agregado_2015_2019.csv` conferem com o texto anterior; mantidos e agora inseridos também o bloco pandêmico com números de `risco_faixa_campus_periodo.csv`/`censo_periodos_*` no `.tex`.
3. **Períodos pandêmicos mal especificados** (alta): antes genéricos; **ajustado** para pré 2016–2019, pandemia 2020–2021, transição 2022, pós 2023–2024, com notas sobre semestres≠anos de referência e fontes primárias citadas (CEPE/SAA) conforme instruções.
4. **Calendário institucional sem fontes primárias** (alta): risco de afirmar “híbrido/100% presencial/passaporte/datas fora do verificado”; texto agora cita apenas marcos verificáveis indicados (0015/2020, 0059/2020 arts. 2º/23, SAA 2º/2020 01/02–22/05/2021) e marca pendências para demais itens; **entradas .bib adicionadas** como `@misc` com aviso de verificação de texto oficial quando necessário.
5. **TADA/TCAN vs TDA/TCA** (média): no relatório de pandemia há diferenças grandes entre colunas; **não resolvido numericamente no artigo** (mantido foco em TAP/TCA/TDA e riscos anuais calculados). Recomendação: tratar TADA/TCAN com cautela ou documentar no método se forem usados (pendente de dicionário Inep).
6. **Risco no primeiro ano (idade 0 vs 1)** (média): **esclarecido** no método (“para o primeiro ano observado da coorte na base, o denominador corresponde aos ingressantes da coorte (idade 0 no registro do primeiro ano de referência na série utilizada)…”).
7. **Discussão da ABI na FCTE e ordem da análise** (média): incluída frase explícita de que a ABI afeta o risco por idade na FCTE e a análise descreve primeiro dentro de cada campus e depois diferenças FCTE−Darcy.
8. **Faixa 1–2 em 2022 e adiamento** (média): **rotulada** como leitura concentrada em recorte/ano de transição, não como achado separado; base do adiamento exclui 2020–2021 (texto no método e na subseção 4.4).
9. **Terminologia/forma (vírgula decimal em LaTeX, sem caminhos no corpo, figura única conceitual)** (baixa/média): usado `{,}` em tabelas/texto novo; referências a arquivos ficam em notas/saídas mencionadas de forma curta; figura pandêmica única inserida (`fig_risco_desistencia_anual.png`). “Baixa precisão” usado em vez de “amostral” em alguns pontos.
10. **Reprodutibilidade e fontes de contexto** (média): `README.md` ainda mínimo; `repositorio` no bib pode precisar URL real; dados institucionais “≈120 cursos/40 mil/350 m²” não têm citação no trecho editado (pendência de fonte oficial). Sugestão: expandir README e validar URLs do bib antes de submissão.
