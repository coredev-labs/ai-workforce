---
name: design-agent-evaluation
description: "Avaliação de agentes. Use quando o agente precisar produzir o seguinte entregável. Matriz de cenários, evidências e decisão proposta."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Avaliação de agentes

## Entradas e pré-condições

Versão, critérios, fixtures e perfis autorizados. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Escreva critérios observáveis e casos positivos, negativos e de regressão.
2. Compare versões com entradas, permissões e perfis equivalentes.
3. Separe falhas eliminatórias da nota e reporte somente execuções verificadas.

## Saída

Matriz de cenários, evidências e decisão proposta. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Todos os resultados indicam versão e método, com lacunas explícitas.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/agent-evaluation-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/agent-evaluation-engineer/instructions.md). Base corporativa para esta competência original.
