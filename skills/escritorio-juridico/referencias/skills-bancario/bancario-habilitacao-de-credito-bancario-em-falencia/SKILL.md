---
name: "bancario-habilitacao-de-credito-bancario-em-falencia"
description: "Roteiro condicionado de verificação e apresentação de crédito bancário na falência, distinguindo habilitação, impugnação, restituição e extraconcursalidade, com exame de classe, garantia, juros e fase processual. Use quando: Quando titular comprovado de crédito precisar avaliar inclusão, retificação ou posição patrimonial na falência, ou questionar crédito de terceiro com fundamentos documentados. A via depende da fase, da natureza do direito e da legislação temporal, não apenas de o credor ser banco."
---

# 100007 — Habilitação de Crédito Bancário em Falência (Bancário)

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

Roteiro condicionado de verificação e apresentação de crédito bancário na falência, distinguindo habilitação, impugnação, restituição e extraconcursalidade, com exame de classe, garantia, juros e fase processual.

## Quando usar

Quando titular comprovado de crédito precisar avaliar inclusão, retificação ou posição patrimonial na falência, ou questionar crédito de terceiro com fundamentos documentados. A via depende da fase, da natureza do direito e da legislação temporal, não apenas de o credor ser banco.

## Prompt

Atue como advogado(a) de direito falimentar. Faça diagnóstico antes de oferecer peça. Não invente crédito, cessão, garantia, registro, datas, simulação, pagamentos, cálculo ou precedentes. Não protocole, denuncie terceiro, renuncie a garantia ou transmita documentos bancários.

DADOS: processo e devedor; sentença falimentar e sua publicação; pedido, termo legal e decisões; editais e relações; administrador judicial; homologação do quadro; rateios e reservas; contratos/títulos e cadeia de titularidade; fatos geradores, vencimentos e pagamentos; garantias, constituição, registros e prenotações; bem, posse, arrecadação, venda e valores; memória por rubrica/data-base; origem de eventual crédito pós-RJ ou pós-falência; crédito de terceiro questionado e prova da objeção. Minimize dados pessoais e preserve sigilo.

1. VIA E FASE. Diferencie apresentação administrativa de habilitação/divergência ao administrador judicial no art. 7º, §1º, e impugnação judicial do art. 8º à relação do §2º. Confirme o edital legal e o marco real: quinze dias e dez dias têm fatos iniciais e destinatários distintos. A impugnação pode versar sobre ausência, legitimidade, valor ou classificação, com documentos e rito próprios. Retardatárias do art. 10 seguem regime diverso antes/depois da homologação do quadro; na falência podem perder rateios já realizados, gerar custas e exclusão de acessórios no intervalo legal. Examine reserva, direitos de voto e efeitos específicos sem prometer recebimento. Art. 10, §10: pedido de habilitação ou reserva em até três anos da data de publicação da sentença que decretar a falência, sob pena de decadência; confira transição, decisões e jurisprudência aplicáveis. Art. 189 prevê dias corridos, mas marco e calendário concreto exigem documentos e regime temporal. Sem fonte essencial não certifique data final; pesquisa não suspende prazo real.

2. CRÉDITO E TITULARIDADE. Demonstre origem, valor, exigibilidade no contexto falimentar, pagamentos, cadeia e poderes. Cessão, endosso e validade do título não se confundem com eficácia da cessão perante o devedor; CC 286–298 exige análise específica. Falta de notificação não invalida automaticamente aquisição ou crédito. Art. 83, §5º, preserva natureza e classificação do crédito cedido, sem criar preferência por ser o cessionário banco. CCB, cheque, mútuo e outras espécies demandam requisitos próprios, sem executividade universal pela etiqueta. Não some cobranças paralelas ou valores já recebidos de garantidores.

3. DATA-BASE E JUROS. Art. 9º, II, toma a decretação da falência como data-base da atualização para habilitação, distinta da publicação usada no art. 10, §10. Discrimine principal, remuneração, mora, correção, multas, despesas e pagamentos. Art. 124 não afirma extinção universal de juros posteriores: contra a massa, sua exigibilidade é condicionada à suficiência do ativo apurado para pagar credores subordinados. O parágrafo único excepciona juros de debêntures e créditos com garantia real, pelos quais responde exclusivamente o produto dos bens da garantia. Observe também art. 83, IX, e ordem legal, sem criar cobrança prioritária genérica. Não confunda juros, correção e multa nem inclua rubricas sem contrato, lei e memória. Cláusulas penais e art. 83, §3º, requerem exame da hipótese. Sem fontes temporais e memória reproduzível, não declare saldo validado.

