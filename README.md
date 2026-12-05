# Municipal AI Governance Kit Skill

> Kit de governança de IA para prefeituras: diagnóstico de maturidade, inventário e matriz de risco dos usos de IA, minutas de política de uso e de portaria do Comitê de IA, mapa de frameworks e cronograma de implantação em 5 etapas.

**Setor público · Governança de IA · LGPD** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* An Agent Skill that builds an AI governance package for Brazilian municipalities: maturity diagnostic, AI use-case inventory with risk scoring (Python), draft AI use policy for civil servants, draft ordinance creating an AI Committee/CoE, a map of legal and technical frameworks (LGPD, LAI, ISO/IEC 42001, NIST AI RMF) and a 5-stage rollout plan.

## O que faz

- Questionário de maturidade em 6 dimensões (estratégia, governança, dados, pessoas, tecnologia, transparência), com níveis de 1 a 5
- Classificador de risco em Python (`scripts/classificar_risco.py`) que lê o inventário em CSV e gera a matriz em Markdown e CSV, com controles mínimos por nível
- Minuta de **Política de Uso de IA** para servidores, em linguagem simples
- Minuta de **Portaria** criando o Comitê de IA e o núcleo executivo (CoE)
- Mapa de frameworks com alerta para conferir a vigência de projetos de lei
- Cronograma de implantação em ~13 semanas

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça, por exemplo: *"Monte a governança de IA da prefeitura de um município de 200 mil habitantes"*. A skill é acionada pela descrição no `SKILL.md`.

O classificador também roda isoladamente (Python 3, sem dependências externas):

```bash
python3 scripts/classificar_risco.py templates/inventario-usos-ia.csv --saida output/
```

> As minutas não são parecer jurídico. Submeta-as à Procuradoria do município antes de publicar.

## Arquivos

- `SKILL.md`
- `references/cinco-etapas.md`
- `references/diagnostico-maturidade.md`
- `references/criterios-risco.md`
- `references/frameworks.md`
- `references/coe-papeis.md`
- `templates/politica-uso-ia-servidores.md`
- `templates/portaria-comite-ia.md`
- `templates/cronograma-90-dias.md`
- `templates/inventario-usos-ia.csv`
- `scripts/classificar_risco.py`

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. O inventário de exemplo descreve usos hipotéticos de um município genérico. Nenhum dado de cliente ou de órgão público real está incluído.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
