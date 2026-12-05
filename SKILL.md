---
name: municipal-ai-governance-kit
description: Monta o kit de governança de IA para uma prefeitura ou órgão público municipal brasileiro — diagnóstico de maturidade, inventário e classificação de risco dos usos de IA, minuta de política de uso de IA para servidores, minuta de portaria do Comitê/CoE de IA, mapa de frameworks (LGPD, LAI, Lei do Governo Digital, PBIA, ISO/IEC 42001, NIST AI RMF) e cronograma de implantação em 5 etapas. Use quando o usuário pedir "governança de IA para prefeitura", "política de uso de IA no setor público", "comitê de IA municipal", "inventário de IA da prefeitura", "matriz de risco de IA para órgão público" ou quiser estruturar o uso responsável de IA em uma administração municipal.
---

# Kit de governança de IA para prefeituras

Esta skill produz um pacote de governança de IA sob medida para uma administração municipal. O resultado é um conjunto de documentos que a prefeitura pode adaptar, aprovar e publicar. Nada aqui é parecer jurídico: toda minuta deve passar pela Procuradoria do município antes de ser assinada.

## Quando usar

- A prefeitura já usa IA de forma dispersa (servidores com ChatGPT/Claude/Copilot, chatbots de atendimento, triagem de documentos) e precisa de regras.
- Vai contratar uma solução com IA e precisa de critérios de risco e de contratação.
- Quer criar um Comitê de IA ou Centro de Excelência (CoE) e precisa da portaria e do regimento.

## Entradas a pedir (se não vierem no pedido)

1. Porte do município (população aproximada) e estrutura (secretarias, existência de TI própria, DPO/Encarregado de dados nomeado).
2. Usos de IA já existentes ou planejados (mesmo informais).
3. Qual entregável é prioritário: diagnóstico, política, portaria, inventário ou o pacote completo.
4. Prazo e quem patrocina (prefeito, secretaria de governo, TI, controladoria).

Se o usuário não souber responder, siga com premissas razoáveis e marque `[CONFIRMAR]` em cada uma.

## Fluxo de trabalho — as 5 etapas

Siga `references/cinco-etapas.md`. Resumo:

1. **Diagnóstico** — aplicar o questionário de `references/diagnostico-maturidade.md` (6 dimensões, escala 1–5) e registrar o nível de maturidade.
2. **Inventário e risco** — preencher `templates/inventario-usos-ia.csv` e rodar `scripts/classificar_risco.py` para classificar cada uso (baixo, médio, alto, inaceitável) e gerar a matriz.
3. **Política e normas** — adaptar `templates/politica-uso-ia-servidores.md` e `templates/portaria-comite-ia.md`.
4. **Estrutura (Comitê/CoE)** — definir papéis com `references/coe-papeis.md`.
5. **Capacitação e monitoramento** — plano de literacia em IA por público, indicadores e ciclo de revisão (cronograma em `templates/cronograma-90-dias.md`).

## Classificação de risco

```bash
python3 scripts/classificar_risco.py templates/inventario-usos-ia.csv --saida output/
```

Gera `output/matriz_risco.md` (tabela por uso, com nível de risco e controles mínimos) e `output/matriz_risco.csv`. Os critérios estão em `references/criterios-risco.md` e são inspirados na abordagem por risco do PL 2338/2023 e do AI Act europeu. Ajuste os pesos no topo do script se a prefeitura tiver critérios próprios.

## Regras de redação

- Linguagem simples, voltada ao servidor que não é técnico. Frases curtas.
- Toda obrigação com responsável e prazo ("A Secretaria de X fará Y em até Z dias").
- Cite a base legal ao lado da regra (ex.: "art. 6º, LGPD").
- Nunca afirme que um projeto de lei já é lei: verifique a situação de tramitação do PL 2338/2023 e de normas estaduais antes de citar. Marque `[VERIFICAR VIGÊNCIA]` quando não puder conferir.
- Não invente números de decretos ou portarias locais; deixe `nº [__]/[ano]`.
- Dados pessoais de cidadãos nunca entram em ferramentas de IA sem base legal, contrato com cláusulas de proteção de dados e avaliação de impacto (RIPD) quando couber.

## Entregáveis

| Arquivo | Origem |
|---|---|
| Relatório de diagnóstico | `references/diagnostico-maturidade.md` |
| Matriz de risco | `scripts/classificar_risco.py` |
| Política de uso de IA | `templates/politica-uso-ia-servidores.md` |
| Portaria do Comitê de IA | `templates/portaria-comite-ia.md` |
| Cronograma de implantação | `templates/cronograma-90-dias.md` |
| Mapa de frameworks | `references/frameworks.md` |

Entregue em .docx ou documento editável quando o usuário pedir; mantenha os marcadores `[CONFIRMAR]` e `[VERIFICAR VIGÊNCIA]` visíveis até a revisão.
