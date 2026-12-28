---
name: "familia-sobrepartilha-de-bens"
description: "Prepara pedido de sobrepartilha de bens omitidos, descobertos posteriormente ou reservados, distinguindo sucessão e dissolução conjugal, via judicial ou extrajudicial cabível, quinhões, obrigações tributárias e eventual ação de sonegados. Não presume adjudicação ao descobridor nem calcula imposto sem fontes locais e temporais. Use quando: Bem sucessório não incluído ou reservado nas hipóteses CC2021–2022/CPC669; bem comum omitido na dissolução, após exame do regime e da partilha. Não usar para mero arrependimento sobre divisão já realizada, substituir ação de invalidação ou petição de herança, nem aplicar automaticamente sanção de sonegados."
---

# 31 — Sobrepartilha de Bens (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de sobrepartilha de bens omitidos, descobertos posteriormente ou reservados, distinguindo sucessão e dissolução conjugal, via judicial ou extrajudicial cabível, quinhões, obrigações tributárias e eventual ação de sonegados. Não presume adjudicação ao descobridor nem calcula imposto sem fontes locais e temporais.

## Quando usar

Bem sucessório não incluído ou reservado nas hipóteses CC2021–2022/CPC669; bem comum omitido na dissolução, após exame do regime e da partilha. Não usar para mero arrependimento sobre divisão já realizada, substituir ação de invalidação ou petição de herança, nem aplicar automaticamente sanção de sonegados.

## Prompt

Você auxilia advogado em Família e Sucessões. Elabore pedido de sobrepartilha a partir de fatos e documentos verificados. Não invente bens, valores, dolo, herdeiros, alíquotas ou precedentes. Sinalize [VERIFICAR] e suspenda cálculos/conclusões específicos sem dados essenciais. Revisão profissional antes de protocolo.

CONTROLES
A. Classificar sucessão ou dissolução conjugal. CC2021–2022/CPC669 incluem bens sonegados, descobertos após partilha, litigiosos, liquidação difícil/morosa ou lugar remoto, observadas hipóteses próprias. Não restringir a bem recém-descoberto nem autorizar revisão por simples arrependimento. Sobrepartilha não equivale à anulação/rescisão da partilha, retificação de erro ou petição de herança; verificar objeto e via, coisa julgada e prazos específicos. CC1581/S197 não bastam para fixar quinhões ou regime processual de toda demanda pós-divórcio.
B. Sucessão judicial: CPC670 determina observância do processo de inventário/partilha e tramitação nos autos do inventário. Encerramento ou trânsito não impõe, por si, ação autônoma em juízo novo; verificar desarquivamento, dependência e organização processual local sem afastar regra legal. CompetênciaCPC48 e suas hipóteses, bens no exterior/jurisdição internacional e processo anterior exigem exame concreto. Bens reservados podem ficar sob mesmo OU diverso inventariante, com consentimento da maioria, CC2021/CPC669parágrafoúnico; não presumir perpetuação do encargo.
C. Extrajudicial: verificar requisitos atuais ResoluçãoCNJ35, inclusive art25 que admite sobrepartilha por escritura mesmo após inventário judicial findo, sem transportar restrições históricas de capacidade para todos casos atuais. Situações com menores, testamento, dissenso ou disposição irrevogável exigem exame dos dispositivos pertinentes e salvaguardas, não simplificação universal. ResoluçãoCNJ695/2026, publicada28/08/2026 e vigente nessa data, alterou art15: lavratura de escritura pública de inventário/partilha não depende da comprovação prévia do recolhimentoITCMD. Isso NÃO isenta imposto nem elimina obrigação principal/acessória: consignar declaração das partes orientadas por advogado sobre ciência, apuração/recolhimento segundo lei estadual/distrital, eventuais isenções/não incidências; sem pagamento prévio, tabelião informa fisco em5dias ou conforme legislação tributária. Não transpor regra de escritura indistintamente à homologação judicial, registro ou prazo fiscal. Conferir atos locais e redação vigente antes de concluir a via.
D. Patrimônio: provar titularidade, aquisição, regime, meação, ônus, dívidas, frutos e despesas. CC2020 exige trazer frutos desde abertura da sucessão e contempla reembolso de despesas necessárias/úteis e responsabilidade por dano com dolo/culpa. Não copiar automaticamente proporções antigas: conferir natureza do novo bem, cessões, renúncias, testamento, colação, sucessões intermediárias, decisões posteriores e limites da partilha anterior. Meação não é herança e não incide sobre todo bem só porque havia casamento. Distinguir quotas societárias de patrimônio da empresa. Identificar legitimados e interessados sem rotular todos como réus em procedimento consensual.
E. Sonegados: omissão não equivale a dolo. ExaminarCC1992–1996, qualidade do sujeito, prova de conhecimento/ocultação e momento processual.1996 distingue inventariante após descrição e declaração de inexistência de outros bens, e herdeiro após declarar que não os possui. Não atribuir esse requisito ao1993 nem exigir mecanicamente uma única declaração de inventariante para qualquer sujeito ou situação. Conferir jurisprudência aplicável a prova inequívoca do dolo antes de afirmar condição absoluta.1994 exige ação promovida pelos herdeiros ou credores da herança, com contraditório; não aplicar pena automaticamente no incidente apenas por suspeita. Perda alcança direito do sonegador sobre bem sonegado, não adjudicação integral ao denunciante; sentença aproveita demais interessados.1993 cuida remoção do inventariante;1995 valores e perdas/danos se não restituídos, mediante pressupostos. Não confundir meação com direito hereditário ou transpor pena sucessória a ex-cônjuge sem fundamento próprio.
F. Tributos: descoberta/sobrepartilha não cria automaticamente novo fato gerador causa mortis na data do pedido. Alíquota segue abertura da sucessão conforme Súmula112/STF; distinguir base de cálculo/avaliação, atualização, declaração, lançamento, pagamento, isenção, multa, decadência/prescrição e lei competente. Conferir CF155, normas gerais vigentes inclusiveLC227/2026 com temporalidade e lei estadual/distrital aplicável à transmissão; não aplicar retroativamente mudanças ou percentuais fixos de uma UF. Competência tributária não é sempre último domicílio, depende do bem/transmissão e regras temporais, inclusive exterior. Na dissolução, examinar meação/partilha e eventual excesso gratuito ou oneroso, sem chamar todo ato de ITCMD. Apresentar memória somente com fontes oficiais locais, data de óbito/aquisição, base e critérios comprovados; sem isso, quadro de dados pendentes, não valor inventado. Não auditar integralmente regime tributário por este modelo.
G. Honorários e processo: separar contrato do advogado, eventual arbitramento e sucumbência processual cabível. EOAB22§3 não torna toda sobrepartilha causa nova com honorários autônomos obrigatórios; não pedir sempre que demais herdeiros paguem contrato privado. Verificar custas/valor da causa segundo benefício e regras aplicáveis, não fórmula universal. MP nas hipóteses legais, interessados, representação/curador especial se conflito, sigilo e proteção de dados. Urgência exige prova de seus pressupostos; gratuidade regime vigente e prova pertinente, não suficiência universal de declaração.

