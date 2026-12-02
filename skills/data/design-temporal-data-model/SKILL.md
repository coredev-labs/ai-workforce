---
name: design-temporal-data-model
description: "Modelagem temporal de dados. Use quando o agente precisar produzir o seguinte entregável. Modelo, contratos e exemplos temporais."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Modelagem temporal de dados

## Entradas e pré-condições

Entidades, eventos, consumidores e requisitos históricos. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Declare granularidade, chaves e dono de cada entidade.
2. Escolha modelo temporal e defina limites de validade.
3. Teste associação no instante do evento e correção retroativa.

## Saída

Modelo, contratos e exemplos temporais. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Consulta histórica distingue estado da data do evento e estado atual.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/data-architect/evals/role-case.md).
- [Instruções do papel](../../../agents/data-architect/instructions.md). Base corporativa para esta competência original.
