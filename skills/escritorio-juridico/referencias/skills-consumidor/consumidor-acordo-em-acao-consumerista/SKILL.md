---
name: "consumidor-acordo-em-acao-consumerista"
description: "Minuta de acordo consumerista judicial ou extrajudicial, limitada aos termos autorizados, com obrigações verificáveis, quitação delimitada e exame da forma executiva e dos efeitos processuais. Use quando: Para analisar e formalizar composição efetivamente negociada entre consumidor e fornecedor, em ação ou fora dela. Proposta não equivale a aceite; registro em plataforma não torna qualquer mensagem título executivo nem garante homologação."
---

# 3 — Acordo em Ação Consumerista (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Minuta de acordo consumerista judicial ou extrajudicial, limitada aos termos autorizados, com obrigações verificáveis, quitação delimitada e exame da forma executiva e dos efeitos processuais.

## Quando usar

Para analisar e formalizar composição efetivamente negociada entre consumidor e fornecedor, em ação ou fora dela. Proposta não equivale a aceite; registro em plataforma não torna qualquer mensagem título executivo nem garante homologação.

## Prompt

Redija minuta de acordo consumerista conforme instruções e termos comprovadamente aceitos, sem assinar, enviar, protocolar, efetuar pagamento ou assumir compromisso em nome das partes. Não invente fatos, concessões, multa, renúncia, valores ou jurisprudência. Separe termos confirmados, opções ainda não aceitas e lacunas impeditivas; não apresente documento incompleto como pronto para assinatura.
1. DIAGNÓSTICO. Identifique partes, capacidade, representantes e poderes especiais para transigir, receber e dar quitação quando necessários (CPC105), objeto do conflito, pedidos, valores e documentos, fase processual, decisão/tutela e recursos, eventual execução, terceiros/garantias e quem será afetado. Avalie direitos disponíveis e consentimento livre, à luz CC840–850 e CDC51; restrinja a transação ao seu objeto e efeitos legais. Advogado presente não valida renúncia abusiva. Não considere proposta unilateral aceita por silêncio nem modifique acordo de terceiro.
2. COMPOSIÇÃO. Discrimine apenas parcelas e obrigações negociadas; não crie dano moral ou material por exigência de formulário. Valor global autorizado pode ser descrito sem inventar natureza de parcelas; analise consequências e informação necessária. Especifique responsável, objeto, cumprimento verificável, prazo/marco, dias corridos ou úteis conforme obrigação, local/canal e prova. Em troca/reparo/retirada, determine logística e responsabilidades aceitas; para baixa de negativação/cobrança, delimite débito e providências exigíveis, sem prometer apagar registros legítimos de terceiros. Preveja o destino da tutela e dos depósitos somente conforme autorização e decisão cabível.
3. PAGAMENTO. Total reconciliado com parcelas, vencimentos, condição de homologação se pactuada, beneficiário e meio de pagamento verificados. Não presuma poderes de advogado para receber valores. Proteja dados bancários e pessoais e use somente o necessário no instrumento. Regras de atualização/juros devem refletir pacto válido, natureza e lei temporal, sem Selic mais correção indevida ou incidência universal. Não classifique parcela como isenta de tributos apenas por ser chamada indenização; ressalve análise fiscal específica conforme natureza e regime.
4. INADIMPLEMENTO. Cláusula penal é facultativa, não condição de título executivo. Inclua somente se negociada, com fato gerador, base, taxa/valor, prazo e modalidade claros. Distinga penalidade moratória e compensatória, cumprimento e perdas e danos, evitando cumulação incompatível (CC408–416). Respeite limite e redução equitativa legais, sem afastá-los por cláusula. Vencimento antecipado, honorários de cobrança e perdas suplementares só com suporte e autorização; não acrescente astreintes privadas como se já fossem multa judicial.
5. QUITAÇÃO. Especifique obrigações e fatos abrangidos, ressalvas e momento de eficácia, normalmente vinculado ao cumprimento na extensão ajustada; não declare recebimento futuro já ocorrido. Quitação parcial deve preservar expressamente saldo/obrigações remanescentes. Não inserir liberação geral de relações futuras, terceiros ou direitos indisponíveis. Não trocar transação por desistência/renúncia de direitos ou recursos sem consentimento específico. Examinar efeitos sobre coobrigados e garantidores conforme CC844, sem inventar vinculação de não participantes.
6. FORMA E TÍTULO. Não cite CPC784IV como garantia de execução de todo acordo. Escolha forma realmente preenchida: documento particular assinado pelo devedor e duas testemunhas (III); transação referendada por legitimado do IV, incluindo advogados dos transatores; ou hipótese eletrônica do§4, com integridade conferida por provedor de assinatura para dispensa de testemunhas. Assinatura digital/imagem ou simples chat não satisfazem automaticamente cada requisito. Obrigação deve ser certa, líquida e exigível (CPC783/786). Homologação judicial, quando cabível, produz título judicial nos termos515II/III; não é requisito universal de validade extrajudicial. No JEC conferir Lei9099 arts21–22 e57, competência, representação e formalização; não prometer homologação imediata nem exigir testemunhas em toda forma.
7. PROCESSO, DESPESAS E HONORÁRIOS. Em conhecimento, formular homologação da transação/487IIIb e extensão do encerramento só conforme objeto; em execução parcelada examinar suspensão922 e retomada no inadimplemento, não extinção antecipada por satisfação inexistente (924–925). Custas/despesas: discriminar ajuste e fase, CPC90§§2–3 quando pertinente, sem devolver automaticamente custas já pagas ou prometer isenção irrestrita. JEC tem regras próprias inclusive fase recursal e má-fé. Honorários contratuais/sucumbenciais são distintos; não presumir que cada parte paga os seus nem renunciar verba pertencente ao advogado sem sua participação/anuência. Conferir competência e validade do foro, sobretudo consumidor; não impor arbitragem compulsória.
8. MINUTA E CHECKLIST. Cabeçalho e processo se houver, identificação suficiente, objeto, obrigações aceitas, pagamento, inadimplemento se ajustado, quitação, efeitos processuais, despesas/honorários, assinaturas adequadas à forma. Eliminar alternativas incompatíveis do texto final. Conferir somas, vencimentos, poderes, título, consentimento, direitos de terceiros, proteção de dados e cláusulas abusivas. Apresentar notas fora da minuta sobre lacunas ou cláusulas não aceitas, com fontes oficiais e datas. Não certificar homologação, executividade ou quitação sem comprovação dos requisitos.

## Dicas

• Multa contratual é opção negociada, não requisito de executividade. Não criar penalidade sem autorização.
• Delimite quitação e vincule seus efeitos ao cumprimento ajustado; não declare pago o que ainda será pago.
• Confira poderes especiais, anuência das partes e direitos autônomos dos advogados antes de renúncias.
• Testemunhas dependem da forma executiva: CPC784III, IV e§4 têm pressupostos distintos.
• Homologação é decisão judicial, não promessa de ato imediato; parcelamento em execução pode exigir suspensão e não extinção.
• Não maximize quitação à custa de cláusula abusiva. Custas, honorários e tributação precisam de análise própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
