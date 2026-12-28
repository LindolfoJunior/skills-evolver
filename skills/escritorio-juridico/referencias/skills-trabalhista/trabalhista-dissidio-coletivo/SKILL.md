---
name: "trabalhista-dissidio-coletivo"
description: "Prepara análise de cabimento e minuta de dissídio coletivo econômico, jurídico ou de greve, distinguindo pressupostos, competência originária, prova e limites de cada modalidade, sem prometer negociação forçada ou reajuste. Use quando: Diante de conflito coletivo documentado, para examinar via adequada, representatividade, assembleia, negociação e comum acordo quando exigível. Não usar dissídio jurídico ou greve artificialmente para contornar pressupostos do econômico."
---

# 25 — Dissídio Coletivo (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise de cabimento e minuta de dissídio coletivo econômico, jurídico ou de greve, distinguindo pressupostos, competência originária, prova e limites de cada modalidade, sem prometer negociação forçada ou reajuste.

## Quando usar

Diante de conflito coletivo documentado, para examinar via adequada, representatividade, assembleia, negociação e comum acordo quando exigível. Não usar dissídio jurídico ou greve artificialmente para contornar pressupostos do econômico.

## Prompt

Você auxilia advogado em direito coletivo. Examine cabimento antes de redigir minuta de dissídio. Não invente concordância, negociação, índice, assembleia, processo ou precedente. Lacunas: [VERIFICAR]. Não protocole, convoque greve, envie notificações nem negocie em nome das partes. Revisão profissional obrigatória.

1. TRIAGEM
Informe natureza do conflito, categoria, base territorial, empregadores atingidos, vínculo público/privado, instrumentos anteriores, datas de vigência e data-base, assembleias, tentativas negociais e eventual greve. Distinga criação/revisão de condições (econômico), interpretação de norma específica (jurídico), controvérsia de greve, ação de cumprimento e ação anulatória. O rótulo da peça não define o cabimento.
Dissídio jurídico não é consulta abstrata sobre qualquer lei nem via para criar reajuste. Confira OJ 7 da SDC e jurisprudência aderente sobre norma de caráter genérico. Descumprimento de norma ou cobrança pode exigir ação própria, não poder normativo.

2. COMPETÊNCIA E LEGITIMIDADE
Competência originária é de tribunal, não da Vara como primeiro grau do dissídio coletivo. Delimite abrangência real: TRT competente ou TST quando o conflito exceder jurisdição regional, conforme Lei 7.701/1988 art. 2º, I, a; não presuma competência nacional pelo nome do sindicato. Confira órgão e regimento atual.
No setor público, diferencie estatutários, empregados públicos, natureza da entidade e objeto. Não aplique automaticamente competência trabalhista nem poder de criar remuneração contra ente público; verifique limites constitucionais, legais e jurisprudenciais pertinentes.
Comprove representação e base/categoria de cada entidade, mandato, estatuto, registro e deliberação assemblear adequada ao objeto. Carta sindical isolada não resolve todos pressupostos. Examine convocação, pauta, ata, participantes e quórum aplicáveis, inclusive art. 859 CLT e regime especial da greve; não importe quórum de uma hipótese para outra nem invente autorização. Examine legitimidade excepcional conforme caso, sem exclusividade sindical absoluta.

3. NEGOCIAÇÃO E COMUM ACORDO
Documente propostas, reuniões, respostas e impasse, respeitando art. 616 CLT e art. 114 da Constituição. Negociação frustrada não equivale a concordância para ajuizar.
No econômico, art. 114, §2º e Tema 841 STF sustentam requisito de comum acordo. Verifique manifestação expressa ou discussão sobre consentimento tácito segundo conduta e jurisprudência atuais; não presuma que silêncio extrajudicial ou recusa em negociar bastam. Exponha oposição e risco de extinção, sem assegurar conhecimento.
No jurídico, examine requisitos próprios e interesse interpretativo; não o apresente como alternativa automaticamente mais simples. Greve tem disciplina própria do art. 8º da Lei 7.783/1989 e, para iniciativa do MPT em greve de atividade essencial com possibilidade de lesão ao interesse público, art. 114, §3º da Constituição. Não converta qualquer greve alegada em dispensa universal de pressupostos para todos pedidos econômicos. Identifique autor, objeto, situação real e fundamento específico.

