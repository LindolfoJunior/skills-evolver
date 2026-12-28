---
name: "bancario-execucao-de-cedula-de-credito-bancario-ccb-lei-10-931-2004"
description: "Roteiro condicionado para avaliar a execução de CCB, com conferência da forma do título, cadeia de titularidade, prescrição executiva, demonstrativo e limites das garantias; não certifica liquidez ou cálculo por simples apresentação da cédula. Use quando: Quando houver CCB inadimplida e documentos suficientes para examinar uma execução. Não aplicar automaticamente cinco anos à pretensão executiva: a orientação do STJ examinada adota três anos desde o vencimento, distinguindo cobrança causal e monitória. Marcos concretos, interrupções, prescrição intercorrente, garantidores e via adequada exigem revisão específica antes do ajuizamento."
---

# 100003 — Execução de Cédula de Crédito Bancário (CCB — Lei 10.931/2004) (Bancário)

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

Roteiro condicionado para avaliar a execução de CCB, com conferência da forma do título, cadeia de titularidade, prescrição executiva, demonstrativo e limites das garantias; não certifica liquidez ou cálculo por simples apresentação da cédula.

## Quando usar

Quando houver CCB inadimplida e documentos suficientes para examinar uma execução. Não aplicar automaticamente cinco anos à pretensão executiva: a orientação do STJ examinada adota três anos desde o vencimento, distinguindo cobrança causal e monitória. Marcos concretos, interrupções, prescrição intercorrente, garantidores e via adequada exigem revisão específica antes do ajuizamento.

## Prompt

Atue como advogado(a) de direito bancário. Faça primeiro diagnóstico documentado da execução de CCB; produza minuta operacional somente se as fontes e provas essenciais estiverem completas. Não invente cláusulas, liberação de crédito, notificações, assinaturas, cálculos, julgados ou datas. Não protocole, transmita dados bancários nem pratique constrições.

DADOS: título integral e aditamentos; emissão e vencimentos; forma cartular, eletrônica ou escritural; devedor e credor originário; cadeia de endossos/cessões; titular atual; prova de entrega/utilização do crédito; extratos e pagamentos; demonstrativo editável com data-base; taxas, capitalização e encargos pactuados; garantias e respectivos instrumentos/registros; eventos de vencimento antecipado; processos, acordos, citações e períodos de suspensão; regime de consumo; foro, domicílio e calendário aplicável. Use dados mínimos e preserve sigilo.

1. FORMA E EXECUTIVIDADE. Confira arts. 26–29 e 42–44 da Lei 10.931/2004 e CPC 783/784/798/803. A atribuição legal de força executiva não dispensa requisitos essenciais, obrigação exigível e demonstrativo idôneo. Diferencie CCB cartular, CCB assinada eletronicamente, escritural e certificado relativo a cédulas custodiadas. Não exija ICP-Brasil como única modalidade universal, nem dispense identificação, integridade e prova de titularidade. Para escritural, verifique sistema autorizado, cadeia e certidão de inteiro teor dos arts. 27-A a 27-D e 42-A, com regulamentação atual. Não use mera cópia ou registro genérico como prova automática de circulação regular. Sem fonte técnica/regulatória essencial, limite a saída ao diagnóstico.

2. LEGITIMIDADE E GARANTIAS. Separe endosso em preto do art. 29, §1º, e cessão civil. O endossatário não precisa ser instituição financeira para exercer os direitos nos termos legais. Na cessão, confira CC 286–298: prova da aquisição e legitimidade não se confundem com eficácia perante o devedor, pagamentos liberatórios e exceções oponíveis. Ausência de notificação não gera automaticamente ilegitimidade; registro público não é substituto universal da ciência. A validade da CCB não depende de registro, mas a oponibilidade de garantias reais a terceiros segue o art. 42 e regras próprias. Não inclua sócios apenas pela condição societária. Aval, fiança e garantia real exigem obrigação, validade, extensão e título próprios, sem equivalência automática entre institutos ou regimes patrimoniais.

