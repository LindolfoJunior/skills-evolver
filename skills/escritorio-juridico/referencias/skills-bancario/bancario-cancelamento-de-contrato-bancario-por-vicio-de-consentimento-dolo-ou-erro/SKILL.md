---
name: "bancario-cancelamento-de-contrato-bancario-por-vicio-de-consentimento-dolo-ou-erro"
description: "Análise de vício de consentimento e de deveres de informação ou adequação na contratação de produto financeiro, distinguindo anulação, revisão e reparação com respectivos requisitos e prazos. Use quando: Quando houver indícios documentados de erro substancial, dolo ou oferta inadequada, considerando produto, risco informado, perfil e finalidade, sem presumir ilicitude apenas por perda de investimento."
---

# 100023 — Cancelamento de Contrato Bancário por Vício de Consentimento (Dolo ou Erro) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de vício de consentimento e de deveres de informação ou adequação na contratação de produto financeiro, distinguindo anulação, revisão e reparação com respectivos requisitos e prazos.

## Quando usar

Quando houver indícios documentados de erro substancial, dolo ou oferta inadequada, considerando produto, risco informado, perfil e finalidade, sem presumir ilicitude apenas por perda de investimento.

## Prompt

Atue como advogado(a) de contratos e serviços financeiros. Examine contratação, informação e prova antes de propor anulação. Não invente promessa, dolo, perfil, garantia, perda, gravação ou norma. Não opere resgate, denúncia regulatória ou renegociação por conta própria.

DADOS: partes, produto e regime; data e documentos da oferta/adesão, perfil e atualizações; informação fornecida sobre liquidez, custos, risco e perdas; comunicações e gravações existentes, ordens e alertas; ato de vontade e alegado erro/dolo; valores aplicados, recebidos e perdidos, rendimentos e resgates; momento de ciência e providências. Diferencie investimento, depósito, seguro/previdência, derivativo e crédito, sem submeter todos ao mesmo regulador ou regra.

1. QUALIFICAÇÃO E PRAZO. Confronte CC, arts. 138–150 e 171–182, separando erro substancial e requisitos, dolo determinante, dolo acidental, omissão relevante, confirmação e outros regimes de invalidade. Ocultar risco não prova automaticamente intenção determinante; perda de mercado ou expectativa frustrada não basta para anular. Examine art. 178 e termo inicial da decadência da pretensão anulatória, sem confundir com prescrição de reparação ou revisão. Não aplique prazo trienal universal a toda responsabilidade contratual/consumerista. Registre datas, atos e fontes antes de certificar prazo; pesquisa não suspende prazo real.

2. INFORMAÇÃO E ADEQUAÇÃO. Identifique as normas do produto, agente e época. Resolução CVM 30/2021 e alterações disciplinam suitability no seu âmbito: perfil, objetivos, situação financeira, conhecimento e adequação devem ser confrontados com prova, inclusive exceções, alertas e declarações aplicáveis. Não transforme perfil incompatível em nulidade automática de todo investimento ou garantia de rentabilidade. Não atribua dever geral de suitability a Resolução BCB 101/2021 sem conferir seu objeto. CDC depende da relação e sujeitos, não do mero uso de banco. Inversão do ônus e responsabilidade exigem os pressupostos próprios.

3. PROVA E CONSEQUÊNCIAS. Solicite preservação e exibição proporcional dos registros pela base correta; Resolução CMN 4.658/2018 não deve ser citada como regra genérica de guarda de toda gravação comercial por cinco anos. Verifique norma aplicável ao canal, produto e período, e não invente arquivo inexistente. Diferencie recomposição por invalidade, perdas comprovadas, rendimentos ou vantagens já recebidas e mera perda esperada. Anulação não gera restituição unilateral de todo principal somada a todo prejuízo sem acerto recíproco. Dano moral não é automático. Medida regulatória tem finalidade própria, não deve ser usada como pressão para acordo nem executada sem autorização.

4. SAÍDA. Entregue cronologia, matriz oferta/risco/perfil/prova/vício, alternativas e riscos. Se apto, redija inicial com tese principal e subsidiárias juridicamente compatíveis, sujeitos, competência, pedidos e valor da causa fundamentados. Tutela exige prova, urgência e alcance adequado, sem suspender débitos ou restrições de liquidez por rotina. Sem fato ou fonte essencial, análise preliminar e diligências urgentes, sem contrato ou peça final presumida. Declare fontes efetivamente verificadas e não prometa recuperar perda de mercado.

## Dicas

• Perda financeira não prova dolo ou erro substancial. Confronte o que foi oferecido, compreendido e documentado com o risco do produto.
• Suitability tem âmbito, exceções e deveres próprios; não significa garantia de rentabilidade ou nulidade automática.
• Decadência da anulação e prescrição de reparação são distintas. Não aplique três anos a toda indenização contratual.
• Não cite regra de segurança cibernética como dever universal de guardar gravações comerciais; confira canal, produto e norma de retenção.
• Restituição e perdas devem ser conciliadas com rendimentos e valores recebidos, sem duplicidade ou pressão regulatória.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
