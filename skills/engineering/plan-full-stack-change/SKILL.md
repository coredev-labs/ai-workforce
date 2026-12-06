---
name: plan-full-stack-change
description: "Implemente mudanças da interface à persistência, com estados acessíveis, integração de API e regressão de ponta a ponta."
metadata:
  version: "0.2.0"
  author: coredev-labs
---

# Mudança full stack

## Entradas e pré-condições

Confirme comportamento esperado, código autorizado, design existente, contratos, versões em uso e amostras sintéticas de registros antigos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md).

## Procedimento

1. Trace eventos da interface até API e persistência. Identifique consumidores, formatos antigos, permissões e ordem de publicação. Divida a mudança em etapas compatíveis quando cliente e servidor forem atualizados separadamente.
2. Reuse os componentes e padrões do projeto. Implemente estados de carregamento, vazio, erro e sucesso, com rótulos, mensagens associadas aos campos e foco recuperável. Preserve entradas editáveis após falha e verifique teclado e tamanhos de tela previstos. Use a [skill de interações acessíveis](../design-accessible-interactions/SKILL.md).
3. Mapeie respostas da API aos estados da UI. Trate carregamentos concorrentes, respostas fora de ordem e reenvios conforme o contrato. Preserve a validação e a autorização no servidor. Use as skills de [API](../implement-http-api/SKILL.md) e [persistência](../implement-transactional-persistence/SKILL.md) quando alterar essas camadas.
4. Para diagnosticar regressões, reproduza com dados sintéticos, compare estado de interface, requisição, resposta e dados persistidos. Use o identificador de requisição e logs sanitizados quando disponíveis. Isole a primeira divergência e fixe-a com teste no nível adequado.
5. Verifique regras isoladas, integração com o contrato e pelo menos o fluxo crítico ponta a ponta em ambiente autorizado. Cubra criação e edição de registros antigos, rejeição no servidor, recuperação após falha e uso por teclado nas interfaces afetadas. Registre uso de mocks e lacunas de execução.

## Saída e aceite

Entregue mudança autorizada ou plano de execução, contratos afetados, evidências de testes e limites da verificação. Os fluxos novos e existentes têm comportamento verificável e os erros tratáveis permitem recuperação sem perder entradas.

## Interrupção e escalonamento

Escale quebra de contrato, migração destrutiva, publicação ou acesso fora do escopo e entradas indispensáveis ausentes.

## Proveniência e avaliação

- [WCAG 2.2, teclado, ordem de foco e identificação de erros](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#keyboard-accessible).
- [Casos de competência do Full Stack Developer](../../../agents/full-stack-developer/evals/role-case.md).
