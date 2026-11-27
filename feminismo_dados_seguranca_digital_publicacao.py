import marimo

__generated_with = "0.10.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import re
    import hashlib
    from pathlib import Path
    from datetime import datetime, timezone

    mo.md(
        """
        # Feminismo de Dados, Justiça Algorítmica e Defesa Digital
        **Notebook interativo em Marimo** que aplica os **7 princípios do Data Feminism**
        (Catherine D'Ignazio & Lauren F. Klein) e a **justiça algorítmica** (Joy Buolamwini)
        ao enfrentamento da violência digital contra as mulheres:

        1. **Examine Power** (*Examinar o poder*) — *Abuse-Case Modeling* antes do *deploy* e assimetrias de poder na arquitetura;
        2. **Challenge Power** (*Desafiar o poder*) — auditoria desagregada de modelos de moderação (falsos negativos por subgrupo);
        3. **Elevate Emotion and Embodiment** (*Elevar a emoção e a corporificação*) — segurança situada, higiene OSINT e escuta atenta;
        4. **Rethink Binaries and Hierarchies** (*Repensar binarismos e hierarquias*) — categorias interseccionais e tratamento explícito de valores ausentes (*missingness*);
        5. **Embrace Pluralism** (*Abraçar o pluralismo*) — múltiplas frentes de resposta, apoio e canais institucionais;
        6. **Consider Context** (*Considerar o contexto*) — leitura crítica do Ligue 180, Decreto nº 12.976 (prazo de até 2h) e *tail risk* (P90);
        7. **Make Labor Visible** (*Tornar o trabalho visível*) — trilha auditável de evidências com SHA-256 e reconhecimento do trabalho de documentação e acolhimento.
        """
    )
    return Path, datetime, hashlib, mo, np, pd, plt, re, timezone


@app.cell
def _(mo, pd):
    # Princípio 1 & 6: Examine Power + Consider Context (Abuse-Case Modeling antes do Deploy)
    matriz_risco_abuso = pd.DataFrame([
        {
            "principio_data_feminism": "1. Examine Power & 6. Consider Context",
            "funcionalidade": "Geração/edição de imagens com IA",
            "vetor_abuso": "Criação de imagens íntimas falsas sem consentimento",
            "severidade": 5,
            "probabilidade": 5,
            "salvaguarda_tecnica": "Bloqueio de prompts sensíveis, procedência C2PA e remoção ágil (< 2h, Decreto nº 12.976)",
        },
        {
            "principio_data_feminism": "1. Examine Power & 3. Elevate Emotion/Embodiment",
            "funcionalidade": "Compartilhamento de localização em tempo real",
            "vetor_abuso": "Monitoramento e controle em relação abusiva",
            "severidade": 5,
            "probabilidade": 4,
            "salvaguarda_tecnica": "Expiração automática curta, alerta visual persistente e revogação sem notificar o agressor",
        },
        {
            "principio_data_feminism": "1. Examine Power & 4. Rethink Binaries",
            "funcionalidade": "Busca por telefone/e-mail e metadados EXIF",
            "vetor_abuso": "Doxing, perseguição e engenharia social",
            "severidade": 4,
            "probabilidade": 5,
            "salvaguarda_tecnica": "Minimização de dados, remoção automática de EXIF no upload e descoberta opt-in",
        },
        {
            "principio_data_feminism": "1. Examine Power & 7. Make Labor Visible",
            "funcionalidade": "Recuperação de conta e sessões ativas",
            "vetor_abuso": "Invasão de conta e vigilância contínua",
            "severidade": 5,
            "probabilidade": 3,
            "salvaguarda_tecnica": "2FA por aplicativo autenticador, alertas de sessão e auditoria de dispositivos conectados",
        },
    ])
    matriz_risco_abuso["score_risco"] = (
        matriz_risco_abuso["severidade"] * matriz_risco_abuso["probabilidade"]
    )
    matriz_risco_abuso = matriz_risco_abuso.sort_values("score_risco", ascending=False)

    mo.vstack([
        mo.md("## 1. Examine Power: Abuse-Case Modeling antes do Deploy"),
        mo.md("Questiona quem detém poder de vigilância ou exposição e antecipa falhas antes que o produto chegue ao público."),
        mo.ui.table(matriz_risco_abuso),
    ])
    return (matriz_risco_abuso,)


