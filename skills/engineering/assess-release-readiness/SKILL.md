---
name: assess-release-readiness
description: "Prontidão de release. Use quando o agente precisar produzir o seguinte entregável. Checklist de prontidão com plano de reversão."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Prontidão de release

## Entradas e pré-condições

Mudanças, versão, dependências, evidências e responsáveis. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Confira compatibilidade, versão e critérios de liberação.
2. Identifique migrações, dependências e condições de reversão.
3. Produza recomendação de liberar ou bloquear com evidências e decisão pendente.

## Saída

Checklist de prontidão com plano de reversão. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- A decisão proposta cita critérios atendidos, evidências faltantes e impactos.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/release-manager/evals/role-case.md).
- [Instruções do papel](../../../agents/release-manager/instructions.md). Base corporativa para esta competência original.
