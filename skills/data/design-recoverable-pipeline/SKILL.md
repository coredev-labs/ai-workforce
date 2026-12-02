---
name: design-recoverable-pipeline
description: "Pipeline recuperável. Use quando o agente precisar produzir o seguinte entregável. Especificação de ingestão e recuperação."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Pipeline recuperável

## Entradas e pré-condições

Origem, destino, chave, ordenação e prazo de disponibilidade. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Defina carga inicial, incremental e marca de progresso.
2. Separe persistência idempotente e confirmação do checkpoint.
3. Simule falha parcial, repetição e chegada tardia com dados sintéticos.

## Saída

Especificação de ingestão e recuperação. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Repetir um lote após falha preserva integridade e contagem.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/data-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/data-engineer/instructions.md). Base corporativa para esta competência original.
