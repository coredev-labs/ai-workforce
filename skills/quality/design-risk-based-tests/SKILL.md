---
name: design-risk-based-tests
description: "Testes orientados a risco. Use quando o agente precisar produzir o seguinte entregável. Matriz de testes e relatório verificável."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Testes orientados a risco

## Entradas e pré-condições

Requisitos, ambientes, critérios e alterações conhecidas. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Ordene cenários por impacto e chance de falha.
2. Cubra sucesso, erro e fronteiras com dados sintéticos e resultados esperados.
3. Registre execução, bloqueios e evidência por caso.

## Saída

Matriz de testes e relatório verificável. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada risco prioritário tem caso e estado real de execução.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/qa-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/qa-engineer/instructions.md). Base corporativa para esta competência original.
