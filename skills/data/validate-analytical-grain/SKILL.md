---
name: validate-analytical-grain
description: "Validação de granularidade analítica. Use quando o agente precisar produzir o seguinte entregável. Modelo analítico e evidências de reconciliação."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Validação de granularidade analítica

## Entradas e pré-condições

Grão esperado, chaves, métricas e amostra. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Declare cardinalidade esperada em cada junção.
2. Verifique perdas, multiplicação e duplicidade antes de agregar.
3. Reconcilie totais com a origem em uma amostra com exceções.

## Saída

Modelo analítico e evidências de reconciliação. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada métrica apresenta grão, fórmula e comparação reproduzível.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/analytics-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/analytics-engineer/instructions.md). Base corporativa para esta competência original.
