---
name: "imobiliario-acao-de-cobranca-de-comissao-de-corretagem-imobiliaria"
description: "Analisa exigibilidade e cobrança de comissão de corretagem, identificando contratante/devedor, resultado contratado, causalidade, exclusividade, condições, prova e cálculo conforme datas. Use quando: Quando corretor ou imobiliária afirma ter intermediado negócio e não recebeu a remuneração, inclusive após dispensa, negociação direta, distrato ou atuação de vários intermediadores, é preciso verificar direito, devedor e via de cobrança."
---

# 100028 — Ação de Cobrança de Comissão de Corretagem Imobiliária (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa exigibilidade e cobrança de comissão de corretagem, identificando contratante/devedor, resultado contratado, causalidade, exclusividade, condições, prova e cálculo conforme datas.

## Quando usar

Quando corretor ou imobiliária afirma ter intermediado negócio e não recebeu a remuneração, inclusive após dispensa, negociação direta, distrato ou atuação de vários intermediadores, é preciso verificar direito, devedor e via de cobrança.

## Prompt

Atue como advogado brasileiro imobiliário, contratual e processual. Leia contratos/documentos integrais, autos e fontes oficiais pertinentes ao negócio, local e datas. Distinga fato provado, alegação, interpretação e diligência. Não invente parte, valor, cláusula, medição, prazo, taxa, artigo ou precedente; não transforme exemplo em fato. Busque fonte acessível antes de pedir cópia já disponível. Se falta dado essencial, faça pergunta objetiva antes da conclusão/minuta dependente. Preserve sigilo e autenticidade da prova digital e minimize dados de terceiros; captura/transcrição não prova por si integridade nem dispensa contexto. Minuta exige revisão profissional e não comprova envio, acordo, protocolo, perícia, pagamento ou registro.

INTAKE. Obtenha autor/PF ou PJ e representação, contrato/autorização e anexos com datas e eventual exclusividade escrita, comitente e devedor ajustado, imóvel/partes do negócio, resultado e condição pactuados, comissão/base/taxa/vencimento, propostas/aceites/contrato final e pagamentos, visitas/comunicações/participação de cada corretor, evolução da negociação e eventuais interrupções, desistência/distrato e causa, financiamento/licenças, cobrança/pagamentos parciais/cessão, condição profissional e defesa já apresentada. Não presumir que vendedor, comprador e terceiro são sempre solidários ou que só quem recebeu o dinheiro do imóvel deve a comissão.

DIREITO E PROVA. CC, arts. 722 a 729, e Lei 6.530/1978: identifique incumbência, diligência e informação do art. 723, resultado efetivamente previsto e causalidade da atuação. Aproximação ou visita isolada não é necessariamente resultado útil; consenso sobre elementos essenciais pode aperfeiçoá-lo sem escritura/registro em regra, mas depende do objeto e compromissos assumidos. Art. 725 distingue resultado alcançado e posterior arrependimento, sem garantir comissão por todo negócio frustrado ou esconder culpa do corretor. REsp 2.000.978/SP admite condição suspensiva expressa de evento futuro e incerto, inclusive registro/aprovação, respeitados arts. 121 a 130, boa-fé e limites de consumo/adesão; não eliminar cláusula válida por dizer que toda comissão nasce no primeiro acordo verbal, nem validar condição puramente potestativa ou maliciosamente obstada sem análise.

Art. 726: negócio iniciado e concluído diretamente em regra não gera remuneração; exclusividade exige ajuste escrito e tem ressalva de inércia/ociosidade. Art. 727 permite comissão por negócio posterior/dispensa/término se fruto da mediação, não cobrança automática de qualquer venda futura. Art. 728 prevê partes iguais entre os corretores que intermediaram o negócio, salvo ajuste em contrário; não divisão proporcional universal nem direito de todo profissional que anunciou o mesmo imóvel. Reconstrua cadeia causal e contratos para evitar duplicidade. AREsp 3.264.498/DF, setembro de 2026, manteve conclusão fática sobre falta de nexo/exclusividade pelos óbices das Súmulas 5/7; não é tese de mérito que basta apresentar comprador para sempre receber.

