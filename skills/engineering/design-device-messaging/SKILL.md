---
name: design-device-messaging
description: "Mensageria de dispositivos. Use quando o agente precisar produzir o seguinte entregável. Contrato de comunicação e cenários de verificação."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Mensageria de dispositivos

## Entradas e pré-condições

Capacidades, conectividade, payload e limites de armazenamento. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Modele identidade do dispositivo, versão do payload e sequência de eventos.
2. Especifique fila offline, repetição, descarte e deduplicação.
3. Escreva cenários de desconexão, reordenação e retomada em simulador.

## Saída

Contrato de comunicação e cenários de verificação. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Mensagens repetidas ou atrasadas têm tratamento determinístico.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/iot-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/iot-engineer/instructions.md). Base corporativa para esta competência original.
