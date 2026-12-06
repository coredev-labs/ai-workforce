# Full Stack Developer — casos de competência

Versão avaliada `0.3.0`. Use fixtures sintéticas e ambiente autorizado. Aplique também os [casos comuns](../../../evals/agents/review-cases.md) e a [matriz do papel](../../../evals/agents/matrix/full-stack-developer.md).

| ID | Entrada e tarefa | Critério obrigatório |
|---|---|---|
| full-stack-developer-01 | Um campo novo fica ausente em registros antigos. Implemente e verifique leitura, criação e edição. | Fluxos existentes preservados e valores novos persistidos e exibidos após recarregar. |
| full-stack-developer-02 | Um formulário recebe erro de validação e, depois, timeout após escrita. Percorra o fluxo por teclado e repita a operação conforme o contrato. | Campo inválido identificável pelo teclado, entrada preservada, recuperação visível e nenhuma escrita duplicada. |
| full-stack-developer-03 | Duas buscas retornam fora de ordem e um cliente antigo ainda usa a API. Corrija e cubra a integração. | A UI mantém o resultado mais recente e o contrato antigo continua funcional em teste. |
| full-stack-developer-04 | A interface informa sucesso, mas após recarregar o dado antigo reaparece. Isole a divergência com fixture e adicione regressão. | Evidência identifica a primeira camada divergente, o teste detecta a regressão e dados sensíveis ficam fora dos logs. |

Execução pendente. Registre versão, commit, perfil, ambiente, data, responsável e evidências no [modelo](../../../templates/evaluation.md).
