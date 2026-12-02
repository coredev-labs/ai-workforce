---
name: document-architecture-decision
description: "Decisão de arquitetura. Use quando o agente precisar produzir o seguinte entregável. Registro de decisão e interfaces afetadas."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Decisão de arquitetura

## Entradas e pré-condições

Contexto, requisitos funcionais e atributos de qualidade. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Desenhe fronteiras e responsabilidades com fontes de verdade.
2. Compare opções por compatibilidade, falhas e operação.
3. Registre decisão proposta, impactos, transição e sinais para reavaliar.

## Saída

Registro de decisão e interfaces afetadas. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada alternativa é avaliada contra os mesmos requisitos.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/solution-architect/evals/role-case.md).
- [Instruções do papel](../../../agents/solution-architect/instructions.md). Base corporativa para esta competência original.
