---
name: design-agent-contract
description: "Desenho de contratos de agentes. Use quando o agente precisar produzir o seguinte entregável. Contrato, matriz de capacidades e cenários de falha."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Desenho de contratos de agentes

## Entradas e pré-condições

Briefing, políticas, requisitos de autonomia e recursos disponíveis. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Defina responsabilidades, entradas, saídas e pontos de encaminhamento.
2. Modele escopo de memória e ferramentas com permissões mínimas.
3. Especifique como o adapter deve recusar operações e como verificar portabilidade.

## Saída

Contrato, matriz de capacidades e cenários de falha. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada capacidade tem justificativa, escopo e verificação.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/principal-agent-architect/evals/role-case.md).
- [Instruções do papel](../../../agents/principal-agent-architect/instructions.md). Base corporativa para esta competência original.
