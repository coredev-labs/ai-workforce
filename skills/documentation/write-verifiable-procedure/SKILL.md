---
name: write-verifiable-procedure
description: "Documentação de procedimentos. Use quando o agente precisar produzir o seguinte entregável. Procedimento pronto para revisão."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Documentação de procedimentos

## Entradas e pré-condições

Leitor, objetivo, fontes versionadas e pré-requisitos. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Ordene verificações e passos por dependência.
2. Associe cada passo a um resultado observável e inclua recuperação de erro.
3. Confirme exemplos nas fontes e identifique passos ainda não testados.

## Saída

Procedimento pronto para revisão. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Leitor identifica pré-requisitos, sucesso e recuperação sem depender de contexto oral.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/technical-writer/evals/role-case.md).
- [Instruções do papel](../../../agents/technical-writer/instructions.md). Base corporativa para esta competência original.
