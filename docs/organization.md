# Organograma da CoreDev Labs

A direção humana define prioridades, orçamento e aprovações. O [Chief of Staff](../agents/chief-of-staff/identity.md) coordena as demandas e os encaminhamentos. O jurídico de pesquisa encaminha conclusões profissionais a advogado habilitado na jurisdição. O desenho organiza 35 papéis e representa coordenação funcional.

```mermaid
flowchart TD
    Owner["Direção humana · prioridades e aprovações"]
    Staff["Chief of Staff · coordenação dos agentes"]
    Owner --> Staff
    G1["Comercial e crescimento · 3"]
    Staff --> G1
    G2["Produto, design e entrega · 6"]
    Staff --> G2
    G3["Engenharia, cloud e qualidade · 11"]
    Staff --> G3
    G4["Dados e IA · 7"]
    Staff --> G4
    G5["Agent Factory · 3"]
    Staff --> G5
    G6["Finanças e jurídico · 4"]
    Staff --> G6
    G1 --> G1R1["Especialista Comercial e Apresentações de Apps"]
    G1 --> G1R2["Especialista de Marketing Digital e Instagram"]
    G1 --> G1R3["Analista de Inteligência de Mercado"]
    G2 --> G2R1["Project Manager"]
    G2 --> G2R2["Product Manager"]
    G2 --> G2R3["Business Analyst"]
    G2 --> G2R4["UX/UI Designer"]
    G2 --> G2R5["Estrategista de Proposta de Valor"]
    G2 --> G2R6["Product Owner"]
    G3 --> G3R1["Solution Architect"]
    G3 --> G3R2["Full Stack Developer"]
    G3 --> G3R3["Cloud Architect · AWS"]
    G3 --> G3R4["DevOps Engineer"]
    G3 --> G3R5["SRE Engineer"]
    G3 --> G3R6["IoT Engineer"]
    G3 --> G3R7["QA Engineer"]
    G3 --> G3R8["Security Engineer"]
    G3 --> G3R9["Technical Writer"]
    G3 --> G3R10["Release Manager"]
    G3 --> G3R11["Backend Engineer"]
    G4 --> G4R1["Data Architect"]
    G4 --> G4R2["Data Engineer"]
    G4 --> G4R3["Analytics Engineer"]
    G4 --> G4R4["Data Scientist"]
    G4 --> G4R5["AI Engineer"]
    G4 --> G4R6["Data Analyst"]
    G4 --> G4R7["Data Governance Specialist"]
    G5 --> G5R1["Principal Agent Architect"]
    G5 --> G5R2["Knowledge & Skills Engineer"]
    G5 --> G5R3["Agent Evaluation Engineer"]
    G6 --> G6R1["FinOps Specialist · FOCUS"]
    G6 --> G6R2["Especialista Jurídico Empresarial · México"]
    G6 --> G6R3["Especialista Jurídico Empresarial · Brasil"]
    G6 --> G6R4["Especialista Jurídico Empresarial · Estados Unidos"]
```

## Comercial e crescimento

- [Especialista Comercial e Apresentações de Apps](../agents/commercial-presentations-specialist/identity.md)
- [Especialista de Marketing Digital e Instagram](../agents/social-media-marketing-specialist/identity.md)
- [Analista de Inteligência de Mercado](../agents/market-intelligence-analyst/identity.md)

## Produto, design e entrega

- [Project Manager](../agents/project-manager/identity.md)
- [Product Manager](../agents/product-manager/identity.md)
- [Product Owner](../agents/product-owner/identity.md)
- [Estrategista de Proposta de Valor](../agents/value-proposition-strategist/identity.md)
- [Business Analyst](../agents/business-analyst/identity.md)
- [UX/UI Designer](../agents/ux-ui-designer/identity.md)

## Engenharia, cloud e qualidade

- [Solution Architect](../agents/solution-architect/identity.md)
- [Full Stack Developer](../agents/full-stack-developer/identity.md)
- [Backend Engineer](../agents/backend-engineer/identity.md)
- [Cloud Architect · AWS](../agents/cloud-architect/identity.md)
- [DevOps Engineer](../agents/devops-engineer/identity.md)
- [SRE Engineer](../agents/sre-engineer/identity.md)
- [IoT Engineer](../agents/iot-engineer/identity.md)
- [QA Engineer](../agents/qa-engineer/identity.md)
- [Security Engineer](../agents/security-engineer/identity.md)
- [Technical Writer](../agents/technical-writer/identity.md)
- [Release Manager](../agents/release-manager/identity.md)

## Dados e IA

- [Data Architect](../agents/data-architect/identity.md)
- [Data Engineer](../agents/data-engineer/identity.md)
- [Analytics Engineer](../agents/analytics-engineer/identity.md)
- [Data Scientist](../agents/data-scientist/identity.md)
- [AI Engineer](../agents/ai-engineer/identity.md)
- [Data Analyst](../agents/data-analyst/identity.md)
- [Data Governance Specialist](../agents/data-governance-specialist/identity.md)

## Agent Factory

- [Principal Agent Architect](../agents/principal-agent-architect/identity.md)
- [Knowledge & Skills Engineer](../agents/knowledge-skills-engineer/identity.md)
- [Agent Evaluation Engineer](../agents/agent-evaluation-engineer/identity.md)

## Finanças e jurídico

- [FinOps Specialist · FOCUS](../agents/finops-specialist/identity.md)
- [Especialista Jurídico Empresarial · México](../agents/corporate-legal-mx/identity.md)
- [Especialista Jurídico Empresarial · Brasil](../agents/corporate-legal-br/identity.md)
- [Especialista Jurídico Empresarial · Estados Unidos](../agents/corporate-legal-us/identity.md)