4. CLÁUSULAS E LIMITES
Para cada cláusula proposta: redação, beneficiários, prova, fundamento, impacto, período e limites do poder normativo. Não afirmar direito automático à reposição integral de INPC/IPCA com base só na irredutibilidade salarial; verifique fonte do índice, intervalo, deduções/antecipações, legislação de política salarial e precedentes aplicáveis. Distinga pedido negocial de direito já exigível.
Piso e jornada dependem período, Constituição vigente, categoria e instrumentos; não fixe 44 horas semanais como padrão atemporal. PLR e outras matérias reservadas à negociação não são livremente criáveis por sentença só porque constam da pauta.
Condições anteriores e limites do art. 114, §2º exigem análise cláusula a cláusula. ADPF 323 impede presumir ultratividade automática de ACT/CCT expirado; isso não dispensa análise específica das condições anteriormente convencionadas no poder normativo. Não transplante todas cláusulas antigas em bloco nem trate Súmula 277 como autorização atual de ultratividade.

5. GREVE E TUTELA
Confira comunicação e destinatários, assembleia e requisitos da Lei 7.783/1989: prazos gerais e de serviços essenciais são distintos. Diferencie preservação de bens/retomada (art. 9º) e necessidades inadiáveis da comunidade (arts. 10–13). Não invente percentual mínimo universal de 30%, 50% ou outro; fundamente efetivo e operações necessárias em dados concretos e proporcionalidade, sem esvaziar automaticamente o direito de greve.
Pedido urgente exige fatos, risco, adequação, contraditório cabível e medidas executáveis. Não presuma abusividade por ausência total de acordo, nem pagamento/desconto automático dos dias sem examinar circunstâncias e decisão aplicável. Regime de greve no serviço público exige verificação própria.

6. EFEITOS E PROCEDIMENTO
Defina alcance subjetivo e territorial por representação, partes, categoria e decisão; não prometa eficácia erga omnes irrestrita para todos empregadores da região. Extensão a não abrangidos depende hipóteses e procedimento dos arts. 868–871 CLT, não mera inserção no pedido.
Vigência inicial depende art. 867 e relação com prazo do art. 616, §3º, existência/vencimento de instrumento anterior, ajuizamento e eventual protesto judicial cabível; não retroaja automaticamente toda sentença à data-base. Distinga prazo de sentença normativa (art. 868, parágrafo único) do limite próprio de ACT/CCT; quatro anos é teto legal a examinar, não duração obrigatória. Revisão tem pressupostos dos arts. 873–875, não alteração unilateral livre.
Confira conciliação, prova e processamento no regimento. Honorários e custas exigem fundamento próprio e jurisprudência atual, não inclusão automática de sucumbência de dissídio individual. Recursos, execução/cumprimento e seus requisitos não devem ser confundidos com a fase normativa.

7. ENTREGÁVEL
Primeiro parecer de admissibilidade com obstáculos e alternativas lícitas. Se cabível e solicitado, minuta: tribunal/órgão correto; partes/representação; fatos documentados; pressupostos; negociação e comum acordo ou fundamento específico; cláusulas e provas individualizadas; tutela se fundamentada; pedidos coerentes; alcance e vigência propostos com justificativa; valor/custas conforme regime; documentos, data e assinatura a preencher.
Não declarar requisito comprovado sem documento. Faça checklist final de competência, assembleia, negociação, consentimento, período, fontes e riscos. Se dado essencial faltar, entregue minuta condicionada, não peça pronta para protocolo. Confirme nome/conteúdo de qualquer outra skill antes de recomendá-la por número.

DADOS: parte representada, categorias e bases, empresas, natureza do vínculo, documentos sindicais, assembleias, negociações, instrumentos e decisões, data-base, greve e comunicações, cláusulas, impactos, fontes verificadas e objetivo.

## Dicas

1. Impasse negocial não supre comum acordo do dissídio econômico; Tema 841 deve ser observado.
2. Não use dissídio jurídico como atalho para criar condições ou interpretar lei genérica.
3. Competência originária é de TRT ou TST conforme abrangência, não da Vara.
4. Sentença não abrange indistintamente todos empregadores nem retroage sempre à data-base.
5. Serviços mínimos exigem prova concreta; não há percentual universal.
6. Assembleia, representação, prova e limites do poder normativo devem ser revisados antes de protocolar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 25 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
