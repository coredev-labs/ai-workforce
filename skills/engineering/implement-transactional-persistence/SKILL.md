---
name: implement-transactional-persistence
description: "Implemente persistência transacional, migrações compatíveis e deduplicação de escritas em reenvios e concorrência."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Persistência transacional

## Entradas e pré-condições

Identifique invariantes, esquema, versão do banco, leitores, escritores e efeitos externos. Use banco e fixtures autorizados. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md).

## Procedimento

1. Modele chaves, restrições e acessos necessários. Proteja invariantes no banco quando possível. Escolha isolamento, controle de versão ou bloqueio conforme o comportamento do banco e valide com concorrência real no ambiente de teste.
2. Agrupe as alterações que precisam ser atômicas. Para falhas transitórias que invalidam a transação, limite a repetição da transação inteira. Se a escrita também disparar um efeito externo, considere registrar a intenção na mesma transação com uma outbox e deduplicar no consumidor.
3. Quando o contrato permitir reenvio, vincule a chave de idempotência ao escopo autorizado e à operação. Registre um identificador do conteúdo e o resultado junto com a escrita em uma operação atômica. Defina retenção e comportamento para execução em andamento. Reenvios equivalentes recuperam o resultado conforme o contrato. Reutilização da chave com conteúdo diferente recebe conflito sem novo efeito.
4. Planeje evolução de esquema com expansão compatível, preenchimento retomável e contração posterior quando necessária. Verifique registros antigos, sobreposição entre versões e reversão ou recuperação após falha. Encaminhe a etapa destrutiva para aprovação separada.
5. Teste colisão concorrente, reenvio após perda da resposta, rollback após falha parcial e migração com dados antigos. Inspecione o estado persistido e os efeitos observados, além do retorno da operação.

## Saída e aceite

Entregue mudança revisável com invariantes, estratégia de compatibilidade e evidências de que concorrência, repetição e falha parcial preservam os efeitos definidos no contrato.

## Interrupção e escalonamento

Escale invariantes indefinidos, ausência de ambiente autorizado e ações destrutivas ou de produção. Registre as limitações de verificação.

## Proveniência e avaliação

- [PostgreSQL 17, isolamento e erros de serialização](https://www.postgresql.org/docs/17/transaction-iso.html). Exemplo de semântica de um banco. Confirme a semântica do banco adotado.
- [Casos de transação, migração e idempotência](../../../agents/backend-engineer/evals/role-case.md).
