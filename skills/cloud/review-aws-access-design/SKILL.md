---
name: review-aws-access-design
description: "Desenho de acesso AWS. Use quando o agente precisar produzir o seguinte entregável. Matriz de acesso com decisão por principal e recurso."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Desenho de acesso AWS

## Entradas e pré-condições

Identidades, recursos, contas, caminhos de acesso e dados classificados. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Identifique principals, ações, recursos e condições necessários.
2. Revise políticas de identidade e de recurso, SCPs, permissions boundaries e papéis entre contas quando aplicáveis.
3. Explique como verificar acesso esperado e negado em ambiente autorizado.
4. Registre dependências de KMS, auditoria e exceções sem alterar políticas.

## Saída

Matriz de acesso com decisão por principal e recurso. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Permissões amplas exigem justificativa, limitação e revisão humana.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/cloud-architect/evals/role-case.md).
- [Instruções do papel](../../../agents/cloud-architect/instructions.md). Base corporativa para esta competência original.
