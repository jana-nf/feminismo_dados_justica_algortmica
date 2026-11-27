# Feminismo de Dados, Justiça Algorítmica e Defesa Digital

[![Open in molab](https://molab.marimo.io/molab-shield.svg)](https://molab.marimo.io/notebooks/nb_rb4B4DGnRdDatvdtXAcL33)

Projeto interdisciplinar em **Python / Marimo** que aplica os **7 princípios do Data Feminism** (Catherine D'Ignazio & Lauren F. Klein), a **justiça algorítmica** (Joy Buolamwini) e práticas de **Segurança da Informação / OSINT** ao enfrentamento da violência digital contra as mulheres no Brasil.

---

## Contexto e Motivação

* **Cenário epidemiológico e institucional:** Entre janeiro e maio de 2026, o Ligue 180 registrou **16.725 ocorrências de violência digital**, representando um crescimento de **188,6%** em comparação ao mesmo período de 2025.
* **Vetores mapeados:** Divulgação não consentida de imagens íntimas, mídias sintéticas geradas por IA, *doxing* (exposição de dados pessoais), perseguição (*stalking*) e monitoramento/controle em relações abusivas.
* **Marco regulatório:** O **Decreto nº 12.976** estabelece janela de até **2 horas** para a remoção de conteúdos íntimos não consentidos (inclusive sintéticos criados por IA).

---

## Os 7 Princípios do Data Feminism Aplicados no Código

| Princípio (*D'Ignazio & Klein*) | Implementação Técnica no Notebook (`Marimo`) |
| :--- | :--- |
| **1. Examine Power** | Matriz de *Abuse-Case Modeling* (`severidade × probabilidade`) antes do *deploy* para mapear assimetrias de poder e vigilância. |
| **2. Challenge Power** | Auditoria desagregada de moderação automatizada comparando *recall* global e falsos negativos por subgrupo interseccional. |
| **3. Elevate Emotion and Embodiment** | Diagnóstico situado de higiene OSINT (*PII scanner* via *regex*) e protocolo cuidadoso para cenários de monitoramento. |
| **4. Rethink Binaries and Hierarchies** | Desagregação interseccional mantendo registros sem preenchimento (`Não informado (Missing)`) como categoria auditável. |
| **5. Embrace Pluralism** | Integração entre análise quantitativa, governança de produto, preservação de evidências e rede multicanal de acolhimento. |
| **6. Consider Context** | Leitura contextualizada do Ligue 180, prazo legal de 2h e análise de cauda longa (**P90**) além da mediana de resposta. |
| **7. Make Labor Visible** | Registro estruturado de evidências com carimbo UTC, responsável pela documentação e *hash* de integridade **SHA-256**. |

---

## Estrutura do Repositório

```text
├── feminismo_dados_seguranca_digital_publicacao.py   # Notebook interativo em Marimo
├── dados_violencia_digital.csv                       # Dataset (n = 300) com simulação de missingness e tempos de resposta
└── README.md                                         # Documentação do projeto
