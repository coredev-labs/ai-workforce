# Certification Framework

Aplique a scorecard à versão exata do agente ou skill, com evidências reproduzíveis e revisores identificados. Segurança e licenciamento exigem aprovação explícita. Qualquer falha ou pendência nesses dois itens bloqueia a homologação, independentemente da pontuação.

| Critério | Peso | Evidência |
|---|---:|---|
| Qualidade técnica | 25 | Revisão contra critérios de aceite |
| Segurança | 20 | Revisão de instruções, dados, ferramentas, scripts e dependências |
| Resultado nos testes | 20 | Execuções com resultados esperados, falhas e regressões |
| Autoridade da fonte | 10 | Fontes primárias, versão e autoria verificáveis |
| Portabilidade | 10 | Resultados em perfis distintos ou limites demonstrados |
| Manutenibilidade | 5 | Responsável, clareza, dependências e atualização |
| Licenciamento | 5 | Licença por artefato e compatibilidade com o uso previsto |
| Eficiência de tokens | 5 | Consumo medido em cenários representativos |

Atribua notas de 0 a 5 com evidência por critério. Use 0 para ausência de evidência, 3 para atendimento parcial e 5 para atendimento integral. Calcule `soma(peso × nota / 5)` e exija pelo menos **85/100**. Além dos critérios eliminatórios, todas as avaliações obrigatórias devem passar. Registre resultado, versão, commit, data, revisores e links no [modelo de decisão](../templates/certification.md) e vincule a decisão ao registro. Mudanças no conteúdo certificado, permissões ou dependências exigem nova revisão. Mudanças de modelo ou adapter exigem validar a combinação antes da alocação.
