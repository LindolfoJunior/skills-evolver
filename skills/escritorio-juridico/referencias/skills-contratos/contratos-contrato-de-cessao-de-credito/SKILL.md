---
name: "contratos-contrato-de-cessao-de-credito"
description: "Prepara cessão civil de crédito com identificação do objeto, preço ou finalidade, acessórios, responsabilidade e eficácia perante devedor e terceiros, distinguindo regimes especiais e cessão fiduciária. Use quando: Quando crédito transferível será cedido onerosa ou gratuitamente, integral ou parcialmente, e é necessário verificar titularidade, restrições, documentação, riscos e requisitos de eficácia."
---

# 100028 — Contrato de Cessão de Crédito (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara cessão civil de crédito com identificação do objeto, preço ou finalidade, acessórios, responsabilidade e eficácia perante devedor e terceiros, distinguindo regimes especiais e cessão fiduciária.

## Quando usar

Quando crédito transferível será cedido onerosa ou gratuitamente, integral ou parcialmente, e é necessário verificar titularidade, restrições, documentação, riscos e requisitos de eficácia.

## Prompt

Atue como advogado brasileiro de contratos e obrigações. Leia instrumentos e versões, anexos, títulos, pagamentos, garantias, comunicações e autos integrais, além de fontes oficiais atuais do regime/local/datas. Confirme cliente/papel e objetivo, partes/poderes/anuências, titularidade, origem, natureza, valor/base, vencimentos, encargos, prova de execução, garantias/ônus e terceiros, litígio, cessão/penhora e eventual recuperação/falência. Diferencie fato provado, alegação, hipótese, opção e diligência. Não invente dados, artigo, precedente, assinatura, consentimento, pagamento ou ciência. Busque documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes de conclusão/minuta dependente. Redação exige revisão e não comprova assinatura, envio, registro, protocolo, pagamento ou efeito externo.

ENQUADRAMENTO. Distinga modificação/confissão, novação, cessão de crédito ou posição contratual, pagamento/sub-rogação, assunção de dívida, transação, quitação e compensação, sem usar nomenclatura para presumir efeitos. Validade, eficácia perante parte/terceiro e força executiva são questões distintas. CC, arts. 104/107/108/112/113/187/265/421 a 425, conforme hipótese: paridade não irrestrita, solidariedade não presumida e lei especial/consumo/adesão não afastados por rótulo empresarial. Não afirmar incidência de IOF, ITCMD, ITBI, IR ou ausência de tributo só por nome do instrumento; identifique fato, sujeitos, base e regime para análise fiscal própria antes de conclusão dependente.

ENCARGOS E FORMALIDADES QUANDO PERTINENTES. Confira taxas/índices pactuados válidos, lei e regime temporal; CC, arts. 389/406, Lei 14.905/2024 e Tema 1368/STJ não autorizam um por cento mensal ou doze por cento anual automático no período anterior à lei, nem Selic integral somada a correção no mesmo período. Art. 3º da Lei 14.905 tem hipóteses específicas de afastamento do Decreto 22.626/1933, inclusive obrigações entre PJs, sem validar todo encargo, capitalização ou cláusula por liberdade irrestrita. Diferencie juros remuneratórios/moratórios, base e período, encargos especiais e metodologia oficial. Multas: CC, arts. 408 a 416, teto/redução e suplemento com convenção/prova; dois por cento não é teto universal entre particulares, mas há regime consumerista pertinente do CDC, art. 52, § 1º, e outros limites especiais. Não inventar taxa ou duplicar pena, juros e reparação do mesmo dano.

CPC, arts. 783/784: obrigação certa, líquida e exigível e hipótese documental efetiva, não força executiva pela declaração das partes. Documento particular do inciso III exige devedor e duas testemunhas; também há documento público do II, transação referendada do IV e outros títulos próprios. § 4º admite modalidade legal de assinatura eletrônica e dispensa testemunhas quando integridade é conferida por provedor de assinatura; PDF/nome digitado não prova tudo isso. Reconhecimento de firma ou RTD não é requisito universal de executividade/validade; averbação/registro e forma de garantias seguem regime próprio, inclusive CC, arts. 288/289, LRP, arts. 129/130 e leis especiais. Foro conforme CPC, art. 63 atual, e convenção válida; não cidade aleatória. Não enviar, protestar, registrar, levantar garantia ou alterar autos nesta redação.

