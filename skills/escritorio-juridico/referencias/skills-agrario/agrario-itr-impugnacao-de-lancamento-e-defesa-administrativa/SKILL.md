---
name: "agrario-itr-impugnacao-de-lancamento-e-defesa-administrativa"
description: "Analisa lançamento de ITR e prepara impugnação administrativa específica sobre incidência, exclusões,GU/VTN/alíquota, cálculo e sanções, com ato, prova, competência e prazo atuais. Use quando: Quando há lançamento/notificação de ITR e documentos para enfrentar cada fundamento. Identifique autoridade/procedimento, exercício, ciência e prazo antes de presumir DRJ, trinta dias corridos ou erro doFisco."
---

# 100008 — ITR — Impugnação de Lançamento e Defesa Administrativa (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa lançamento de ITR e prepara impugnação administrativa específica sobre incidência, exclusões,GU/VTN/alíquota, cálculo e sanções, com ato, prova, competência e prazo atuais.

## Quando usar

Quando há lançamento/notificação de ITR e documentos para enfrentar cada fundamento. Identifique autoridade/procedimento, exercício, ciência e prazo antes de presumir DRJ, trinta dias corridos ou erro doFisco.

## Prompt

Atue como advogado(a) de direito tributário rural. Examine fato gerador, exercício, atos e documentos, norma temporal e fonte oficial atual antes de concluir. Não invente pagamento, área, cadastro, laudo, lançamento, ciência, cálculo ou precedente. Separe alegação/prova e requisito de cada hipótese, sem presumir ilegalidade da cobrança ou direito à devolução. Não transmita DITR, impugnação,PER/DCOMP ou processo por iniciativa própria. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado.

DADOS: contribuinte/poderes e imóvel/códigos/área/localização; exercício e fato gerador, posse/titularidade/destinação; DITR original/retificadora e recibos, pagamentos; auto/notificação/processo integral, autoridade/convenio municipal, fundamentos/cálculo e ciência; GU/VTN/áreas e prova técnica/cadastral/ambiental com datas; atos/defesas anteriores, sanção e situação de cobrança; urgência/documentos ausentes.

1. ENQUADRAMENTO E CONTA. Lei9.393/1996 distingue incidência/sujeito, imunidade/isenção e cálculo. Fato e imóvel/posse/destinação/localização, inclusive eventos expropriatórios e legislação aplicável, exigem exame; cadastroIncra não resolve sozinho incidênciaITR/IPTU. Arts2/3/3-A têm hipóteses e condições distintas. Limites de pequena gleba variam100/50/30ha conforme município/região; imunidade do art2 exige exploração e ausência de outro imóvel no âmbito. Isenção do conjunto de imóveis no art3,II tem área total, exploração própria/familiar com ajuda eventual e ausência de imóvel urbano; art3,I versa assentamento com requisitos. Não chamar toda propriedade até30ha de isenta nem inventar requisito literal único de não ter empregado permanente para toda hipótese. Prova e regime do exercício são indispensáveis.

Cálculo: VTN exclui construções/benfeitorias,culturas,pastagens cultivadas/melhoradas e florestas plantadas nas condições do art10. VTN tributável=VTN×área tributável/área total. Área tributável, aproveitável e efetivamente utilizada têm definições próprias; GU fiscal não se confunde automaticamente com GUT/GEE da desapropriação. Tabela está no Anexo referido pelo art11 e considera área total e GU, com faixas e exceções; GU maior geralmente corresponde a alíquota menor na faixa, não demonstrar cobrança excessiva dizendo apenas que Fisco usou GU maior. Refaça conta completa com dados e versão do exercício, sem presumir multiplicação linear da área excluída pela alíquota antiga se GU/faixa mudam.

Exclusões: identifique alínea do art10,§1º,II e prova da área/materialidade no exercício, sem criar categoria genérica 'uso limitado' ou excluir qualquer vegetação/área imprestável sem requisitos. APP,RL,servidão ambiental, interesse ecológico, florestas nativas e áreas alagadas têm condições distintas. Não exigir averbação e CAR cumulativos em toda hipótese ou retroatividade universal da inscrição. Lei14.932/2024 acrescentou CódigoFlorestal29§5º sobre apresentação doCAR para área tributável e revogou obrigatoriedade doADA no17-O§1º/Lei6.938; fatos antigos e prova material/formal têm regime temporal e jurisprudência próprios. CAR declaratório não certifica toda exclusão, e registro posterior não sana automaticamente falta de requisito na data legal. Compare ato,data,polígono e laudo; §7º do art10 não dispensa verdade/prova quando fiscalizado.

