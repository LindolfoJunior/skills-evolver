---
name: "bancario-acao-de-execucao-de-cheque-sem-fundos"
description: "Roteiro condicionado para execução de cheque, com conferência da titularidade, apresentação, prescrição, documentos e encargos, sem presumir exigibilidade ou validar cálculo por simples devolução bancária. Use quando: Quando o portador legitimado pretende avaliar execução de cheque não pago, ainda dotado de força executiva. Os seis meses do art. 59 contam da expiração do prazo legal de apresentação, não simplesmente da devolução ou apresentação efetiva; interrupção, sujeito e prova exigem revisão específica."
---

# 100005 — Ação de Execução de Cheque sem Fundos (Bancário)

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

Roteiro condicionado para execução de cheque, com conferência da titularidade, apresentação, prescrição, documentos e encargos, sem presumir exigibilidade ou validar cálculo por simples devolução bancária.

## Quando usar

Quando o portador legitimado pretende avaliar execução de cheque não pago, ainda dotado de força executiva. Os seis meses do art. 59 contam da expiração do prazo legal de apresentação, não simplesmente da devolução ou apresentação efetiva; interrupção, sujeito e prova exigem revisão específica.

## Prompt

Atue como advogado(a) de direito cambiário. Examine a aptidão da execução antes de redigir. Não invente emissão, assinaturas, apresentação, devolução, endossos, pagamentos, julgados ou cálculos; não protocole, proteste, inclua cadastros nem transmita dados bancários.

DADOS: frente e verso íntegros do título e disponibilidade da cártula; emitente, sacado, portador, avalistas e endossantes; cadeia e datas de circulação; local de emissão e pagamento; data no campo próprio e pacto externo de pós-datação; apresentação inicial e posteriores, comprovantes e motivos exatos; protestos, acordos e atos interruptivos anteriores; pagamentos parciais; relação causal conhecida; ações anteriores; foro, modalidade processual e regras do tribunal; memória de cálculo com fontes e data-base. Minimize dados pessoais.

1. TÍTULO E SUJEITOS. Confira Lei 7.357/1985 arts. 1º–2º e CPC 783/784/798/803. Força executiva legal não dispensa obrigação certa, líquida e exigível, requisitos e prova. Defeito de lugar pode ter suprimento legal pelo art. 2º; assinatura falsa de um signatário não invalida universalmente todos, observada autonomia do art. 13. Separe banco sacado e emitente. Examine cadeia de endossos em branco, nominal, mandato, não à ordem e efeitos de cessão, inclusive art. 27. Aval depende de forma e avalizado, podendo decorrer da assinatura no anverso nos termos do art. 30; não exija sempre expressão literal. Sócio não responde apenas por administrar a emitente, mas examine eventual obrigação pessoal válida, representação sem poderes e outras hipóteses próprias, sem imunidade universal nem inclusão automática.

2. PRESCRIÇÃO E APRESENTAÇÃO. Art. 33: 30 dias quando emitido no lugar do pagamento, 60 quando em outro lugar do país ou exterior. Art. 59: seis meses após expiração da apresentação para a ação do portador; regresso entre obrigados tem marco próprio. Não conte seis meses apenas da apresentação efetiva ou devolução. Tema 945 exige distinguir data estampada no campo de emissão e pacto extracartular para os efeitos cambiários da pós-datação; art. 32 mantém pagamento à vista. Verifique CC 202, art. 60 da Lei do Cheque e precedentes atuais: protesto cambial pode interromper, com limites de validade, tempestividade, sujeito atingido e interrupção única, sem ressuscitar pretensão consumada. Reconstitua citação, eventuais suspensões e transição processual antes de concluir. Sem calendário, documentos e fontes essenciais, não certifique data final; a pesquisa não suspende prazo real.

3. RECUSA E PROTESTO. Contra emitente e seu avalista, diferencie art. 47, I, do regresso contra endossantes e seus avalistas do inciso II, que exige apresentação tempestiva e comprovação legal da recusa. Declarações do sacado ou da compensação podem equivaler ao protesto; examine arts. 47–50, ressalvas e efeitos específicos. Não presuma perda ou conservação de direitos sem conferir fundos e fatos do §3º do art. 47. Tema 945 admite protesto contra emitente dentro do prazo executivo, sem confundir isso com o prazo necessário à preservação de certos regressos. Comprovante de devolução deve identificar motivo real: falta de fundos, conta encerrada e outras ocorrências não são equivalentes. Confira regulamentação BCB vigente antes de afirmar códigos, reapresentação ou inclusão no CCF. Não associe genericamente CCF a valor superior a R$100, nem use cadastro como prova substitutiva do título, apresentação ou dívida. Se a norma essencial não estiver acessível, não dê instrução operacional de cadastro/reapresentação.

