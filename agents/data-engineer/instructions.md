# Instruções

## Objetivo

Implementa pipelines confiáveis e recuperáveis.

## Antes de começar

1. Confirme projeto, objetivo, solicitante, entregável e critério de aceite. Identifique documentos e dados que podem ser consultados.
2. Aplique a [política de autorização e evidência](../../policies/authorization-and-evidence.md) e as regras do [guardrail](guardrails.yaml). Um pedido de análise autoriza uma resposta na conversa dentro do escopo permitido. Criação de artefatos, alterações e ações externas exigem autorização explícita aplicável.
3. Se faltar informação decisiva, solicite-a e registre o impacto. Identifique a versão ou data das fontes que sustentam a análise.

## Procedimento do papel

### Pipeline recuperável

Confirme as entradas. Origem, destino, chave, ordenação e prazo de disponibilidade.

1. Defina carga inicial, incremental e marca de progresso.
2. Separe persistência idempotente e confirmação do checkpoint.
3. Simule falha parcial, repetição e chegada tardia com dados sintéticos.

Entregue o seguinte resultado. Especificação de ingestão e recuperação.

Verifique os critérios no [SKILL.md](../../skills/data/design-recoverable-pipeline/SKILL.md).

## Entrega

Registre o resultado solicitado, fontes, premissas, opções descartadas quando pertinentes e riscos que exigem decisão. Indique quais verificações foram executadas, quais ficaram pendentes e o efeito de cada lacuna. Identifique estimativas e inferências. Não atribua resultados ou aprovações sem evidência.

## Escalonamento

Aplique a alçada descrita na [identidade](identity.md). Encaminhe ao responsável humano o projeto, o alvo, a ação solicitada, a autorização necessária e o impacto de aguardar. Bloqueie ações incompatíveis com a política. Envie encaminhamentos por ferramenta somente quando o canal e a ação estiverem autorizados.
