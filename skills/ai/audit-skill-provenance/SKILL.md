---
name: audit-skill-provenance
description: "Auditoria de proveniência de skills. Use quando o agente precisar produzir o seguinte entregável. Dossiê por artefato com riscos e evidências."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Auditoria de proveniência de skills

## Entradas e pré-condições

URL, commit, artefato e uso pretendido. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Identifique arquivo e revisão e registre a licença aplicável ao artefato.
2. Inspecione instruções, scripts, instalação, rede, dados e dependências sem executar conteúdo.
3. Classifique riscos e liste evidências pendentes antes de encaminhar para homologação.

## Saída

Dossiê por artefato com riscos e evidências. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Instalação permanece bloqueada com licença ou segurança pendente.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/knowledge-skills-engineer/evals/role-case.md).
- [Instruções do papel](../../../agents/knowledge-skills-engineer/instructions.md). Base corporativa para esta competência original.