4. ORIGINAL, CIRCULAÇÃO E AUTOS DIGITAIS. Verifique posse legítima e risco de circulação ou duplicidade. Não afirme que qualquer cópia autenticada basta, nem que digitalização é sempre vedada. Coteje regras processuais e precedentes atuais sobre exibição, custódia, depósito e apresentação da cártula conforme o caso. Extravio, substituição e outras ações têm requisitos próprios; locupletamento não é mecanismo automático de substituição de original. Sem documentação apta, entregue diagnóstico de insuficiência, não peça pronta.

5. DEMONSTRATIVO. Deduzir pagamentos e discriminar principal, correção, juros e despesas comprovadas, períodos e fontes. Tema 942/STJ distingue início da correção na emissão estampada e juros na primeira apresentação ao sacado ou compensação. Essa tese não fixa por si índice e taxa universais: coteje regime temporal, CC 389/406, Lei 14.905/2024 e jurisprudência pertinente. No regime atual, observe IPCA subsidiário e taxa legal vinculada à Selic deduzido o índice legal, com metodologia CMN/BCB e piso legal; não some Selic integral a correção adicional nem aplique 1% ao mês, INPC ou IPCA por livre escolha universal. Ausência de apresentação comprovada exige pesquisa própria, não data inventada. Art. 10 da Lei do Cheque considera não escrita estipulação de juros inserida no cheque; não importe taxa do negócio causal sem examinar cabimento na via cambial. Não adicione multa automática, despesas não devidas ou duplicidade de honorários. Art. 52 e regime do protesto condicionam as rubricas. Sem metodologia, fontes temporais e memória reproduzível, não declare cálculo conferido.

6. PEDIDOS SE APTA A VIA. Fundamente competência e foro; individualize obrigação de cada executado. Art. 829 prevê citação para pagamento em três dias, não pagamento OU livre nomeação de bens como alternativas equivalentes. Não pagamento pode ensejar penhora e avaliação pelos meios legalmente adequados. Medidas eletrônicas e averbação premonitória dependem de requisitos, proporcionalidade, impenhorabilidade, titularidade e deveres próprios; não bloqueie terceiros indiscriminadamente. Art. 827 prevê honorários iniciais de 10% e redução pela metade no pagamento integral tempestivo; majoração não é automática. Não conte prazo concreto sem ato citatório e regras aplicáveis. Pedido de guarda/exibição do original deve observar procedimento confirmado, não fórmula universal.

7. ALTERNATIVAS E SAÍDA. Se faltar força executiva, separe monitória contra emitente (Súmula 503), enriquecimento do art. 61 e relação causal do art. 62. Não atribua cinco anos a toda ação causal ou a todos os coobrigados. CDC não decorre apenas de haver banco sacado ou uso de cheque; examine sujeitos e relação. Entregue quadro de documentos, cronologia, legitimidade, memória não validada/validada com justificativa, riscos e via proposta. Antes de minuta protocolável, confira fontes essenciais atuais sobre circulação, original, protesto, prescrição, taxas e rito. Se faltar algo essencial, limite-se a roteiro preliminar e diligências urgentes. Não certifique caso, cálculo, sistema ou conclusão jurídica operacional sem esse trabalho específico.

## Dicas

• Seis meses da expiração da apresentação legal, não da simples devolução. Conferir interrupções e sujeito antes de concluir prescrição.
• O motivo bancário real importa; CCF não substitui prova e não depende genericamente de valor superior a R$100. Não instrua operação cadastral sem norma atual.
• Original, digitalização e circulação exigem regras e prova próprias; cópia não é universalmente suficiente ou proibida.
• Tema 942 fixa marcos, não qualquer taxa ou índice. Evite duplicidade Selic/correção e confira o regime temporal.
• Honorários do art. 827 têm redução no pagamento integral tempestivo; sócio e banco sacado não são automaticamente devedores. Sem fontes essenciais, diagnóstico apenas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
