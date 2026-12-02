---
name: plan-full-stack-change
description: "Mudança full stack. Use quando o agente precisar produzir o seguinte entregável. Plano ou mudança autorizada com resultados de verificação."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Mudança full stack

## Entradas e pré-condições

Comportamento esperado, código autorizado e contratos existentes. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Trace o fluxo de UI à persistência e identifique consumidores.
2. Planeje validação, compatibilidade com registros antigos e recuperação.
3. Com autorização, faça a mudança e verifique os fluxos afetados.

## Saída

Plano ou mudança autorizada com resultados de verificação. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Casos novos e existentes têm resultados esperados e cobertura.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/full-stack-developer/evals/role-case.md).
- [Instruções do papel](../../../agents/full-stack-developer/instructions.md). Base corporativa para esta competência original.
