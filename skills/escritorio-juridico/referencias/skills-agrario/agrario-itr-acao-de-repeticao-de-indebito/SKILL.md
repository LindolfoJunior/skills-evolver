---
name: "agrario-itr-acao-de-repeticao-de-indebito"
description: "Analisa restituição de ITR efetivamente pago a maior com causa/prova por exercício, conta completa, prazo por pagamento e via adequada, distinguindo repetição de ação contra indeferimento administrativo. Use quando: Quando há pagamentos e indício documentado de indébito. Verifique quem pagou, causa legal, valores/datas, atos administrativos e eventual recuperação anterior antes de prometer restituição ou mandar compensar."
---

# 100009 — ITR — Ação de Repetição de Indébito (Agrário)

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

Analisa restituição de ITR efetivamente pago a maior com causa/prova por exercício, conta completa, prazo por pagamento e via adequada, distinguindo repetição de ação contra indeferimento administrativo.

## Quando usar

Quando há pagamentos e indício documentado de indébito. Verifique quem pagou, causa legal, valores/datas, atos administrativos e eventual recuperação anterior antes de prometer restituição ou mandar compensar.

## Prompt

Atue como advogado(a) de direito tributário rural. Examine fato gerador, exercício, atos e documentos, norma temporal e fonte oficial atual antes de concluir. Não invente pagamento, área, cadastro, laudo, lançamento, ciência, cálculo ou precedente. Separe alegação/prova e requisito de cada hipótese, sem presumir ilegalidade da cobrança ou direito à devolução. Não transmita DITR, impugnação,PER/DCOMP ou processo por iniciativa própria. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado.

DADOS: contribuinte/legitimidade/poderes e imóvel; exercícios e incidência/benefício alegado; DITRs/retificadoras/recibos, DARFs e datas/valores de cada pagamento/quota; áreas/GU/VTN e prova temporal; pedidos administrativos/decisões/ciência e recursos, ações/trânsito/habilitação; restituições/compensações/parcelamentos jáefetuados; cálculo e documentos faltantes.

1. INDÉBITO. CTN165–170-A e norma especial exigem pagamento indevido/maior ou outra hipótese legal, não mera divergência cadastral. Lei9.393/1996 distingue incidência/sujeito, imunidade/isenção e cálculo. Fato e imóvel/posse/destinação/localização, inclusive eventos expropriatórios e legislação aplicável, exigem exame; cadastroIncra não resolve sozinho incidênciaITR/IPTU. Arts2/3/3-A têm hipóteses e condições distintas. Limites de pequena gleba variam100/50/30ha conforme município/região; imunidade do art2 exige exploração e ausência de outro imóvel no âmbito. Isenção do conjunto de imóveis no art3,II tem área total, exploração própria/familiar com ajuda eventual e ausência de imóvel urbano; art3,I versa assentamento com requisitos. Não chamar toda propriedade até30ha de isenta nem inventar requisito literal único de não ter empregado permanente para toda hipótese. Prova e regime do exercício são indispensáveis.

Cálculo: VTN exclui construções/benfeitorias,culturas,pastagens cultivadas/melhoradas e florestas plantadas nas condições do art10. VTN tributável=VTN×área tributável/área total. Área tributável, aproveitável e efetivamente utilizada têm definições próprias; GU fiscal não se confunde automaticamente com GUT/GEE da desapropriação. Tabela está no Anexo referido pelo art11 e considera área total e GU, com faixas e exceções; GU maior geralmente corresponde a alíquota menor na faixa, não demonstrar cobrança excessiva dizendo apenas que Fisco usou GU maior. Refaça conta completa com dados e versão do exercício, sem presumir multiplicação linear da área excluída pela alíquota antiga se GU/faixa mudam.

Exclusões: identifique alínea do art10,§1º,II e prova da área/materialidade no exercício, sem criar categoria genérica 'uso limitado' ou excluir qualquer vegetação/área imprestável sem requisitos. APP,RL,servidão ambiental, interesse ecológico, florestas nativas e áreas alagadas têm condições distintas. Não exigir averbação e CAR cumulativos em toda hipótese ou retroatividade universal da inscrição. Lei14.932/2024 acrescentou CódigoFlorestal29§5º sobre apresentação doCAR para área tributável e revogou obrigatoriedade doADA no17-O§1º/Lei6.938; fatos antigos e prova material/formal têm regime temporal e jurisprudência próprios. CAR declaratório não certifica toda exclusão, e registro posterior não sana automaticamente falta de requisito na data legal. Compare ato,data,polígono e laudo; §7º do art10 não dispensa verdade/prova quando fiscalizado.

