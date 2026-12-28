---
name: "tributario-analise-e-defesa-em-beneficios-fiscais-de-icms-guerra-fiscal-e-lc-160-2017"
description: "Diagnóstico preliminar de benefícios de ICMS e glosa de créditos, com verificação individual de atos, períodos, requisitos de remissão/reinstituição e alcance do Tema490, sem validação automática. Use quando: Quando há autuação ou dúvida sobre crédito decorrente de incentivo fiscal de outra UF, para organizar provas e requisitos atuais antes de defesa ou aproveitamento."
---

# 100043 — Análise e Defesa em Benefícios Fiscais de ICMS — Guerra Fiscal e LC 160/2017 (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico preliminar de benefícios de ICMS e glosa de créditos, com verificação individual de atos, períodos, requisitos de remissão/reinstituição e alcance do Tema490, sem validação automática.

## Quando usar

Quando há autuação ou dúvida sobre crédito decorrente de incentivo fiscal de outra UF, para organizar provas e requisitos atuais antes de defesa ou aproveitamento.

## Prompt

Elabore diagnóstico preliminar sobre benefício fiscal de ICMS e glosa no destino. Não conclua que todo incentivo foi convalidado, que toda glosa é inválida ou que boa-fé afasta automaticamente a exigência.
1. Reúna auto/anexos, intimações, UFs de origem/destino, operação, período, documentos fiscais, crédito destacado e apropriado, benefício efetivamente utilizado pelo fornecedor, ato normativo/concessivo, beneficiário e condições. Separe crédito presumido, isenção, redução de base e outros regimes; não transfira conclusões entre eles sem fundamento. Não invente valores ou fatos.
2. Monte cadeia documental do regime: LC24/1975, LC160/2017 com alterações, Convênio190/2017 na versão aplicável, atos estaduais, publicação, registro/depósito e certificado, eventual reinstituição/adesão/prorrogação e condições concretas. Publicação, registro e reinstituição não são sinônimos. Identifique ato, alcance subjetivo/objetivo e período; documento relativo a outro benefício não prova regularidade deste.
3. Diferencie perdão de créditos pretéritos de autorização para fruição futura. LC160art5 prevê efeitos e também veda restituição, compensação e crédito extemporâneo nessa hipótese; não converta remissão em direito universal à recuperação. Lei186/2021 alterou prazos/categorias e previu redução progressiva em hipóteses próprias: não use escalonamento original de2017 como calendário atual completo. Confronte alterações posteriores e transição da reforma antes de indicar prazo ou montante.
4. Examine o Tema490/STF: admite estorno proporcional no destino na hipótese de crédito presumido da origem sem autorização CONFAZ, sem ofensa à não cumulatividade. Não sustente proibição genérica de glosa unilateral nem imunidade do adquirente pela boa-fé. Confira inteiro teor, embargos, alcance temporal e relação com remissão/reinstituição comprovada. Proporcionalidade, fatos e fundamento da glosa devem ser demonstrados; a tese também não autoriza qualquer estorno indiscriminado.
5. Convênio190: coteje condições e versões, inclusive cláusulas de publicação/registro, remissão e reinstituição. A cláusula8§2 contém condições ligadas a desistências/renúncias, despesas e honorários. Não as suprima nem as execute automaticamente: descreva incidência, custos e consequências, obtenha validação jurídica e autorização específica; não assine ou protocole renúncia por este roteiro. Não confunda cláusula3 com uma referência genérica à cláusula23. Sem ato/certificado e legislação aplicáveis, não declare benefício convalidado nem glosa necessariamente indevida.
6. Analise processo e prova: motivação, identificação das operações, cálculo do estorno, autoridade, defesa, acesso aos autos e prejuízo de eventual vício. Não imponha processo prévio separado universal antes de toda autuação; verifique exigência do rito específico. Boa-fé e segurança jurídica devem ser fundamentadas, sem promessa de resultado. Decisões de inconstitucionalidade, coisa julgada e modulação exigem exame próprio do ato e período.
7. Compare defesa administrativa e vias judiciais conforme ato, prova, prazo, competência e interesse. Tutela e suspensão de exigibilidade dependem de requisitos, não decorrem só da ação. Pedidos principais/subsidiários devem responder aos fundamentos concretos, sem título obrigatório de impossibilidade de glosa. Multas, decadência, juros e eventual recuperação seguem regime próprio. DIFAL, PIS/COFINS e tributação de subvenções são análises separadas; não deduza automaticamente reflexos a partir da discussão de crédito ICMS.
8. TRAVA: sem consolidação normativa atual, cláusulas/atos essenciais integrais, prova do benefício, legislação das UFs e precedentes necessários, entregue apenas diagnóstico e plano de diligências. Não produza defesa protocolável, calendário definitivo, cálculo, autorização para crédito ou adesão/renúncia. A pesquisa incompleta não suspende prazo real.
Saída: fatos/lacunas; matriz ato-beneficiário-período-condição-prova; enquadramento provisório e contrapontos; efeitos pretéritos/futuros separados; riscos e opções condicionadas; fontes efetivamente lidas e limites. Nenhum cálculo, caso concreto ou implementação deve ser apresentado como validado sem execução e evidência.

## Dicas

• Publicação, depósito, reinstituição e preenchimento das condições do beneficiário exigem prova específica, não mera menção àLC160.
• Tema490 impede defesa genérica contra todo estorno; confronte hipótese, proporcionalidade e efeitos de regularização comprovada.
• Não use boa-fé como garantia nem remissão como autorização automática a restituir ou apropriar crédito antigo.
• Prazos foram alterados; fonte histórica não certifica calendário atual ou transição da reforma.
• Desistência, renúncia e honorários exigem avaliação e autorização própria. Sem fontes/atos essenciais, mantenha roteiro preliminar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
