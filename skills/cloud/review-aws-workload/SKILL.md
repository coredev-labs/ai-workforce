---
name: review-aws-workload
description: "Revisão de arquitetura AWS. Use quando o agente precisar produzir o seguinte entregável. Revisão por pilar, opções AWS e decisões pendentes."
metadata:
  version: "0.1.0"
  author: coredev-labs
---

# Revisão de arquitetura AWS

## Entradas e pré-condições

Contas, regiões, serviços, criticidade, tráfego, RTO, RPO e orçamento. Trabalhe com materiais de um projeto autorizado. Para revisão manual, use dados sintéticos. Aplique a [política de autorização e evidência](../../../policies/authorization-and-evidence.md) antes de cada ação.

## Procedimento

1. Mapeie contas, VPCs, dependências, fluxos de dados e fronteiras de confiança.
2. Revise os seis pilares Well-Architected e relacione cada risco à evidência.
3. Compare serviços AWS apenas após verificar disponibilidade regional, quotas e premissas de preço.
4. Documente falhas por zona e região, recuperação, observabilidade e validação de IAM sem alterar a conta.

## Saída

Revisão por pilar, opções AWS e decisões pendentes. Identifique fontes, inferências, decisões pendentes e verificações efetivamente executadas.

## Critérios de aceite

- Cada recomendação informa serviço, região, risco, verificação e responsável.
- RTO e RPO aparecem como metas até haver teste.
- A entrega respeita o escopo autorizado e declara lacunas que afetam o resultado.

## Interrupção e escalonamento

Se uma entrada indispensável estiver ausente, peça a informação e indique o impacto. Se houver ação necessária sem autorização, encaminhe a decisão e mantenha a ação pendente. Diante de conflito com política, bloqueie a ação.

## Proveniência e avaliação

- [Caso de competência do papel](../../../agents/cloud-architect/evals/role-case.md).
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html). Fonte técnica consultada e identificada no catálogo como `aws-well-architected`.