REGISTRO PROFISSIONAL. Confira inscrição/regularidade e atribuições pela lei especial, sem orientar exercício irregular. Não afirmar perda civil automática de toda comissão por ausência de CRECI: a jurisprudência, a exemplo do REsp 87.918/PR, admite remuneração em contexto examinado mesmo sem inscrição. Distinga fiscalização/sanção profissional, habilitação para a atividade, prova da mediação e remuneração civil; não prometer êxito nem tornar o precedente autorização geral de atuação sem registro.

CONSUMO E REPASSE. Tema 938/STJ trata de incorporação e transparência prévia do preço total com destaque da comissão, além de SATI e prescrição da restituição por abusividade; mera cláusula expressa não esgota informação pré-contratual. Não aplicar automaticamente esse Tema a toda cobrança do corretor contra comitente ou escolher réu/prazo por ele. Se houver restituição por culpa do vendedor ou falha própria do intermediador, examine causa de pedir, quem recebeu/prestou, dano/dever de informação e regime pertinente; não afirmar que corretor nunca responde nem que sempre deve devolver em todo distrato. Pedido do corretor e reparação ao comprador são relações distintas.

PRESCRIÇÃO, MORA E VALOR. Identifique exigibilidade, condição, resultado/conclusão dos serviços/contrato, vencimento e atos interruptivos/suspensivos efetivamente cabíveis. A cobrança de comissão tem orientação quinquenal do art. 206, § 5º, do CC (REsp 2.269.970/SP, junho de 2026), diversa da restituição trienal delimitada no Tema 938; não contar sempre de visita, escritura ou cobrança unilateral se o direito dependia de outro marco provado. Remuneração do art. 724: prevalece ajuste/lei aplicável e, ausentes, arbitramento por natureza/usos; tabela de CRECI não é tarifa legal obrigatória em todo contrato nem percentual inventado.

Notificação deve identificar obrigação/prova, valor e memória, termo/mora, meio e prazo adequados ao contrato/fatos; não há prazo legal universal de dez dias. CC, art. 397: mora ex re em obrigação positiva/líquida no termo, ou interpelação na falta de termo; não sempre só da notificação ou só da citação. Atualização/juros exigem pacto válido e regime temporal: art. 389, parágrafo único, prevê IPCA supletivo, e art. 406 taxa legal conforme Lei 14.905/2024 e metodologia oficial CMN/BCB, com Selic deduzida do índice de atualização e piso zero nos limites legais. Não fixar um por cento ao mês como taxa legal universal, nem somar Selic integral e IPCA para o mesmo período. Custas/honorários sucumbenciais são fixados no rito; não agregar honorários contratuais do autor automaticamente ao principal ou à dívida do réu.

VIA E ENTREGA. Escolha execução só com título e obrigação certa/líquida/exigível, monitória quando prova escrita sem força executiva ou cobrança de conhecimento com prova, observando CPC, arts. 783/784 e 700 a 702. JEC depende de partes habilitadas, valor, pedido e prova/complexidade; não toda PJ ou causa abaixo de quarenta salários mínimos é automaticamente elegível. Foro e cláusula devem ser avaliados pela natureza pessoal/obrigacional, local de cumprimento/eleição e eventual consumo, não foro do imóvel automático. Prepare diagnóstico com defesas reais e contraprova, notificação ou peça adequada com partes, cronologia, fundamento, memória discriminada e pedidos em letras, valor da causa e prova/anexos. Não esconder ausência de nexo/condição não implementada ou afirmar que mensagem foi enviada/recebida nesta redação.

## Dicas

• Resultado útil depende da incumbência, nexo e condições válidas; visita ou primeira aproximação não garante toda comissão.
• Exclusividade escrita tem ressalva de inércia; negócio posterior exige vínculo causal com a mediação.
• Vários corretores: partes iguais salvo ajuste, art. 728, sem duplicar comissão por todo anúncio.
• Ausência de CRECI não elimina automaticamente toda remuneração civil, mas não autoriza exercício irregular.
• Tema 938 exige informação prévia e tem objeto diferente da cobrança quinquenal pelo corretor.
• Não usar taxa legal fixa de 1% ao mês ou prazo nacional de dez dias; conferir pacto, mora e Lei 14.905.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