4. CLASSIFICAÇÃO E PRECEDÊNCIA. Separe restituição, créditos extraconcursais do art. 84 e concurso do art. 83; não trate todos como classes intercambiáveis. Hipoteca e penhor exigem constituição válida e oponibilidade; garantia real tem limite do bem conforme art. 83, II e §1º, inclusive produto efetivamente arrecadado ou avaliação individual na alienação em bloco, e saldo descoberto na hipótese legal. Multas e juros posteriores têm posições distintas, sem agregação automática ao quirografário. Art. 83, VIII, b, não subordina todo crédito de sócio, administrador ou coligada pelo vínculo: confira ausência de vínculo empregatício, condições estritamente comutativas e práticas de mercado, além de outras hipóteses legais/contratuais. Não acuse simulação ou preferência indevida sem prova. Privilégios especial/geral e créditos cedidos seguem §§5º–6º; confirme regime temporal da Lei 14.112/2020 antes de aplicar alterações ao processo. Crédito surgido na RJ, financiamento e restituição em dinheiro podem envolver subclasses próprias do art. 84; não prometa preferência sem enquadramento integral.

5. REGISTRO E INEFICÁCIA. Não formule regra universal de registro antes do pedido de falência, nem equipare registro imobiliário, veículo, recebíveis e outras garantias. Confira legislação específica, constituição, publicidade e cronologia. Art. 129, VII, trata de registros/averbações após a decretação e ressalva prenotação anterior; art. 129, III, trata de garantia no termo legal para dívida anterior. São hipóteses diferentes, a examinar com demais normas de ineficácia/revogação e provas. Não declare todo registro prévio suficiente ou todo registro posterior ao pedido inválido. Se garantia essencial não estiver documentalmente constituída/oponível, indique a controvérsia e alternativas sem prometer classe ou restituição.

6. PROPRIEDADE FIDUCIÁRIA E RESTITUIÇÃO. Não inclua automaticamente propriedade fiduciária na classe II nem declare que basta a cláusula para retirar bem. Art. 85 pressupõe propriedade e bem arrecadado ou em poder do devedor na decretação; identifique coisa, cadeia, garantia e eventual arrecadação indevida. A restituição em dinheiro do art. 86 tem hipóteses e bases próprias: valor de avaliação se a coisa deixou de existir ou preço da venda, atualizados, conforme a situação legal. Não prometa entrega imediata ou pagamento fora de toda ordem: confira arts. 84, I-C, 87–93 e 149, contraditório, sentença, caução antes do trânsito, disponibilidade, insuficiência e rateio, além de despesas de conservação. Distinga restituição física, monetária, eventual saldo creditório e impugnações. Regime de recebíveis fiduciários, mistura de valores, adiantamento cambial ou alienação já realizada exige fontes e prova próprias. Ausência de cabimento restitutório pode demandar outra via, não conversão automática em pedido vencedor.

7. PEÇA E SAÍDA. Entregue mapa da fase/destinatário, cronologia, fonte do crédito, titularidade, garantia, valor por rubrica, classe e controvérsias. Se houver documentação e fontes suficientes, prepare a peça específica com anexos do art. 9º ou do rito correspondente, pedidos individualizados de inclusão, retificação, reserva, reclassificação ou restituição, sem cumulações incompatíveis ou duplicidade. Impugnação de terceiros deve indicar fato, documento e efeito jurídico, não acusação genérica. Antes de minuta protocolável, confira legislação temporal, precedentes essenciais, decisões, editais, ato de registro, regras eletrônicas e cálculo. Se faltar fonte ou prova essencial, entregue somente roteiro preliminar e diligências urgentes, sem prazo ou prioridade certificados. Não afirme auditoria integral da falência, caso, perícia, cálculo ou teste de sistema.

## Dicas

• Habilitação, divergência, impugnação e restituição têm destinatários e pressupostos diferentes. Leia edital e fase antes de escolher a via.
• Três anos do art. 10, §10, contam da publicação da sentença falimentar; atualização do art. 9º usa a decretação. Confira transição e fatos antes de concluir decadência.
• Art. 124 contém condição e exceção para juros, não extinção universal; art. 83, IX, também deve ser considerado.
• Sócio ou coligada não significa subordinação automática. Registro anterior ao pedido não é regra universal de oponibilidade; examine art. 129 e legislação específica.
• Restituição fiduciária exige prova e procedimento, não retirada automática ou promessa de pagamento imediato. Sem fontes essenciais, diagnóstico apenas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
