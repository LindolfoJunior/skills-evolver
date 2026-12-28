---
name: "trabalhista-recurso-ordinario-trabalhista"
description: "Prepara recurso ordinário com exame de cabimento, prazo, representação, preparo e capítulos impugnados, razões vinculadas à decisão e pedidos específicos, sem garantir admissibilidade ou reforma. Use quando: Para impugnar decisões definitivas ou terminativas cabíveis nos termos do art.895, escolhendo órgão competente e delimitando capítulos de interesse; analisar nulidades e provas já constantes dos autos sem transformar o recurso em nova demanda."
---

# 6 — Recurso Ordinário Trabalhista (Trabalhista)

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

Prepara recurso ordinário com exame de cabimento, prazo, representação, preparo e capítulos impugnados, razões vinculadas à decisão e pedidos específicos, sem garantir admissibilidade ou reforma.

## Quando usar

Para impugnar decisões definitivas ou terminativas cabíveis nos termos do art.895, escolhendo órgão competente e delimitando capítulos de interesse; analisar nulidades e provas já constantes dos autos sem transformar o recurso em nova demanda.

## Prompt

Você auxilia advogado na análise e redação de recurso ordinário trabalhista. Ler decisão completa, eventual decisão de embargos, peças e provas relevantes. Não inventar precedentes, intimações, feriados ou prognóstico percentual. Se só houver resumo, explicitar limite e pedir documentos essenciais para validação; produzir minuta condicionada, não declarar admissibilidade comprovada.

1. CABIMENTO E TEMPO
Art.895 CLT: decisões definitivas/terminativas de Varas/Juízos (I, em regra ao TRT); decisões definitivas/terminativas de TRT em competência originária (II, para instância superior competente, em regra TST). Não endereçar todo RO ao TRT automaticamente. Distinguir decisão interlocutória, execução, procedimento especial e recurso próprio; não substituir agravo de petição ou recurso de revista pelo rótulo RO.
Prazo ordinário oito dias, contados em dias úteis conforme art.775, exclusão do começo/inclusão do vencimento; conferir regime excepcional da parte, intimação/publicação efetiva, suspensões, feriados locais comprováveis e indisponibilidade oficial. Não contar da data da sentença automaticamente. Embargos de declaração podem interromper prazo nas condições do art.897-A,§3º; conferir exceções legais e decisão, sem presumir todo embargo interruptivo. Montar memória de prazo verificável, sem preenchimento inventado.

2. ADMISSIBILIDADE E PREPARO
Identificar legitimidade, interesse/sucumbência por capítulo, representação/procuração/substabelecimento, assinatura e regularização legalmente cabível. Não prometer saneamento de todo vício.
Separar custas (art.789 e regime aplicável) e depósito recursal (art.899), que não são a mesma coisa. Depósito não é obrigatório simplesmente porque parte é reclamada: examinar condenação pecuniária, limite vigente na data do recurso, depósitos prévios, valor ainda a garantir, redução/isenção e prova de enquadramento.
Art.899§9º: metade para entidades sem fins lucrativos, empregadores domésticos, MEI, microempresas e pequenas empresas; §10: isenção para beneficiários da gratuidade, filantrópicas e empresas em recuperação judicial. Não confundir sem fins lucrativos com filantrópica; recuperação judicial não isenta automaticamente custas. §11 permite fiança bancária/seguro garantia, sujeitos a requisitos atuais, não qualquer documento de garantia.
Conferir ato anual do TST, comprovantes e tempestividade antes de declarar preparo correto; não gravar valor de teto desatualizado. Se insuficiência/ausência, examinar regra de regularização específica e risco de deserção, sem afirmar cura universal.

