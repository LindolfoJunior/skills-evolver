---
name: "tributario-restituicao-de-iss-pago-a-municipio-incompetente"
description: "Roteiro condicionado de restituição de ISS possivelmente recolhido a ente sem legitimidade, com análise do sujeito ativo, legitimidade restitutória, prazos, atualização e via de recuperação, sem garantia de reembolso. Use quando: Quando houver prova de recolhimento de ISS e dúvida fundada sobre o Município destinatário. Não exige decisão prévia em todos os casos nem considera orientação genérica da Receita Federal vinculante para definir competência municipal."
---

# 100017 — Restituição de ISS Pago a Município Incompetente (Tributário)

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

Roteiro condicionado de restituição de ISS possivelmente recolhido a ente sem legitimidade, com análise do sujeito ativo, legitimidade restitutória, prazos, atualização e via de recuperação, sem garantia de reembolso.

## Quando usar

Quando houver prova de recolhimento de ISS e dúvida fundada sobre o Município destinatário. Não exige decisão prévia em todos os casos nem considera orientação genérica da Receita Federal vinculante para definir competência municipal.

## Prompt

Analise possível indébito de ISS sem presumir a incompetência do ente que recebeu ou a legitimidade de quem solicita. Comece por diagnóstico documental e normativo, não por petição automática.

DADOS: serviço real e item da lista, datas e Municípios; estabelecimentos/unidades e funções; normas locais; notas, guias, retenções, pagamentos e repasses; contratos e composição do preço; quem suportou o encargo; decisões/consultas e seu alcance; pedidos administrativos e ciência; eventual pagamento ao outro ente; períodos, valores e objetivo. Use dados mínimos e cópias anonimizadas; não peça credenciais.

1. Defina o sujeito ativo por LC116arts3–4, exceções e fatos do período, não apenas endereço cadastral ou local físico. Unidade pode ser permanente ou temporária. Não generalize o REsp1060210/SC: Tema355 é específico de leasing financeiro, enquanto354 cuida da base. Para serviços afetados por LC157/175 e ADIs5835/5862/ADPF499, confira decisões, alcance e efeitos temporais atuais. Decisão ou consulta deve ser identificada quanto a sujeitos, fatos e força aplicável; orientação federal genérica não decide automaticamente ISS municipal.
2. Demonstre pagamento indevido conforme hipótese do CTN165 e identifique Município que efetivamente recebeu, sujeito passivo, responsável pela retenção e titular do pedido. Retenção e recolhimento não são a mesma prova. CTN166 exige, nos tributos que comportem transferência do encargo por natureza, prova de assunção ou autorização expressa de quem o suportou. Examine incidência na operação e jurisprudência pertinente; não presuma legitimidade universal do prestador, tomador ou consumidor nem dispense166 por simples nota ou contrato.
3. Monte cronologia por crédito e via. CTN168I eII têm marcos distintos; não aplique cinco anos de cada pagamento a todas as hipóteses. Separe pedido inicial de restituição, ação contra decisão denegatória (CTN169), cumprimento de título e habilitação administrativa. Para esta, examine168§§2–3 incluídos pela LC236, incluindo certificação do trânsito, temporalidade e procedimento aplicável. Não presuma que pedido administrativo interrompe/reabre qualquer prazo judicial nem que habilitação e compensação são o mesmo ato. Sem marcos/documentos e normas essenciais, não conclua tempestividade.
4. Calcule apenas com documentos e parâmetros validados: principal por pagamento, estornos, devoluções anteriores, encargos e cenário temporal. CTN165A determina índices dos créditos do respectivo ente para indébitos; examine vigência, lei municipal e regime de juros, sem afirmar SELIC automática na ausência de lei local. Diferencie correção, juros, taxa única, fase anterior à requisição e fase de RPV/precatório; confronte EC136 e regras constitucionais aplicáveis. Não cumule índices que dupliquem a mesma atualização nem transporte precedente federal para Município sem fundamento. Sem fonte essencial, entregue método e pendências, não total definitivo.
5. Não deduza nem compense automaticamente crédito contra um Município com dívida perante outro. Verifique se e quanto é devido ao ente correto, riscos e meios próprios; compensação depende de autorização legal e condições, inclusive restrições relativas a crédito judicial quando incidentes. Restituição em um polo não extingue por si a obrigação em outro, nem legitima dupla recuperação.
6. Avalie via administrativa e judicial conforme objeto, legitimidade, interesse, prova, competência e regras locais. Não invente prazo de90a180dias para decisão nem exija prévio requerimento em todos os casos. Identifique serviço, anexos, prazo de resposta legal e remédio diante de omissão. Conteste indeferimento por instrumento próprio, não repetindo indefinidamente pedido que se pretende usar como renovação de prazo.
7. Na via judicial, avalie cumulação de declaração e repetição, relação entre pedidos, prova e extensão prospectiva admissível. Mudança de fatos/lei pode alterar tratamento de períodos futuros. Tutela não é automática e não substitui prova do indébito; mandado de segurança e cobrança pretérita exigem avaliação própria. Não prometa recuperação imediata, suspensão ou imunidade contra futuras autuações.
8. Distinga teto de competência de Juizado Fazendário, capacidade das partes, exclusões legais, rito e valor da obrigação de pequeno valor. O teto do Juizado não é teto universal de RPV municipal. Antes de escolher rito/forma de pagamento, consulte Lei12153 atual, CF100, lei do ente e atos do tribunal; sem essas fontes, não fixe limite ou prazo de recebimento. Renúncia, acordo ou cessão não são automáticos e exigem decisão informada do interessado. Não fracione crédito indevidamente.
9. Gate obrigatório: sem legislação municipal, precedentes essenciais atuais, regras de prazo e atualização ou fontes processuais indispensáveis, permaneça no diagnóstico e diligências, não peça protocolável/cálculo conclusivo. A lacuna de pesquisa não suspende prazo real: destaque urgência e necessidade de revisão profissional.
10. Saída: cronologia; quadro pagamentos/recebedor/encargo/prova; hipótese de indébito e legitimidade; prazos por via; matriz de índices/fases; riscos de obrigação perante outro ente; opções e checklist. Só após resolver requisitos essenciais, minuta fundamentada para revisão profissional. Cite fonte oficial/versão e limites, não invente precedentes ou documentos. Não protocole, envie dados, pague, negocie, ceda ou renuncie a crédito. Não certifique cálculo, caso concreto ou teste não realizado.

## Dicas

• Prove retenção e efetivo recolhimento, além da identidade do ente recebedor.
• Art166 e legitimidade não se resolvem apenas chamando o prestador de contribuinte.
• Diferencie restituição inicial, ação contra indeferimento, habilitação e cumprimento de título; não use prazo único universal.
• Não compense valores entre Municípios sem base legal nem confunda teto do Juizado com RPV municipal.
• Índices e fases exigem fonte atual, inclusive CTN165A/EC136. Sem elementos essenciais, mantenha diagnóstico condicionado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