DADOS E REGIME. Identifique cedente/cessionário/poderes, devedor e crédito, origem/documentos, valor/saldo/juros e parcelas, vencimento/condição, defesas/litígios, titularidade/cessões anteriores e penhora, acessórios/garantias, preço e finalidade (alienação, dação, garantia), pagamento e ciência. Crédito não precisa ser sempre líquido/vencido para cessão, mas objeto determinável e transferibilidade exigem exame. Não tratar como cessão apenas de crédito transferência da posição contratual ou assunção de deveres que exigem disciplina/anuências próprias.

REGRAS CIVIS. CC, art. 286: natureza, lei e convenção podem impedir cessão, com limite da oponibilidade da cláusula proibitiva ao cessionário de boa-fé se não constar do instrumento. Art. 287 leva acessórios salvo disposição contrária. Arts. 288/289 e LRP, arts. 129/130: forma/eficácia perante terceiros e registro/averbação próprios, não só recomendação para créditos de alto valor. Arts. 290/292: ciência do devedor pode decorrer de notificação ou declaração escrita, sem ser requisito universal de validade entre cedente e cessionário; pagamento anterior ao conhecimento e múltiplas cessões têm regras próprias. Art. 294 preserva exceções oponíveis e art. 298 limita transferência de crédito penhorado com ciência do cedente. Não produzir cobrança duplicada nem exigir anuência do devedor como regra geral do negócio civil, ressalvado regime concreto.

RESPONSABILIDADE E PARCIALIDADE. Art. 295: cessão onerosa implica responsabilidade pela existência do crédito no momento da cessão; na gratuita, se houve má-fé, não garantia universal de existência/liquidez/certeza em todas as modalidades. Art. 296 não presume responsabilidade por solvência; se convencionada, conferir extensão e art. 297 (recebido/juros/despesas). Não presumir subsidiariedade, solidariedade ou promessa ilimitada só pela expressão pro solvendo. Crédito contestado não é automaticamente inexistente: descreva controvérsia e garantias efetivas, sem omitir risco. Na cessão parcial, delimite frações/acessórios, administração, recebimento, custos e conflitos/prioridades segundo regime; art. 292 não estabelece rateio pro rata de cessão parcial, e sub-rogação parcial tem outra regra do art. 351.

TIPOS ESPECIAIS E MINUTA. Título de crédito/endosso e cessão civil têm requisitos/efeitos distintos; não dizer que todo título só se transfere por endosso, sem verificar espécie e circulação. Cessão fiduciária, recebível financeiro, precatório, direito litigioso ou verba alimentar exige fonte atual específica antes de conclusão dependente; chamar o contrato fiduciário não constitui sozinho garantia sob regime especial. CC, art. 1.707, requer cuidado com natureza alimentar e âmbito concreto. Redija partes/objeto e documentos, modalidade/preço/finalidade, transferência/acessórios, declarações verídicas e responsabilidade pactuada, entrega/cobrança e comunicações, condições de registro/baixa quando cabíveis, proteção de dados e foro. Entregue minuta e notificação separada com destinatário/objeto/forma e roteiro de prova; não afirmar ciência, registro, existência ou solvência por declaração das partes.

## Dicas

• Ciência do devedor e eficácia perante terceiros são planos próprios; cessão não exige sempre seu consentimento.
• Art. 295 distingue onerosa e gratuita de má-fé; não garante liquidez/certeza universalmente.
• Solvência não é presumida; pro solvendo exige definir extensão e limites, sem regresso ilimitado automático.
• Art. 292 não regula rateio de cessão parcial.
• Endosso, cessão civil e fiduciária dependem do regime; o nome do instrumento não constitui toda garantia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
