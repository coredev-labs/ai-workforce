---
name: design-grounded-ai-output
description: "Saída de IA fundamentada. Use quando o agente precisar produzir o seguinte entregável. Contrato, suíte de avaliação e fallback."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Saída de IA fundamentada

## Entradas e pré-condições

Fontes autorizadas, contrato de resposta e critérios de falha. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Defina baseline, formato, referência rastreável e resposta a insuficiência de dados.
2. Teste afirmações sem fonte, citações inexistentes e instruções em conteúdo recuperado.
3. Separe custos estimados de medidos e proponha fallback.

## Saída

Contrato, suíte de avaliação e fallback. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada afirmação material exige evidência ou indicação de incerteza.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/ai-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/ai-engineer/instructions.md). Base corporativa para esta competência original.