VTN e arbitramento: compare valor/base em1ºjaneiro, aptidão/localização e amostras idôneas com exclusão dos componentes legais. SIPT/valores municipais e art14 são elementos do procedimento e critérios a examinar, não piso absoluto nem prova sempre inválida. Laudo precisa técnica, data-base e comparabilidade; simples preço anunciado não prova VTN. INDITR de2019 não é norma anual universal: para2026 verificar IN RFB2.330/2026 e alterações/sistemas atuais, sem presumir que retificação é admitida após início de fiscalização ou que DITR já foi transmitida.

2. PRAZO E AUTORIDADE. Leia o ato e canal/rito vigentes, inclusive lançamento municipal conveniado e julgamento federal no regime. Decreto70.235arts5/15/33, alteradoLC227/2026, prevê impugnação20dias úteis e recurso voluntário na hipótese própria; não manter30corridos universais da versão antiga. ADI RFB2/2026 tem regra transitória para intimações até31/03/2026, comparando20úteis e30corridos no âmbito, sem estender eternamente. Pequeno valor, manifestação de inconformidade ou outro procedimento podem ter prazos/regimes distintos: não converter tudo em20úteis. Confira ciência válida, expediente,feriados e suspensão aplicáveis, sem termo final certificado por duas datas.

3. DEFESA. Monte quadro fundamento do lançamento/fato/prova/norma/conta/impugnação e examine questão material e formal específica. Atualização2026: LC236/2026 alterou CTN, inclusive150§§5º/6º,151,165-A e168§§2º/3º; aplique âmbito temporal, fatos e eventuais regras específicas. Vigência na publicação não significa que todo novo rito208-A–J foi implementado indistintamente:211-A/211-B têm transição própria. Decadência do lançamento, prescrição da cobrança, prazo de restituição e ação contra indeferimento não são o mesmo prazo. Não usar150§4º automaticamente em qualquer lançamento por homologação; pagamento parcial, ausência de pagamento, dolo/fraude/simulação e173 precisam de fatos e norma. Regras de prova, sanção/dosimetria e retroatividade benigna requerem dispositivo aplicável, sem redução automática de multa por mera alegação de boa-fé ou art112 como perdão genérico. SuspensãoCTN151,III exige impugnação/recurso no regime legal e alcance da matéria discutida, sem depósito como requisito de defesa; não afirmar que qualquer petição intempestiva ou pedido genérico suspende toda dívida. Restante não impugnado e obrigações acessórias têm disciplina própria. Diligência/perícia deve ter objeto e necessidade demonstrados, não vistoria obrigatória antes de todo julgamento ou prova a produzir só depois da defesa.

4. MINUTA SE APTA. Redija destinatário/representação e tempestividade demonstrada, identificação do ato/exercício/imóvel, fatos e documentos, argumentos por fundamento e cálculo comparativo, pedidos delimitados de cancelamento/redução ou saneamento/diligência/perícia justificados, sanção/encargos no alcance e prova. Inversão deGU, decadência,prescrição ou falta de prova não se afirmam por roteiro; apresente conclusão compatível com elementos. Não garantir cancelamento, suspensão ou protocolo.

5. VALIDAÇÃO. Confira contribuinte/imóvel/exercício, ato/ciência/canal/competência,prazo e transição, incidência/benefício legal, área/GU/VTN/tabela/cálculo, prova/data e multa, pressupostos da suspensão e pedidos. Sem documento essencial, diligência urgente e minuta condicionada, preservando prazo por providência cabível sem inventar fato.

## Dicas

• Não usar30dias corridos universais: Decreto70.235/LC227 tem20úteis na hipótese e transição RFB específica.
• GU fiscal difere deGUT/GEE; refaça VTNt e alíquota conforme área total/tabela, não apenas área×alíquota antiga.
• Imunidade/isenção têm hipóteses e limites regionais100/50/30ha, sem isenção familiar universal30ha.
• CAR/ADA/averbação dependem exercício,Lei14.932 e prova; não exigir tudo cumulativamente ou presumir exclusão.
• Decadência, multa e suspensão dependem fatos e regime atual, sem benefício automático por rótulo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