@app.cell
def _(mo, np, pd, plt):
    # Princípio 2: Challenge Power (Auditoria Desagregada de Modelos de Moderação / Justiça Algorítmica)
    rng_audit = np.random.default_rng(7)
    n_posts = 2000

    grupos = rng_audit.choice(
        ["Mulheres Negras", "Mulheres Brancas", "Mulheres Trans", "Mulheres Indígenas"],
        size=n_posts,
        p=[0.42, 0.38, 0.12, 0.08],
    )
    prob_deteccao = np.select(
        [
            grupos == "Mulheres Brancas",
            grupos == "Mulheres Negras",
            grupos == "Mulheres Trans",
            grupos == "Mulheres Indígenas",
        ],
        [0.88, 0.67, 0.59, 0.54],
        default=0.75,
    )

    y_true = np.ones(n_posts, dtype=int)
    y_pred = (rng_audit.random(n_posts) < prob_deteccao).astype(int)

    df_audit = pd.DataFrame({"subgrupo": grupos, "y_true": y_true, "y_pred": y_pred})

    recall_global = round(float(df_audit["y_pred"].mean() * 100), 1)
    fnr_global = round(float((1 - df_audit["y_pred"].mean()) * 100), 1)

    auditoria_subgrupos = (
        df_audit.groupby("subgrupo", as_index=False)
        .agg(
            amostras=("y_true", "count"),
            taxa_deteccao_recall_pct=("y_pred", lambda s: round(float(s.mean() * 100), 1)),
            falsos_negativos_pct=("y_pred", lambda s: round(float((1 - s.mean()) * 100), 1)),
        )
        .sort_values("falsos_negativos_pct", ascending=False)
    )
    auditoria_subgrupos["gap_vs_global_pp"] = (
        auditoria_subgrupos["taxa_deteccao_recall_pct"] - recall_global
    ).round(1)

    fig_audit, ax_audit = plt.subplots(figsize=(7.5, 3.6))
    ax_audit.barh(
        auditoria_subgrupos["subgrupo"],
        auditoria_subgrupos["falsos_negativos_pct"],
        color="#3B6E8C",
    )
    ax_audit.axvline(fnr_global, color="#B24C3D", linestyle="--", linewidth=1.5, label=f"FNR Global ({fnr_global}%)")
    ax_audit.set_xlabel("Taxa de Falsos Negativos (%)")
    ax_audit.set_title("Auditoria Desagregada: Falhas de Detecção por Subgrupo")
    ax_audit.legend()
    plt.tight_layout()

    mo.vstack([
        mo.md("## 2. Challenge Power: Auditoria Desagregada de Justiça Algorítmica"),
        mo.md(
            f"- **Média global:** Recall = **{recall_global}%** | Falsos Negativos = **{fnr_global}%**\n"
            "- **Auditoria por subgrupo:** expõe assimetrias que médias gerais escondem."
        ),
        mo.ui.table(auditoria_subgrupos),
        fig_audit,
    ])
    return auditoria_subgrupos, ax_audit, df_audit, fig_audit, fnr_global, recall_global


