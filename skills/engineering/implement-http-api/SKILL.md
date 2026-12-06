---
name: implement-http-api
description: "Implemente ou corrija APIs HTTP com contratos compatíveis, autorização no servidor e testes de integração."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Implementação de APIs HTTP

## Entradas e pré-condições

Confirme o comportamento esperado, os consumidores, o contrato vigente, o modelo de identidade e um ambiente autorizado para testes sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md).

## Procedimento

1. Trace a rota até a regra de negócio e suas dependências. Use os padrões do projeto para schemas, erros, autenticação e serialização. Registre método, entradas, respostas, códigos de erro e compatibilidade de consumidores existentes no contrato adotado pelo projeto.
2. Valide tipo, limites e campos permitidos na entrada. Autentique e autorize no servidor em cada operação e recurso, incluindo escopo de tenant quando existir. Use operações parametrizadas e respostas que não revelem segredos ou detalhes internos. Reaproveite a [revisão defensiva](../../security/review-defensive-controls/SKILL.md).
3. Em integrações remotas, derive timeout do orçamento da operação. Limite tentativas a falhas transitórias e a operações cuja repetição seja segura. Para escritas com deduplicação ou mudanças de banco, aplique a [skill de persistência](../implement-transactional-persistence/SKILL.md).
4. Em correções, reproduza o sintoma com uma fixture local, correlacione a requisição com logs ou traces sanitizados, isole se a falha está na rota, na regra, na persistência ou na dependência e transforme a reprodução em teste de regressão.
5. Verifique sucesso, entradas inválidas, acesso permitido e negado, falhas de dependências e compatibilidade dos consumidores. Use a [matriz por risco](../../quality/design-risk-based-tests/SKILL.md) e registre a diferença entre testes com simuladores e integrações efetivamente executadas.

## Saída e aceite

Entregue alteração revisável, contrato atualizado quando aplicável e evidências de testes com comandos, ambiente e resultados. Os comportamentos novos e preservados são verificáveis pelos pontos de entrada normais.

## Interrupção e escalonamento

Escale quebra de contrato, dúvida sobre autorização ou falta de ambiente seguro. Registre como pendente cada verificação indisponível.

## Proveniência e avaliação

- [RFC 9110, semântica HTTP e métodos idempotentes](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2).
- [OpenAPI 3.1.1, objetos de operação e resposta](https://spec.openapis.org/oas/v3.1.1.html#operation-object).
- [Casos de implementação e diagnóstico](../../../agents/backend-engineer/evals/role-case.md).
