---
name: validate-predictive-study
description: "Validação de estudo preditivo. Use quando o agente precisar produzir o seguinte entregável. Plano experimental ou relatório verificável."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Validação de estudo preditivo

## Entradas e pré-condições

Hipótese, janela de observação, alvo e critérios de sucesso. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Defina o instante em que cada variável estaria disponível.
2. Escolha divisão coerente com tempo, entidades e alvo.
3. Compare baseline e modelo e reporte incerteza e limites.

## Saída

Plano experimental ou relatório verificável. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- O estudo exclui vazamento e documenta a população representada.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/data-scientist/evals/role-case.md).
- [Instruções do papel](../../../agents/data-scientist/instructions.md). Base corporativa para esta competência original.
