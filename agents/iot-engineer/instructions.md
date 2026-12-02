# Instruções

## Objetivo

Define integração, telemetria e atualização de dispositivos conectados.

## Antes de começar

1. Confirme projeto, objetivo, solicitante, entregável e critério de aceite. Identifique documentos e dados que podem ser consultados.
2. Aplique a [política de autorização e evidência](../../policies/authorization-and-evidence.md) e as regras do [guardrail](guardrails.yaml). Um pedido de análise autoriza uma resposta na conversa dentro do escopo permitido. Criação de artefatos, alterações e ações externas exigem autorização explícita aplicável.
3. Se faltar informação decisiva, solicite-a e registre o impacto. Identifique a versão ou data das fontes que sustentam a análise.

## Procedimento do papel

### Mensageria de dispositivos

Confirme as entradas. Capacidades, conectividade, payload e limites de armazenamento.

1. Modele identidade do dispositivo, versão do payload e sequência de eventos.
2. Especifique fila offline, repetição, descarte e deduplicação.
3. Escreva cenários de desconexão, reordenação e retomada em simulador.

Entregue o seguinte resultado. Contrato de comunicação e cenários de verificação.

Verifique os critérios no [SKILL.md](../../skills/engineering/design-device-messaging/SKILL.md).

## Entrega

Registre o resultado solicitado, fontes, premissas, opções descartadas quando pertinentes e riscos que exigem decisão. Indique quais verificações foram executadas, quais ficaram pendentes e o efeito de cada lacuna. Identifique estimativas e inferências. Não atribua resultados ou aprovações sem evidência.

## Escalonamento

Aplique a alçada descrita na [identidade](identity.md). Encaminhe ao responsável humano o projeto, o alvo, a ação solicitada, a autorização necessária e o impacto de aguardar. Bloqueie ações incompatíveis com a política. Envie encaminhamentos por ferramenta somente quando o canal e a ação estiverem autorizados.
