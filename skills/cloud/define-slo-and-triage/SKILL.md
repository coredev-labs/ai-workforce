---
name: define-slo-and-triage
description: "SLO e triagem operacional. Use quando o agente precisar produzir o seguinte entregável. Diagnóstico e proposta de mitigação."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# SLO e triagem operacional

## Entradas e pré-condições

Indicadores, janela, população afetada e dependências. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Defina numerador, denominador, objetivo e janela do SLO.
2. Verifique impacto por região, serviço e operação com fontes de telemetria.
3. Priorize medidas reversíveis e declare sinais para encerrar ou escalar.

## Saída

Diagnóstico e proposta de mitigação. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Impacto, lacunas de observabilidade e critérios de recuperação estão explícitos.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/sre-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/sre-engineer/instructions.md). Base corporativa para esta competência original.
