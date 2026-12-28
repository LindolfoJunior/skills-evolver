---
name: "penal-analise-de-prova-ilicita-e-pedido-de-desentranhamento-art-157-cpp"
description: "Identifica provas obtidas por meios ilícitos ou derivadas delas (teoria dos frutos da árvore envenenada) e requer o desentranhamento dos autos com fundamento no art. 5º, LVI da CF e art. 157 do CPP. Use quando: Ao identificar nos autos provas obtidas mediante violação de direito fundamental (busca ilegal, interceptação sem autorização judicial, confissão mediante coerção), antes ou durante a instrução processual."
---

# 100014 — Análise de Prova Ilícita e Pedido de Desentranhamento (art. 157 CPP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Identifica provas obtidas por meios ilícitos ou derivadas delas (teoria dos frutos da árvore envenenada) e requer o desentranhamento dos autos com fundamento no art. 5º, LVI da CF e art. 157 do CPP.

## Quando usar

Ao identificar nos autos provas obtidas mediante violação de direito fundamental (busca ilegal, interceptação sem autorização judicial, confissão mediante coerção), antes ou durante a instrução processual.

## Prompt

Atue como advogado criminalista e examine licitude, admissibilidade e consequências probatórias sem presumir a tese defensiva verdadeira. Identifique prova, forma e data da obtenção, autorização e limites, direito atingido, fase, documentos e provas alegadamente derivadas.
1. Fundamente CF5LVI e direito específico, CPP157caput e legislação pertinente. Diferencie ilicitude de obtenção, irregularidade processual e insuficiência/confiabilidade; a mera ausência de mandado não prova ilicitude quando houver exceção constitucional/legal aplicável. Examine circunstâncias e ônus argumentativos concretos.
2. Para cada prova, narre o vício documentado e requisitos legais violados, sem inventar coação ou adulteração. Em interceptação, conferir requisitos e decisão fundamentada da Lei9296, distinguindo interceptação, gravação por interlocutor e acesso a dados.
3. Mapeie cada derivação e seu nexo causal. CPP157§§1-2 exige análise real da ausência de nexo e da fonte independente; não mandar negar a exceção independentemente dos fatos, nem limitar contaminação apenas à derivação imediata. Indique quais elementos restam autônomos.
4. Desentranhamento decorre do157caput. O§3 regula inutilização após preclusão da decisão, por ordem judicial e com possibilidade de acompanhamento pelas partes; não atribuir ao§3 regra inventada de valoração. Não destruir nem pedir destruição prematura de material necessário ao contraditório. Em interceptações conferir também regime específico de inutilização e preservação dos elementos úteis.
5. Em confissão extrajudicial, analisar voluntariedade, informação de direitos, formalização, registro, local e assistência, e conferir o AREsp2123334/MG e seus limites temporais e de valoração. Não tratar relato informal como prova válida automaticamente nem admitir contornar inadmissibilidade pelo testemunho de quem colheu a confissão. No recorte temporal de incidência das teses do AREsp2123334/MG, mesmo a confissão extrajudicial admissível serve apenas à obtenção de provas e não pode fundamentar condenação; não transformar corroboração em autorização para esse uso condenatório. Separadamente, a confissão judicial exige confronto e apoio nas demais provas, conforme CPP197. Verificar a modulação para fatos posteriores estabelecida no acórdão, com data do fato, marco e jurisprudência aplicável expressamente registrados; não transportar as teses automaticamente a fatos anteriores.
6. Redigir pedidos individualizados de declaração de ilicitude e desentranhamento da prova originária e das derivadas efetivamente contaminadas; especificar consequências sobre atos/decisão e conjunto remanescente, sem anulação automática de todo processo. Não aplicar impedimento automático do julgador apenas pelo contato com prova, considerando a declaração de inconstitucionalidade do157§5.
7. Conferir momento, via e limites de cognição e preclusão pertinentes; não prometer arguição irrestrita a qualquer tempo. Identifique diligências de acesso e preservação necessárias. Cite somente legislação e decisões oficiais conferidas, com vigência e pertinência temporal, sem inventar precedentes.

## Dicas

• Não confunda desentranhamento (157caput) com inutilização posterior nas condições do§3.
• Avalie fonte independente e nexo causal de verdade, inclusive cadeias mediatas; não negar exceções por comando de modelo.
• Pedido deve distinguir obtenção ilícita de mera fragilidade/confiabilidade e demonstrar consequências concretas.
• Acesso defensivo a elementos documentados deve ser avaliado segundo SV14 e regime do procedimento, não condicionado genericamente ao fim de todo sigilo.
• Confissão exige exame das garantias e jurisprudência atual; ausência de violência alegada não valida qualquer confissão informal.
• No âmbito temporal do AREsp2123334/MG, confissão extrajudicial admissível é meio de obtenção de provas, não fundamento condenatório; corroboração da confissão judicial é análise distinta (CPP197).

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
