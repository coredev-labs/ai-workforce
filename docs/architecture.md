# Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `agents/` | Definições versionadas dos profissionais |
| `skills/` | Competências por domínio |
| `knowledge/` | Proveniência, frameworks, referências técnicas e práticas |
| `standards/` | Contratos de autoria e homologação |
| `workflows/` | Processos de trabalho e Agent Factory |
| `templates/` | Modelos de agente, skill, avaliação e certificação |
| `policies/` | Regras de segurança, licenciamento e acesso |
| `evals/` | Avaliações de agentes, skills, modelos e datasets |
| `registry/` | Catálogos de versões e alocações por projeto |
| `adapters/` | Limite entre definições corporativas e execução |
| `scripts/` | Validação local da estrutura |
| `docs/` | Arquitetura e documentação de uso |

O adapter traduz capacidades, respeita permissões e aplica escopo de projeto. A memória e os dados de clientes ficam no espaço autorizado de cada projeto. O registro guarda apenas os identificadores e as referências de alocação.
