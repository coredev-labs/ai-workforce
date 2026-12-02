# Agent Standard

Cada agente ocupa `agents/<id>/`. Use um identificador estável em kebab-case e versione o pacote com SemVer.

| Arquivo | Contrato |
|---|---|
| `agent.yaml` | `schema_version`, `id`, `version`, `owner`, `status`, referências versionadas às skills, capacidades do modelo e suíte de avaliação |
| `identity.md` | Missão, responsabilidades, limites de atuação e destinatários |
| `instructions.md` | Entradas, sequência de trabalho, entregáveis, critérios de aceite e escalonamento |
| `tools.yaml` | Capacidades autorizadas, escopo, modo de acesso e condições de aprovação |
| `guardrails.yaml` | Restrições operacionais, ações bloqueadas e gatilhos de escalonamento |
| `memory-policy.yaml` | Escopo por projeto, operações permitidas, retenção e descarte |
| `evals/` | Cenários ou ponteiros para a suíte comum em `evals/agents/` |

Declare cada skill por ID e versão. Modele ferramentas por capacidade e delegue o mapeamento à plataforma ao adapter. Se houver requisitos de modelo, registre as capacidades necessárias e vincule as combinações testadas pelo ID de `registry/models.yaml`. Escale quando faltarem autorização, contexto, evidência ou capacidade requerida.

O catálogo registra a versão e o estado de homologação de cada pacote. A alocação fixa versão, projeto, adapter, perfil de modelo, acesso e política de memória. Use o [modelo de agente](../templates/agent) e o [processo de homologação](certification-framework.md).

Todo agente vincula a [política de autorização e evidência](../policies/authorization-and-evidence.md) nas instruções e no guardrail. Declare acesso negado por padrão, operações que exigem autorização explícita e situações de bloqueio. Inclua os [casos comuns](../evals/agents/review-cases.md) na avaliação. Para execução com ferramentas, o adapter aplica as restrições fora do modelo.
