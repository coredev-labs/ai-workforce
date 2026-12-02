# Skill Standard

Use `skills/<domínio>/<name>/SKILL.md`, com frontmatter YAML e corpo Markdown. O campo `name` deve coincidir com o diretório, ter de 1 a 64 caracteres e usar letras minúsculas ASCII, dígitos e hífens simples entre segmentos. `description` tem de 1 a 1.024 caracteres e descreve o que a skill faz e quando acioná-la. Respeite os limites e tipos dos campos opcionais definidos na [especificação Agent Skills](https://agentskills.io/specification).

Inclua pré-condições, entradas, procedimento, saídas, critérios de aceite e condições de escalonamento. Use caminhos relativos para `references/`, `scripts/` e `assets/`, quando necessários. Carregue materiais complementares conforme a tarefa. Permissões efetivas vêm das políticas do agente e do projeto.

Vincule a versão da skill às fontes fixadas e revisadas em `knowledge/source-registry.yaml` e à suíte de avaliação no registro de skills. Scripts e dependências passam pela mesma revisão da skill. Use o [modelo](../templates/skill/skill-name/SKILL.md) para começar.
