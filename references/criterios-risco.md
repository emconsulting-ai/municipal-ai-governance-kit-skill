# Critérios de classificação de risco

Cada uso de IA é pontuado em 5 critérios (0 a 3). A soma ponderada define o nível. Alguns gatilhos levam direto a "inaceitável" ou "alto".

| Critério | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **Dados** | Públicos/sem dados pessoais | Dados internos | Dados pessoais | Dados pessoais sensíveis ou de crianças |
| **Impacto no cidadão** | Nenhum (uso interno) | Informativo | Influencia atendimento ou prioridade | Afeta acesso a direito, benefício ou sanção |
| **Autonomia** | Sugestão revisada sempre | Rascunho com revisão | Decisão com revisão por amostragem | Decisão automática sem revisão |
| **Escala** | Uso individual | Uma equipe | Uma secretaria | Toda a prefeitura / população |
| **Fornecedor** | Contrato institucional com cláusulas de IA | Contrato sem cláusulas de IA | Ferramenta gratuita institucional | Conta pessoal do servidor |

Pesos padrão: Dados 3 · Impacto 3 · Autonomia 2 · Escala 1 · Fornecedor 1. Pontuação máxima = 30.

| Pontuação | Nível |
|---|---|
| 0–8 | Baixo |
| 9–15 | Médio |
| 16–30 | Alto |

## Gatilhos

- **Inaceitável** (suspender): pontuação social de cidadãos; identificação biométrica remota em tempo real em espaço público sem base legal específica; manipulação de comportamento de grupos vulneráveis.
- **Alto automático**: decisão automática (autonomia 3) que afeta direito ou benefício (impacto 3).

- **Piso Médio**: uso em conta pessoal do servidor (fornecedor 3) nunca fica abaixo de Médio, porque não há contrato nem controle institucional dos dados.

## Controles mínimos por nível

- **Baixo**: registro no inventário; orientação da política.
- **Médio**: responsável nomeado; revisão humana documentada; teste antes de escalar.
- **Alto**: aprovação do Comitê; avaliação de impacto algorítmico e RIPD; transparência ao cidadão; log de decisões; auditoria anual.
- **Inaceitável**: não implantar ou suspender imediatamente.