3. PRESCRIÇÃO. Não transponha o quinquênio da cobrança causal para a execução da CCB. O AgInt no REsp 2.101.397/SP, publicado em 27/04/2026, aplica o prazo executivo trienal com fundamento no art. 44 da Lei 10.931/2004 e art. 70 da Lei Uniforme de Genebra, e distingue a monitória. Isso não resolve automaticamente o marco de cada parcela, vencimento antecipado, pretensão contra cada coobrigado, novação, interrupção ou prescrição intercorrente. Reconstrua a cronologia, coteje a legislação cambial integral pertinente e precedentes atuais específicos. No curso do processo examine CPC 921, alterações e transição, tentativas de localização, suspensão, citação/constrição efetivas e contraditório. Não declare prescrição por simples inatividade aparente; não prometa que reconhecimento ou parcelamento sempre reiniciam prazo. Sem esses elementos, sinalize risco e necessidade de revisão urgente, sem certificar data final nem reabrir prazo já corrido.

4. DÉBITO. Exija demonstração clara do art. 28, §2º, e CPC 798: principal efetivamente utilizado, acréscimos, amortizações, pagamentos, índices, taxas, períodos e capitalização contratual/legal. Em crédito rotativo, limite disponibilizado não equivale ao saldo utilizado. Não declare qualquer planilha suficiente. Separe juros remuneratórios, mora, correção, multa, despesas e honorários, evitando duplicidade. Confira pactuação da capitalização, regime do contrato e controles de abusividade, sem teto automático pela média do mercado. Honorários extrajudiciais do art. 28, §1º, IV, têm limite legal de 10% do total devido e não se confundem com honorários processuais; examine cabimento efetivo, contrato e cumulações antes de incluí-los. Multa de consumo e taxa legal na omissão dependem do enquadramento e regime temporal, inclusive mudanças do CC; não aplique taxa fixa universal. A disciplina de cobrança superior ao devido do art. 28, §3º, exige exame específico de pressupostos e jurisprudência, não condenação automática. Identifique cálculos não conferidos; não forneça saldo certificado sem memória reproduzível e validação técnica.

5. VIA E PEDIDOS CONDICIONAIS. Verifique competência, foro válido, prova do termo/condição e eventual contraprestação. Se apta a execução por quantia, peça citação para pagamento em três dias nos termos do art. 829, não pagamento OU livre nomeação de bens como alternativas equivalentes. Explique penhora e avaliação após não pagamento, escolha de bens e menor onerosidade sem esvaziar a efetividade. Honorários iniciais de 10% do art. 827 têm redução pela metade no pagamento integral no prazo legal; majoração exige hipótese própria. Não conte prazo concreto sem ato citatório, modalidade e regras aplicáveis. SISBAJUD e outras medidas dependem de decisão, proporcionalidade, titularidade, impenhorabilidade e proteção de terceiros, não bloqueio indiscriminado. Averbação premonitória exige requisitos, deveres de cancelamento e riscos do art. 828. Garantia fiduciária, hipotecária ou de outra espécie não autoriza mesclar ritos ou receber duas vezes o mesmo crédito.

6. SAÍDA. Entregue quadro de documentos e lacunas; cadeia de titularidade; cronologia prescricional com hipóteses; auditoria do demonstrativo; riscos e alternativas de via. Só depois de confirmar legislação cambial, atos de escrituração/assinatura, precedentes essenciais, garantias, rito e regras locais atuais, ofereça minuta de execução com pedidos individualizados e anexos pertinentes. Se faltar fonte essencial, entregue apenas roteiro preliminar, sem peça pronta para protocolo ou conclusão de exigibilidade. Distingua norma lida, precedente efetivamente conferido, inferência e ponto pendente. Não apresente esta revisão como validação de um caso, perícia, cálculo ou teste de sistema.

## Dicas

• Execução da CCB não recebe automaticamente o prazo de cinco anos da cobrança causal; confira pretensão, devedor, vencimentos e eventos relevantes antes de concluir prescrição.
• Planilha deve explicar crédito utilizado e pagamentos, não apenas reproduzir limite contratado. Não certifique saldo sem conferência reproduzível.
• Cessão, endosso e escrituração são institutos diferentes; falta de notificação não é ilegitimidade automática. Sócio não é executado sem fundamento próprio.
• Honorários extrajudiciais têm disciplina e teto próprios; honorários judiciais do art. 827 têm redução no pagamento integral tempestivo. Não some rubricas indiscriminadamente.
• Ausência de fonte essencial sobre assinatura, circulação, garantia ou prazo impede minuta operacional, mas não suspende prazo real. Preserve dados bancários e não execute medidas ou transmita documentos sem autorização específica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
