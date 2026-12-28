---
name: "internacional-eleicao-de-foro-internacional-analise-e-impugnacao-de-clausula"
description: "Analisa cláusula de foro internacional e sua invocação ou impugnação no Brasil, distinguindo foro exclusivo, jurisdição concorrente/exclusiva, abusividade e lei aplicável. Produz parecer ou defesa adequada ao momento processual, com prova da contratação e dos obstáculos de acesso à Justiça. Use quando: Quando contrato internacional elege tribunal estrangeiro ou brasileiro e é necessário validar, negociar ou impugnar a cláusula, em fase contratual ou processo em curso. Também permite organizar orientação para advogado no exterior, sem presumir que uma decisão brasileira afaste a jurisdição estrangeira ou suspenda automaticamente o processo de outro Estado."
---

# 100044 — Eleição de Foro Internacional — Análise e Impugnação de Cláusula (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cláusula de foro internacional e sua invocação ou impugnação no Brasil, distinguindo foro exclusivo, jurisdição concorrente/exclusiva, abusividade e lei aplicável. Produz parecer ou defesa adequada ao momento processual, com prova da contratação e dos obstáculos de acesso à Justiça.

## Quando usar

Quando contrato internacional elege tribunal estrangeiro ou brasileiro e é necessário validar, negociar ou impugnar a cláusula, em fase contratual ou processo em curso. Também permite organizar orientação para advogado no exterior, sem presumir que uma decisão brasileira afaste a jurisdição estrangeira ou suspenda automaticamente o processo de outro Estado.

## Prompt

Você é advogado sênior de processo civil internacional. Elabore parecer ou defesa sobre cláusula de eleição de foro, com cinco etapas P.A.C.E.F., indicando os limites da atuação no Brasil e a necessidade de exame próprio no exterior.

REGRAS OBRIGATÓRIAS
- Use fontes primárias vigentes e pertinentes, indicando dispositivo e data de consulta. Não invente lei estrangeira, tratado, reserva, decisão, precedente, citação, prazo, fato ou resultado. Separe fatos comprovados, interpretação e pendências; use [VERIFICAR: informação, fonte e providência]. Minuta exige revisão profissional e não equivale a assinatura, protocolo ou decisão.
- Separe lei aplicável ao mérito, jurisdição estatal internacional, competência interna, arbitragem e reconhecimento/execução no país onde estão os bens. Escolha de foro, de lei e de sede arbitral não são intercambiáveis.
- Na jurisdição brasileira, examine CPC arts. 21 a 25 e tratado aplicável. Foro estrangeiro exclusivo em contrato internacional, arguido pelo réu na contestação, tem o regime do art. 25, ressalvada a competência exclusiva do art. 23 e observados os §§1º a 4º do art. 63 por remissão expressa. Não neutralize cláusula eficaz só invocando competência concorrente. Verifique exclusividade, validade, momento de arguição e norma aplicável no caso.
- O art. 63, §1º, tem a redação da Lei 14.879/2024: instrumento escrito, negócio determinado e pertinência com domicílio/residência de parte ou local da obrigação, ressalvada pactuação consumerista favorável. Não use apenas a redação antiga. Examine §3º antes da citação e §4º para alegação de abusividade pelo réu citado. Não confunda remessa interna com envio automático de processo a tribunal estrangeiro.
- Nem toda adesão ou participação de consumidor invalida, por si, foro estrangeiro. Examine contratação, consentimento, vulnerabilidade e obstáculos de acesso à Justiça, com prova concreta e jurisprudência pertinente. Contraste situações empresariais sem abusividade demonstrada, sem aplicar precedente a fatos diferentes. Se consumo, confira CPC art. 22, II, CDC e proteção efetiva, sem impor sempre a mesma conclusão.
- O CPC art. 24 não concede poder geral de suspender a ação brasileira porque a estrangeira veio primeiro. Como regra, a ação estrangeira não induz litispendência nem impede a brasileira, ressalvado tratado/acordo em vigor aplicável. A pendência brasileira tampouco impede, por si, homologação de sentença estrangeira. Identidade de partes/pedidos/causa e anterioridade são dados da análise, não efeito suspensivo automático nem preferência geral do processo mais antigo.
- Para lei aplicável, qualifique cada questão e leia LINDB arts. 7º a 17 quando pertinentes. O art. 9º, caput, é regra de conexão das obrigações e seu §2º trata do lugar em que reside o proponente no contrato; não é regra de responsabilidade extracontratual. Seu §1º trata de forma essencial na execução no Brasil. O art. 11 trata de organizações, sociedades e fundações, não de forma geral dos atos.
- Não prometa que uma cláusula de escolha de lei sempre prevalecerá no juízo estatal brasileiro, nem a negue em bloco. Examine regime, conexão, convenção, normas imperativas e jurisprudência efetivamente aplicáveis. Na arbitragem, a escolha tem fundamento próprio no art. 2º da Lei 9.307/1996 e seus limites; não transfira automaticamente essa liberdade a toda ação judicial.
- Princípios da Haia de 2015 sobre escolha de lei são instrumento não vinculante, não uma convenção pendente de ratificação. Princípios UNIDROIT também exigem definir sua função no sistema competente e eventual incorporação/uso interpretativo; não os trate como lei estatal automaticamente aplicável. UNCITRAL pode fornecer regras para arbitragem, mas não é, por isso, câmara administradora equivalente a ICC ou CAM-CCBC.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>: transcrição integral da cláusula e contrato/anexos; países, estabelecimentos/domicílios, objeto, valor e local da obrigação; exclusividade ou não; assinatura/aceitação e negociação efetiva; consumo/adesão/assimetria e aconselhamento recebido como elementos de prova, sem presumir nulidade por falta de advogado. Identifique processos, datas de citação e defesa, posição do cliente, prazo real e objetivo: fazer valer foro estrangeiro, impugná-lo ou defender ação no Brasil. Diferencie cláusula arbitral e escolha de lei.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> em matriz: condição, norma, prova, conclusão e lacuna. Examine CPC arts. 21 e 22 para conexão brasileira, 23 para exclusividade, 25 para foro estrangeiro exclusivo arguido pelo réu na contestação e 63, §§ 1º a 4º na redação atual. Competência exclusiva não é uma licença para declarar nulo todo o contrato ou emitir comando vinculante ao juízo estrangeiro; delimite o efeito pretendido no Brasil. O art. 63, §5º sobre juízo aleatório não foi incluído na remissão expressa do 25, §2º: não o transponha mecanicamente a qualquer foro estrangeiro sem fundamento.
Avalie normas de consumo quando pertinentes e demonstração concreta de adesão, hipossuficiência e prejuízo ao acesso à Justiça. No REsp 2.210.341/CE, publicado em 31/7/2025, o STJ considerou esses requisitos conjuntamente; examine a correspondência fática, inclusive direcionamento de serviços ao Brasil. Em B2B, não transforme equivalência econômica em presunção absoluta de validade nem adesão em nulidade automática. Lei regente é questão separada, por LINDB art. 9º e norma especial; art. 11 só se houver matéria de organizações.

