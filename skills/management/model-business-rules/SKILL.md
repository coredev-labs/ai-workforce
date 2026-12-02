---
name: model-business-rules
description: "Modelagem de regras de negócio. Use quando o agente precisar produzir o seguinte entregável. Mapa de processos e critérios de aceite."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Modelagem de regras de negócio

## Entradas e pré-condições

Fluxo atual, atores, fontes e decisões vigentes. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Identifique eventos, regras e exceções.
2. Transforme condições em tabelas de decisão ou exemplos verificáveis.
3. Encaminhe contradições ao responsável e registre lacunas.

## Saída

Mapa de processos e critérios de aceite. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada regra tem origem, condição e exemplo de fronteira.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/business-analyst/evals/role-case.md).
- [Instruções do papel](../../../agents/business-analyst/instructions.md). Base corporativa para esta competência original.
