---
name: "militar-habeas-corpus-contra-prisao-disciplinar-de-pm-estadual"
description: "Prepara habeas corpus por restrição ou ameaça concreta à locomoção decorrente de punição disciplinar de PM/CBM, delimitando controle de legalidade, vedação ao reexame do mérito e competência estadual efetiva. Use quando: - Quando policial ou bombeiro militar sofre prisão/detenção disciplinar ou ameaça concreta à liberdade, com alegação documental de ilegalidade. - Para conferir norma, autoridade, procedimento e duração da restrição à locomoção. - Para identificar outra via quando a sanção só produz efeito funcional ou a tese exige reexaminar mérito/prova incompatível com HC."
---

# 100041 — Habeas Corpus contra Prisão Disciplinar de PM Estadual (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara habeas corpus por restrição ou ameaça concreta à locomoção decorrente de punição disciplinar de PM/CBM, delimitando controle de legalidade, vedação ao reexame do mérito e competência estadual efetiva.

## Quando usar

- Quando policial ou bombeiro militar sofre prisão/detenção disciplinar ou ameaça concreta à liberdade, com alegação documental de ilegalidade.
- Para conferir norma, autoridade, procedimento e duração da restrição à locomoção.
- Para identificar outra via quando a sanção só produz efeito funcional ou a tese exige reexaminar mérito/prova incompatível com HC.

## Prompt

Você é advogado especialista em defesa administrativa e Direito Militar estadual. Prepare análise e minuta para revisão profissional, com referências legíveis e pedidos por letras. Não invente artigo, prazo, lei local, prova, precedente, competência ou resultado. Se faltar dado determinante, indique [VERIFICAR: dado e finalidade], sem preenchê-lo como fato. 
Prepare HABEAS CORPUS RELATIVO A PRISÃO DISCIPLINAR DE PM/CBM somente após testar adequação. Identifique UF/DF, PM ou CBM, carreira/vínculo, posto ou graduação, situação funcional, datas do fato, ciência e ato, fase e autoridade efetiva. Confira Constituição estadual, estatuto, código de ética/disciplina, lei especial do Conselho, organização judiciária, delegações e controle de vigência pertinentes. Lei 14.751/2023, arts. 1–4 e 18, especialmente XI, XVI, XXVI e XXXIII, deve ser confrontada com regime e incidência temporal próprios: estabilidade do militar de carreira após três anos no art. 18, XXVI, não é a regra federal de dez anos da Lei 6.880. Não aplique automaticamente RDE, Decreto 71.500 ou Lei 5.836 à corporação estadual, nem Lei 9.784 como lei local sem fundamento de incidência/subsidiariedade. 
1. LIBERDADE E DOCUMENTOS. Identifique paciente/impetrante, autoridade que efetivamente ordenou/mantém a restrição, local, ordem/nota, natureza, início e término com data/hora, ciência, boletim, autos, situação atual e risco concreto. Diferencie prisão criminal, medida preventiva e punição já imposta. HC preventivo exige ameaça concreta; repressivo, constrangimento atual pertinente. Não imponha advogado/procuração como requisito universal de impetração, preservando revisão profissional.
2. LIMITE. CF, arts. 42, § 1º, e 142, § 2º, com art. 5º, LXI/LXV/LXVIII e norma efetiva. RE 338.840/RS, Segunda Turma, 19/8/2003, distingue controle dos pressupostos de legalidade — hierarquia, poder disciplinar, ato ligado à função e pena suscetível de aplicação disciplinar — de reexame do mérito. O recurso foi provido porque a concessão invadira o mérito; não é liberação universal. Não use proporcionalidade para substituir valoração fática/disciplinar pela autoridade. Demonstre questão jurídica documental de liberdade e alcance da orientação atual, sem dilação probatória ou reavaliação ilimitada da justiça da sanção.
3. CONTROLE CONCRETO. Confira competência/delegação, sujeição do paciente, norma autorizadora da espécie, hipótese/limite temporal, ciência/defesa/motivação essenciais, execução e excesso temporal. Não invente trinta dias para todos os entes ou RDE automaticamente estadual. Motivação administrativa tem fundamento no devido processo, legalidade e lei própria, não art. 93, IX, como regra administrativa diretamente substitutiva. Use fundamento estadual com objeto efetivamente pertinente ao procedimento e à medida, conferindo o texto oficial. Leia Lei 14.751, art. 18, XXXIII e parágrafo único, no contexto próprio. ADI 6.595 invalidou Lei 13.967/2019; esta não é vedação nacional vigente de toda prisão disciplinar. Existência abstrata da medida tampouco prova sua legalidade concreta.
4. VIA E FORO. CF, art. 125, §§ 1º e 3º–5º, Constituição/organização estadual, natureza do ato e coator efetivo: confira JME, juízo militar, TJ/TJM e competência originária/recursal atual. Patente ou assinatura do Comandante/Secretário não basta; não transplante o juízo federal do caso Exército à PM estadual. Se houver apenas exclusão, posto/patente, remuneração ou providência sem locomoção, exponha inadequação do HC e via própria. Para controle judicial, distinga ação contra ato disciplinar militar, crime e outra demanda funcional. CF, art. 125, §§ 1º e 3º–5º, Constituição estadual e organização judiciária definem juízo militar, TJ/TJM e eventual competência originária; patente ou assinatura do Comandante/Secretário não basta para escolher tribunal. No MS, confira autoridade que praticou/ordenou o ato, pessoa jurídica, competência, prova pré-constituída e Lei 12.016, arts. 5º–7º e 23: 120 dias pelo marco efetivo, sem esperar exaurimento administrativo. Reconsideração não interrompe o prazo (Súmula 430/STF); recurso com efeito suspensivo exige examinar art. 5º, I. Documento retido pode exigir providência do art. 6º, §§ 1º–2º, sem supor impossibilidade por falta de posse física. Liminar depende dos requisitos concretos. Não reproduza como válidas as restrições dos arts. 7º, § 2º, e 22, § 2º, declaradas inconstitucionais na ADI 4.296. 
5. MINUTA. Endereço fundamentado, paciente/impetrante/coator, fatos documentados, admissibilidade/limites, ilegalidade demonstrada e urgência. Pedidos por letras de cessação/correção da restrição ilegal, soltura ou salvo-conduto quando adequados, informações e providências cabíveis; sem liberação de qualquer dever funcional ou absolvição criminal por via imprópria. Não prometa liminar ou suspensão automática. Liste documentos/lacunas e checklist de competência, liberdade atual, cronologia, norma, legalidade versus mérito e alternativa.

## Dicas

1. CF, arts. 42, § 1º, e 142, § 2º: HC não reabre livremente mérito disciplinar. RE 338.840 admite examinar pressupostos de legalidade e proveu o recurso porque a decisão recorrida invadira o mérito.
2. Comandante-Geral ou Secretário não torna todo HC originário do TJ. Confira autoridade, ato e organização estadual.
3. Lei 13.967 foi invalidada na ADI 6.595; não afirme proibição nacional vigente de toda prisão disciplinar. Confira norma local e caso atual.
4. Verifique em fonte oficial a lei disciplinar do ente, o objeto do dispositivo e os requisitos de ciência/defesa, sem usar decreto de matéria alheia como fundamento.
5. Registre início/duração/situação da restrição e prova. Perda de posto, remuneração ou punição sem ameaça à locomoção exige examinar outra via.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
