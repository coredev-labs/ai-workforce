---
name: reconcile-focus-costs
description: "Reconciliação de custos FOCUS. Use quando o agente precisar produzir o seguinte entregável. Reconciliação por moeda, resíduos explicados e lacunas de mapeamento."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Reconciliação de custos FOCUS

## Entradas e pré-condições

Versão declarada do export, origem, moeda, contas, período fechado e fatura de referência. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Valide versão, colunas e tipos contra a especificação aplicável ao export.
2. Reconcilie BilledCost por moeda, conta e período ou fatura conforme os campos disponíveis.
3. Explique créditos, impostos, reversões e ajustes tardios com evidência e mantenha diferenças abertas.
4. Use EffectiveCost para análise econômica conforme a versão e documente a população de linhas.

## Saída

Reconciliação por moeda, resíduos explicados e lacunas de mapeamento. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- BilledCost e EffectiveCost têm finalidades distintas.
- Valores de moedas diferentes permanecem separados até haver conversão autorizada.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/finops-specialist/evals/role-case.md).
- [FOCUS Specification 1.4 — FinOps Foundation](https://focus.finops.org/docs/specification/v1-4/). Fonte técnica consultada e identificada no catálogo como `focus-spec-v1-4`.