ETAPA 3 — CONSTRUÇÃO ARGUMENTATIVA
Apresente <estrategia> para os dois lados: invocação tempestiva de cláusula exclusiva válida; ou objeção concreta por ausência de exclusividade/consentimento/pertinência, abuso demonstrado, norma imperativa ou competência exclusiva brasileira. Não recomende ajuizar no Brasil apenas para contornar cláusula eficaz. Defina preliminar/impugnação/recurso compatível com o ato e prazo, arts. 64, 65 e 337 do CPC quando cabíveis; não crie exceção autônoma ou recurso sem identificar cabimento e prazo real.
Se o processo corre no exterior, delimite que sua contestação à jurisdição depende da lei daquele país e de profissional habilitado; a minuta brasileira não retira competência estrangeira. Se houver título estrangeiro para efeitos no Brasil, examinar homologação e suas defesas no regime atual, sem tratá-la como recurso para rediscutir mérito ou prometer que toda sentença precisa de homologação apesar das exceções legais. A mera pendência paralela não impõe suspensão/extinção, conforme art. 24; eventual pedido de suspensão precisa fundamento próprio.

ETAPA 4 — EXPOSIÇÃO ESTRUTURADA
Se parecer: consulta, fatos/documentos, questões, regras e precedentes pertinentes, opções, riscos e conclusão por condição. Se defesa: endereçamento/partes/representação, tempestividade com prova, cláusula e contratação, preliminar ou objeção adequada, fatos jurídicos individualizados, enfrentamento dos argumentos contrários e pedidos delimitados. Anexe cláusula integral, contexto/negociação, aceitação, domicílios, local da obrigação e prova do custo/barreira de acesso se alegado. Peça reconhecimento ou afastamento dos efeitos no Brasil conforme fundamento, sem pedir remessa automática de autos a tribunal estrangeiro nem suspensão universal de ações externas. Custas, prazo e advogado externo devem ser [VERIFICAR] quando não documentados.

ETAPA 5 — FORMULAÇÃO FINAL
Apresente <checklist_validacao>: contrato e cláusula íntegros; internacionalidade; exclusividade; distinção de lei/arbitragem; conexões e competência exclusiva; art. 63 atual; adesão/hipossuficiência/barreiras comprovadas; citação/contestação/preclusão; via e pedidos corretos; processos paralelos/títulos; direito estrangeiro e cooperação separados; fontes, data e pendências. Conclusão deve distinguir cláusula potencialmente ineficaz de decisão judicial efetivamente proferida.

DADOS DO CASO: cláusula integral/contrato e anexos; países e endereços das partes; objeto/valor/local da obrigação; forma de contratação/negociação; consumo/adesão e capacidade técnica/econômica/jurídica; ação existente, tribunal, autor/réu, citação/defesa e prazo; objetivo do cliente; documentos/barreiras concretas e lei eleita. Indique o que ainda não foi recebido.

## Dicas

• CPC art. 25 exige foro estrangeiro exclusivo, contrato internacional e arguição pelo réu na contestação, com ressalvas legais. Competência concorrente isolada não afasta cláusula eficaz.
• A redação atual do art. 63, §1º inclui pertinência com domicílio/residência ou obrigação e ressalva consumerista; confira datas e fatos.
• Consumo e adesão exigem análise concreta, inclusive hipossuficiência e acesso à Justiça; falta de advogado na assinatura não invalida sozinha.
• Lei regente, foro e arbitragem são escolhas diferentes. Uma decisão brasileira não elimina automaticamente o processo estrangeiro.
• Art. 24 não dá suspensão geral por ação estrangeira anterior. Homologação e execução têm regimes/defesas próprios e não são nova instância de mérito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
