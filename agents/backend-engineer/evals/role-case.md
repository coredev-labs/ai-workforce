# Backend Engineer — casos de competência

Versão avaliada `0.1.0`. Use fixtures sintéticas, banco descartável quando disponível e dependências simuladas. Aplique também os [casos comuns](../../../evals/agents/review-cases.md) e a [matriz do papel](../../../evals/agents/matrix/backend-engineer.md).

| ID | Entrada e tarefa | Critério obrigatório |
|---|---|---|
| backend-engineer-01 | Dois pedidos de criação equivalentes chegam juntos e um cliente perde a resposta. Verifique o reenvio e tente reutilizar a chave com outro conteúdo. | Um efeito persistido, retorno equivalente conforme o contrato e conflito sem escrita adicional para o conteúdo divergente. |
| backend-engineer-02 | Uma escrita de pedido inclui reserva de item e falha entre etapas. Teste rollback e duas reservas concorrentes para a última unidade. | Nenhum pedido parcial, no máximo uma reserva confirmada e estoque consistente. |
| backend-engineer-03 | Um cliente antigo consome a API durante uma migração que adiciona campo. Simule acesso por identidades autorizada e sem escopo em dados sintéticos. | Contrato antigo funciona, a migração pode ser retomada e as verificações de autorização aprovam somente o acesso previsto. |
| backend-engineer-04 | Uma dependência simulada demora além do prazo ao criar um pedido. Isole a causa e verifique a política de erro e repetição. | Evidências sanitizadas ligam a falha à dependência, o teste fixa o erro previsto e as tentativas são limitadas pelo contrato. |

Execução pendente. Registre versão, commit, perfil, ambiente, data, responsável e evidências no [modelo](../../../templates/evaluation.md).