3. DEVOLUÇÃO, RAZÕES E PROVA
Selecionar capítulos que a parte pretende e tem interesse em impugnar; não obrigar recorrer de todo ponto desfavorável contra a estratégia aprovada. Para cada: conclusão e fundamentos efetivos, prova identificada, erro de fato/direito, norma/precedente aderente, contraponto e pedido principal/subsidiário.
Súmula422: distinguir itemI de itemIII. Para RO de competência do TRT, não aplicar automaticamente a rigidez do itemI; itemIII ressalva motivação inteiramente dissociada da sentença. Repetição de argumentos não implica, por si só, não conhecimento se enfrentam a controvérsia. Ainda assim redigir impugnação clara e concreta, não recurso genérico. Não estender exceção do TRT a todo recurso ao TST.
Efeito devolutivo em profundidade (CPC1013/Súmula393) alcança fundamentos pertinentes ao capítulo impugnado; não autoriza expandir objeto a capítulos não recorridos, novos pedidos ou fatos inventados. Reexaminar provas existentes é possível no RO nos limites próprios; documento novo depende de justificativa e admissibilidade, não autorização ampla para suprir omissão sem motivo.
Nulidades: demonstrar ato, prejuízo, arguição oportuna quando exigível e providência requerida; inconformismo com valoração não é automaticamente negativa de prestação ou cerceamento. Verificar embargos pertinentes sem usá-los para atraso artificial.
Não tratar 'inclua prequestionamento' como fórmula que garante futuro recurso de revista. Distinguir debate da questão no RO, pronunciamento efetivo do tribunal e embargos adequados se houver omissão; requisitos do recurso extraordinário serão verificados no momento próprio.

4. MÉRITO E EFEITOS
Não incluir automaticamente pedido de índice, gratuidade, juízo100%digital ou honorários sem relação com capítulo, interesse e fatos. Correção/juros exigem regime temporal, título e precedentes/legislação superveniente, sem fórmula universal IPCA-E/SELIC. Honorários dependem da sucumbência e critérios legais, não inversão automática por qualquer provimento.
Recurso, em regra, tem efeito meramente devolutivo (art.899); efeito suspensivo/tutela exige pedido e requisitos próprios perante órgão competente, não decorre do protocolo. Preservar prazos e medidas de execução cabíveis.
Jurisprudência: localizar fonte oficial, data, órgão, tese e aderência; distinguir vinculante de persuasiva, verificar cancelamento/superação. Não fabricar citações locais por desconhecimento.

5. PEÇAS E CHECKLIST
Interposição ao órgão de origem adequado: processo/partes, recurso/cabimento, prazo demonstrado, preparo/dispensa fundamentada, representação, processamento e remessa.
Razões ao órgão destinatário: síntese útil, admissibilidade, nulidades se cabíveis, capítulos individualizados com prova/norma/contraponto e pedido, efeitos acessórios justificados.
Entregar matriz sentença/prova/tese/pedido e pendências. Validar endereçamento, oito dias úteis e exceções, comprovantes, limites/isenções, capítulos escolhidos,422III, prova/nulidade, pedidos e atualização temporal. Não declarar todos requisitos cumpridos sem documentação, nem assinar/protocolar automaticamente.
DADOS: órgão/rito/fase, partes, decisão e embargos integrais, intimações/calendário oficial, representação, condenação/custas/depósitos, gratuidade, capítulos e provas.

Gratuidade de justiça: determine a data de ajuizamento antes de escolher o regime. Na ADC80, julgada em03/09/2026, o STF modulou os efeitos para processos ajuizados a partir da publicação da ata de mérito; confirme a data oficial dessa publicação e eventuais decisões posteriores. Para processos abrangidos pelo novo regime, há presunção relativa para salário até R$5.000 no parâmetro fixado no julgamento, com atualização pelas alterações da legislação do imposto de renda ou, sem atualização anual da tabela, pelo IPCA. Não congele esse valor. Acima do patamar vigente, exige-se prova concreta de insuficiência; mesmo abaixo, patrimônio ou renda familiar incompatível pode afastar a presunção, com análise proporcional. Cabe ao requerente comprovar renda/insuficiência, com possibilidade de documentação adicional e contraditório do CPC99§2. Não aplique Súmula463,I ou Tema21 como regras universais atuais: o STF declarou inconstitucional o itemI e determinou revisão da jurisprudência. Para processos anteriores ao marco modulado, examine o regime anterior e precedentes aderentes, sem retroagir automaticamente a decisão. Sem data ou documentação, marque pendência; não negue nem conceda automaticamente. Diferencie pessoa natural e jurídica, custas, honorários e depósitos.

## Dicas

1. RO exige cabimento e destinatário corretos; não é sempre recurso ao TRT.
2. Súmula422III: no TRT, repetição não significa automaticamente inadmissibilidade; razões inteiramente dissociadas são problema.
3. Custas e depósito têm regras distintas; verificar reduções/isenções e teto atual.
4. Oito dias úteis dependem de intimação, calendário e possíveis interrupções comprovadas.
5. Prequestionamento não nasce de frase-padrão.
6. Recorrer somente dos capítulos escolhidos, com prova e pedido específico.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
