---
name: design-artifact-promotion
description: "Promoção de artefatos. Use quando o agente precisar produzir o seguinte entregável. Fluxo de promoção e recuperação."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Promoção de artefatos

## Entradas e pré-condições

Pipeline atual, ambientes, identidade e dependências. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Defina identidade de artefato e evidências de build.
2. Modele promoção por digest, controles de acesso e gates por ambiente.
3. Planeje falha parcial, repetição e reversão com verificação.

## Saída

Fluxo de promoção e recuperação. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- A mesma versão verificável é promovida e toda alteração tem retorno previsto.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/devops-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/devops-engineer/instructions.md). Base corporativa para esta competência original.