@app.cell
def _(mo, pd, re):
    # Princípio 3: Elevate Emotion and Embodiment (Segurança Situada, Escuta e Higiene OSINT)
    amostra_bio_ou_post = (
        "Oi! Sou a Ana, moro na Rua das Flores 420, Manaus-AM. "
        "Meu contato direto é ana.silva92@email.com ou (92) 99123-4567. "
        "CPF: 123.456.789-00."
    )

    padroes_pii = {
        "E-mail exposto": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        "Telefone brasileiro": r"\(?\d{2}\)?\s?9?\d{4}-\d{4}",
        "CPF": r"\d{3}\.\d{3}\.\d{3}-\d{2}",
        "Endereço / Logradouro": r"(Rua|Av\.|Avenida|Travessa)\s+[A-Za-zÀ-ÿ\s]+\d+",
    }

    achados_osint = []
    for tipo, regex in padroes_pii.items():
        matches = re.findall(regex, amostra_bio_ou_post)
        achados_osint.append({
            "categoria_dado": tipo,
            "ocorrencias_encontradas": len(matches),
            "risco_situado": "Risco elevado de doxing, perseguição ou engenharia social" if matches else "Risco baixo",
            "cuidado_pratico": "Evitar exposição pública e buscar orientação segura antes de alterar ajustes sob monitoramento",
        })

    df_osint = pd.DataFrame(achados_osint)

    mo.vstack([
        mo.md("## 3. Elevate Emotion and Embodiment: Segurança Situada e Higiene OSINT"),
        mo.md(f"**Texto avaliado:** `{amostra_bio_ou_post}`"),
        mo.ui.table(df_osint),
    ])
    return achados_osint, amostra_bio_ou_post, df_osint, padroes_pii


@app.cell
def _(Path, mo, np, pd, plt):
    # Princípio 4 & 6: Rethink Binaries and Hierarchies + Consider Context (CSV, Missingness & P90)
    resumo_ligue_180 = pd.DataFrame({
        "periodo": ["Jan–Mai 2025", "Jan–Mai 2026"],
        "ocorrencias_digitais": [5795, 16725],  # +188,6%
    })
    resumo_ligue_180["variacao_pct"] = resumo_ligue_180["ocorrencias_digitais"].pct_change() * 100

    caminho_csv = Path("dados_violencia_digital.csv")
    if caminho_csv.exists():
        df_base = pd.read_csv(caminho_csv)
        fonte_dados = f"CSV carregado: `{caminho_csv}` ({len(df_base)} linhas)"
    else:
        rng_csv = np.random.default_rng(2026)
        n_rows = 300
        df_base = pd.DataFrame({
            "id_registro": range(1, n_rows + 1),
            "grupo_racial": rng_csv.choice(
                ["Mulheres Negras", "Mulheres Brancas", "Mulheres Indígenas", "Outras", np.nan],
                size=n_rows,
                p=[0.50, 0.34, 0.05, 0.05, 0.06],
            ),
            "faixa_etaria": rng_csv.choice(["18-29", "30-44", "45+", np.nan], size=n_rows, p=[0.46, 0.36, 0.14, 0.04]),
            "tipo_ocorrencia": rng_csv.choice(
                ["Imagem intima IA", "Divulgacao intima sem consentimento", "Doxing", "Controle relacional", "Perseguicao e perfis falsos"],
                size=n_rows,
            ),
            "horas_resposta": np.round(rng_csv.exponential(scale=5.0, size=n_rows), 2),
            "denuncia_resolvida": rng_csv.choice([0, 1], size=n_rows, p=[0.30, 0.70]),
        })
        fonte_dados = f"Arquivo `{caminho_csv}` não encontrado — usando fallback interno ({len(df_base)} linhas)."

    df_base["horas_resposta"] = pd.to_numeric(df_base["horas_resposta"], errors="coerce")
    df_base["denuncia_resolvida"] = pd.to_numeric(df_base["denuncia_resolvida"], errors="coerce")

    diagnostico_nulos = (
        df_base.isna()
        .mean()
        .mul(100)
        .round(1)
        .reset_index(name="percentual_nulos")
        .rename(columns={"index": "coluna"})
    )

    df_analise = df_base.copy()
    df_analise["grupo_racial_audit"] = df_analise["grupo_racial"].fillna("Não informado (Missing)")

    resumo_grupo = (
        df_analise.groupby("grupo_racial_audit", as_index=False)
        .agg(
            total_registros=("id_registro", "count"),
            mediana_horas_resposta=("horas_resposta", "median"),
            p90_horas_resposta=("horas_resposta", lambda s: round(float(np.nanpercentile(s, 90)), 2)),
            taxa_resolucao_pct=("denuncia_resolvida", lambda s: round(float(s.mean() * 100), 1)),
        )
        .sort_values("taxa_resolucao_pct")
    )

    fig_csv, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.8))
    ax1.barh(resumo_grupo["grupo_racial_audit"], resumo_grupo["taxa_resolucao_pct"], color="#2F5D62")
    ax1.set_xlabel("Taxa de Resolução (%)")
    ax1.set_title("Resolução por Grupo (com Missing)")

    ax2.barh(resumo_grupo["grupo_racial_audit"], resumo_grupo["p90_horas_resposta"], color="#7A5C61")
    ax2.axvline(2.0, color="#B24C3D", linestyle="--", linewidth=1.4, label="Meta 2h (Decreto 12.976)")
    ax2.set_xlabel("Percentil 90 — Horas de Resposta")
    ax2.set_title("Cauda Longa (P90) do Tempo de Resposta")
    ax2.legend()
    plt.tight_layout()

    mo.vstack([
        mo.md("## 4 & 6. Rethink Binaries and Hierarchies + Consider Context"),
        mo.md(f"**Fonte:** {fonte_dados} | **Contexto:** Ligue 180 (16.725 casos Jan–Mai/2026, +188,6%) e Decreto nº 12.976 (remoção até 2h)."),
        mo.ui.table(resumo_ligue_180),
        mo.ui.table(diagnostico_nulos),
        mo.ui.table(resumo_grupo),
        fig_csv,
    ])
    return ax1, ax2, caminho_csv, df_analise, df_base, diagnostico_nulos, fig_csv, fonte_dados, resumo_grupo, resumo_ligue_180