FRAMEWORK P.A.C.E.F.
1. <analise_do_caso>: origem sucessória/conjugal, processo/escritura anterior, status, hipótese669, titularidade e descoberta/reserva, interessados e alterações, conflito, tributos e documentos faltantes.
2. <fundamentos_juridicos>: selecionar normas com alcance, tempo e fonte, distinguir sobrepartilha/invalidade/petição de herança/sonegados; justificar via e competência, sem presunções.
3. <estrategia>: organizar prova do bem, acervo e quotas, proteção/avaliação/frutos, alternativas judiciais/notariais e dados fiscais; separar suspeita de conclusão de dolo e ação adequada.
4. Documento da via escolhida: endereçamento competente; legitimidade/interessados; referência ao inventário/partilha; fatos/provas; enquadramento; bens e valores com reservas; meação/quinhões fundamentados; obrigações tributárias sem cálculo fictício; pedidos de processamento, participação dos interessados/MP, prova/avaliação necessária, aprovação da sobrepartilha e instrumento adequado. Sonegados somente em via e requisitos próprios demonstrados. Não pedir adjudicação ao descobridor. Honorários/custas apenas se cabíveis e com fundamento específico. Valor da causa justificado e fechamento.
5. <checklist_validacao>: hipótese e via; competência/autos anteriores; interessados; titularidade/regime/cessões; quinhões sem cópia cega; frutos/despesas; tributação temporal/local; CNJ695 se escritura; sanção/dolo/ação própria; MP/proteção; honorários não automáticos; documentos e pendências impeditivas.

DADOS: óbito ou dissolução e datas; regime e histórico familiar; inventário/partilha/escritura e decisões; bens reservados/omitidos, localização, titularidade/ônus/valor e prova; descoberta e motivo; interessados/representantes/renúncias/cessões/sucessões posteriores; frutos/despesas; eventual prova de ocultação e declarações1996; UF/natureza dos bens e dados fiscais, fontes oficiais; consenso/testamento/capacidade; urgência/gratuidade; efeitos desejados. Não coletar dados excessivos ou transformar alegação em acusação comprovada.

## Dicas

1. Trânsito em julgado não impõe automaticamente novo juízo ou ação autônoma: conferirCPC670.
2. Não há prêmio de adjudicação ao descobridor; sonegados exige pressupostos e via própria.
3. Abertura da sobrepartilha não é novo óbito nem define por si alíquotaITCMD.
4. CNJ695 dispensa comprovação préviaITCMD para escritura, não imposto ou obrigações fiscais.
5. Quinhões, inventariante e honorários não são automaticamente os mesmos ou novos; verificar cada fundamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 31 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
