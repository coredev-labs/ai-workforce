---
name: refine-product-backlog
description: "Proponha fronteiras de produto e refine backlogs ordenados com critérios de aceite, dependências compartilhadas e transição incremental."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Fronteiras de produto e refinamento de backlog

## Entradas e pré-condições

Confirme resultados desejados, jornadas, usuários, regras, módulos atuais, dados e integrações autorizados. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md).

## Procedimento

1. Agrupe jornadas por público, problema e resultado que pode evoluir como produto. Para cada candidato, declare objetivo, escopo, responsável proposto e decisões pendentes. Use a arquitetura atual para levantar dependências. Uma fronteira de produto pode manter componentes técnicos compartilhados.
2. Mapeie propriedade e consumo de dados, identidade, integrações e outras capacidades compartilhadas. Registre origem, consumidor, contrato e responsável proposto. Em conflitos, apresente opções e impacto sobre consumidores existentes e encaminhe a decisão.
3. Mantenha um backlog ordenado por produto. Cada item indica jornada, resultado esperado, regras, exemplos observáveis de aceite e dependências. Ordene por impacto no objetivo, risco e sequência de dependências. Quando um item é compartilhado, registre-o no backlog responsável e referencie-o nos demais.
4. Divida a transição em incrementos que preservem as jornadas em uso. Identifique compatibilidade, condições de migração e recuperação e critérios para rever a separação. Valide com as áreas afetadas antes de tratar uma fronteira como decidida.
5. Compare resultados observados com os critérios de aceite por item. Registre itens aceitos com evidência, itens em revisão e verificações pendentes.

## Saída e aceite

Entregue mapa de produtos, backlogs e decisões em aberto. Cada produto tem objetivo e jornadas identificáveis, cada dependência compartilhada tem responsável proposto e os itens prioritários têm critérios de aceite verificáveis.

## Interrupção e escalonamento

Escale fronteiras conflitantes, mudanças de acesso, migrações e liberação. Quando faltar evidência ou aprovação, sinalize o impacto e mantenha o item pendente.

## Proveniência e avaliação

- Competência original baseada nos procedimentos de [regras de negócio](../model-business-rules/SKILL.md) e [priorização de hipóteses](../prioritize-product-hypotheses/SKILL.md).
- [Casos de competência](../../../agents/product-owner/evals/role-case.md).
