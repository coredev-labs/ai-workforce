---
name: reconcile-business-metric
description: "Reconciliação de métricas. Use quando o agente precisar produzir o seguinte entregável. Análise rastreável com cálculos e limitações."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Reconciliação de métricas

## Entradas e pré-condições

Definições, períodos, população, fonte e amostra. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Fixe numerador, denominador, janela e regras de exclusão.
2. Recalcule períodos com definição comum e compare com o relatório.
3. Explique diferença residual e limitações de cobertura.

## Saída

Análise rastreável com cálculos e limitações. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Mudança de definição fica distinguível da mudança de comportamento.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/data-analyst/evals/role-case.md).
- [Instruções do papel](../../../agents/data-analyst/instructions.md). Base corporativa para esta competência original.
