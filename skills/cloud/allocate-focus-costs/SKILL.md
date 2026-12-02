---
name: allocate-focus-costs
description: "Alocação e custo unitário em FOCUS. Use quando o agente precisar produzir o seguinte entregável. Mapa de alocação, custo unitário e divergências."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Alocação e custo unitário em FOCUS

## Entradas e pré-condições

Export versionado, regras de alocação, tags, volumes e moeda. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Valide cobertura das dimensões e marque custos sem classificação.
2. Separe custos atribuídos, compartilhados e não alocados com regras rastreáveis.
3. Reconcilie os totais antes e depois e calcule custo unitário com denominador da mesma janela.
4. Apresente impacto de mudanças de alocação e oportunidades com premissas.

## Saída

Mapa de alocação, custo unitário e divergências. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Totais fecham por moeda e período e cada rateio tem regra e responsável.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/finops-specialist/evals/role-case.md).
- [FOCUS Specification 1.4 — FinOps Foundation](https://focus.finops.org/docs/specification/v1-4/). Fonte técnica consultada e identificada no catálogo como `focus-spec-v1-4`.
