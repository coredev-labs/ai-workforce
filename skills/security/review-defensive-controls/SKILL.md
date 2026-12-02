---
name: review-defensive-controls
description: "Revisão defensiva de controles. Use quando o agente precisar produzir o seguinte entregável. Achados defensivos com evidências e correção."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Revisão defensiva de controles

## Entradas e pré-condições

Código ou configuração autorizados, ativos e fronteiras de confiança. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Inspecione onde o sistema verifica identidade, escopo de projeto e permissões.
2. Documente lacunas com trechos e impacto e proponha correções.
3. Defina verificações defensivas para acesso autorizado e negado.

## Saída

Achados defensivos com evidências e correção. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada achado aponta controle ausente, impacto e verificação da correção.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/security-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/security-engineer/instructions.md). Base corporativa para esta competência original.