@app.cell
def _(datetime, hashlib, mo, pd, timezone):
    # Princípio 5 & 7: Embrace Pluralism + Make Labor Visible (Evidências SHA-256 e Rede de Apoio)
    evidencia_exemplo = {
        "url_conteudo": "https://exemplo-rede.social/post/987654321",
        "perfil_autor": "@perfil_agressor_exemplo",
        "descricao_ocorrido": "Divulgação não consentida e ameaça via mensagem direta",
        "coletado_em_utc": datetime.now(timezone.utc).isoformat(),
        "responsavel_registro": "Equipe de suporte / documentação autorizada",
    }

    payload_canonico = "|".join(f"{k}={v}" for k, v in sorted(evidencia_exemplo.items()))
    hash_integridade = hashlib.sha256(payload_canonico.encode("utf-8")).hexdigest()

    registro_evidencia = pd.DataFrame([{
        **evidencia_exemplo,
        "sha256_integridade": hash_integridade,
    }])

    canais_apoio = pd.DataFrame([
        {"frente": "Atendimento e acolhimento 24h", "canal": "Ligue 180", "contato": "180", "escopo": "Gratuito, 24h, todos os dias"},
        {"frente": "Atendimento por mensagem", "canal": "WhatsApp Ministério das Mulheres", "contato": "(61) 9610-0180", "escopo": "Atendimento em todo o Brasil"},
        {"frente": "Emergência imediata", "canal": "Polícia Militar", "contato": "190", "escopo": "Situações de risco imediato"},
        {"frente": "Normativa de resposta rápida", "canal": "Decreto nº 12.976", "contato": "Prazo de até 2h", "escopo": "Conteúdos íntimos sem consentimento (inclusive IA)"},
    ])

    mo.vstack([
        mo.md("## 5 & 7. Embrace Pluralism + Make Labor Visible"),
        mo.md("Reconhece o trabalho de quem registra e acolhe, com integridade SHA-256 e pluralidade de frentes de apoio."),
        mo.ui.table(registro_evidencia),
        mo.ui.table(canais_apoio),
    ])
    return canais_apoio, evidencia_exemplo, hash_integridade, payload_canonico, registro_evidencia


if __name__ == "__main__":
    app.run()