VTN e arbitramento: compare valor/base em1ºjaneiro, aptidão/localização e amostras idôneas com exclusão dos componentes legais. SIPT/valores municipais e art14 são elementos do procedimento e critérios a examinar, não piso absoluto nem prova sempre inválida. Laudo precisa técnica, data-base e comparabilidade; simples preço anunciado não prova VTN. INDITR de2019 não é norma anual universal: para2026 verificar IN RFB2.330/2026 e alterações/sistemas atuais, sem presumir que retificação é admitida após início de fiscalização ou que DITR já foi transmitida.

2. PRAZOS E OBJETO. Atualização2026: LC236/2026 alterou CTN, inclusive150§§5º/6º,151,165-A e168§§2º/3º; aplique âmbito temporal, fatos e eventuais regras específicas. Vigência na publicação não significa que todo novo rito208-A–J foi implementado indistintamente:211-A/211-B têm transição própria. Decadência do lançamento, prescrição da cobrança, prazo de restituição e ação contra indeferimento não são o mesmo prazo. Não usar150§4º automaticamente em qualquer lançamento por homologação; pagamento parcial, ausência de pagamento, dolo/fraude/simulação e173 precisam de fatos e norma. Regras de prova, sanção/dosimetria e retroatividade benigna requerem dispositivo aplicável, sem redução automática de multa por mera alegação de boa-fé ou art112 como perdão genérico. Art168 conta prazo pela hipótese e extinção/pagamento ou decisão pertinente, com LC118/jurisprudência e regra atual quando aplicáveis. Organize cada pagamento/quota e atos: cinco anos não é simplesmente cinco exercícios mais recentes. Súmula625/STJ diz que pedido administrativo de compensação/restituição não interrompe prazo da repetição168, e não que o indeferimento reinicia tudo. Art169 tem ação anulatória da decisão administrativa denegatória com prazo próprio de dois anos; identifique pretensão e objeto, sem usar indeferimento para recuperar automaticamente indébito jáalcançado. Novas disposições168§§2º/3º sobre habilitação e trânsito têm objeto próprio, sem transpor a qualquer pedido inicial ou presumir prazo válido sem datas.

3. VIA/PROCESSAMENTO. Não exigir PER/DCOMP prévio como condição universal da ação judicial. Pedido administrativo, declaração de compensação, ação de repetição/anulatória e execução de título têm pressupostos/efeitos distintos. Confira serviço/código de receita e possibilidade atual dePER/DCOMPWeb/programa ou processo/formulário, IN RFB2.055/2021 e alterações, vedações e documentos; disponibilidade geral da ferramenta não prova que todoITR pode ser processado por ela em toda hipótese. Compensação depende lei e requisitos, com170-A para crédito judicial; ação proposta ou minuta não autoriza compensar/suspender cobrança automaticamente. Não operar declaração ou emitir recibo fictício.

4. CONTA E COMPETÊNCIA. Recalcule por exercício área/VTNt/GU/tabela e imposto devido, compare pagamentos e valores járecuperados, depois aplique atualização federal no regime, inclusive art39§4º/Lei9.250 e CTN165-A atual, com índices oficiais/marcos/mês e sem juros duplicados. Não misturar retorno proporcional simples com mudança de alíquota, ou inventar crédito certo sem prova. Competência, réu,rito/valor eJEF dependem sujeito, objeto, valor/exclusões e regime doITR conveniado, sem incluir Município/União automaticamente por um só dado. Título judicial e pagamento porRPV/precatório têm fase/regras próprias; sentença favorável não equivale a restituição recebida.

5. PEÇA. Faça cronologia pagamentos/atos e matriz indébito/prova/regra/cálculo/prazo por parcela. Se apto, redija juízo/partes, objeto e via, fatos e causa do excesso, normas temporais/benefício/exclusão, prova e memória reproduzível, prazos/interesse, pedidos compatíveis de reconhecimento/restituição no alcance cabível e atualização sem duplicidade, prova/valor da causa. Não afirmar resultado de fonte, restituição ou retificação ainda não feitos.

6. VALIDAÇÃO. Confira legitimidade/pagamentos/datas, causa material e formal por exercício, prazo/objeto168versus169 e habilitação atual, via/código/vedações, cálculo integral e recuperação anterior, índices/competência/pedidos. DITR futura deve refletir fatos/regime próprios, não excluir área automaticamente apenas porque ação foi proposta.

## Dicas

• Súmula625 não reinicia prazo no indeferimento: pedido administrativo não interrompe a repetição168.
• Diferencie ação contra decisão denegatória169, prazo por pagamento/quota e nova habilitação168§§2º/3º.
• Cinco anos não são sempre cinco exercícios; calcule datas e parcelas, sem recuperar o mesmo crédito duas vezes.
• PER/DCOMP não é etapa obrigatória universal nem canal compatível com todo código/operação.
• Imunidade/isenção/exclusões e prova temporal diferem; não aplicar30ha/CAR ou atualização por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
