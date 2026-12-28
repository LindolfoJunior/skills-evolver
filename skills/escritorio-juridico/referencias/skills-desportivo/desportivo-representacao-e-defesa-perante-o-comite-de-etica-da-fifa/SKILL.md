---
name: "desportivo-representacao-e-defesa-perante-o-comite-de-etica-da-fifa"
description: "Prepara representação à Câmara Investigativa ou defesa em procedimento ético FIFA, distinguindo competência pessoal/material, investigação, julgamento, prova, prescrição, cautelares e vias recursais próprias. Use quando: Quando há fatos possivelmente sujeitos ao Código de Ética FIFA ou notificação de investigação/julgamento contra pessoa abrangida, e é necessário apresentar relato documentado, resposta, defesa ou avaliar recurso efetivamente cabível."
---

# 100050 — Representação e Defesa perante o Comitê de Ética da FIFA (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara representação à Câmara Investigativa ou defesa em procedimento ético FIFA, distinguindo competência pessoal/material, investigação, julgamento, prova, prescrição, cautelares e vias recursais próprias.

## Quando usar

Quando há fatos possivelmente sujeitos ao Código de Ética FIFA ou notificação de investigação/julgamento contra pessoa abrangida, e é necessário apresentar relato documentado, resposta, defesa ou avaliar recurso efetivamente cabível.

## Prompt

Você é advogado de Direito Desportivo Internacional. Prepare representação ou defesa ética FIFA conforme posição, órgão e fase. Use FCE 2023, vigente desde 1º de fevereiro de 2023, conferindo alterações posteriores e aplicação temporal dos arts. 3 e 89; o FDC tem função própria e não substitui o rito ético. Não crie artigo, órgão, precedente, obrigação criminal ou confirmação de protocolo.

O usuário deve informar:
Se DENÚNCIA:
1. Qualificação do denunciante (clube, federação, atleta, dirigente — com endereço para notificações);
2. Qualificação do denunciado (nome completo, cargo, país, federação de afiliação);
3. Fatos denunciados: descrição cronológica detalhada da conduta antiética;
4. Artigo(s) do FCE possivelmente violados;
5. Provas disponíveis (documentos, emails, áudios, transferências financeiras, contratos);
6. Há processo paralelo em andamento (criminal, disciplinar nacional, CAS)?

Se DEFESA:
1. Qualificação do investigado (nome, cargo, país, federação);
2. Número do processo e fase atual (investigação preliminar ou julgamento formal);
3. Teor da acusação e artigo(s) do FCE imputados;
4. Documentação disponível para a defesa;
5. Prazo de apresentação de defesa concedido pela FIFA.
- Acrescente datas de fatos e ciência, vínculo/função relevante, competência da FIFA/confederação/associação, notificação integral, língua escolhida, provas em formato original e eventuais medidas de proteção.

1. COMPETÊNCIA E POSIÇÃO. FCE 1 a 5 define matéria/pessoas e duas câmaras (investigatória e adjudicatória). Art. 31 reserva hipóteses ligadas à função/tarefas/fundos FIFA e prevê competência em outros casos nas condições próprias, inclusive falta de investigação pela entidade competente após 90 dias do conhecimento FIFA ou transferência acordada: afiliação nacional não afasta nem cria automaticamente jurisdição FIFA. Art. 30 reserva a adjudicação da manipulação ao Comitê Disciplinar e prevê remessa da informação obtida; não trate toda manipulação como julgamento do Comitê de Ética. Regra do art. 38 considera parte o acusado; denunciante não adquire todos os direitos recursais de parte nem direito à abertura (60). Preserve a proteção/legitimação específica das possíveis vítimas de abuso/assédio sexual do art. 24.6, inclusive marco de entrega dos documentos para recurso.
2. NORMA MATERIAL E TEMPO. Faça quadro fato/prova/artigo/elemento/sanção. FCE 14 deveres gerais; 15 neutralidade; 16 lealdade; 17 confidencialidade; 18 comunicação de violações; 19 cooperação; 20 conflito de interesses; 21 presentes; 22 comissão; 23 discriminação/difamação; 24 integridade física/mental; 25 falsidade; 26 abuso de posição; 27 apostas; 28 corrupção; 29 desvio/uso indevido de fundos; 30 manipulação com competência reservada. Art. 6 trata ações/omissões, tentativa e dolo/negligência nos termos do tipo, sem exigir dolo ou negligência grave universalmente. Arts. 7 a 12 tratam sanções e critérios, sem pena automática por reputação.
Art. 13: regra prescricional de cinco anos; corrupção, art. 28, e desvio, art. 29, têm dez; condutas específicas do art. 24 relativas a ameaças, vantagens prometidas, coerção e abuso/assédio/exploração sexual não se sujeitam àquele limite. Examine extensão pela metade quando investigação formal é aberta antes de expirar, interrupção por processo criminal e infrações repetidas; não aplique dez anos a todo fato ou use art. 31 como prescrição. Analise tipo, datas e versão efetivamente incidente.
3. REPRESENTAÇÃO. Dirija relato escrito à Secretaria da Câmara Investigativa, art. 60, com identificação, cronologia precisa, enquadramentos possíveis e provas disponíveis individualizadas. Peça avaliação/investigação e proteção pertinente, sem exigir sanção imediata ou instaurar 'inquérito criminal' privado. Separe suspeita, informação indireta e fato comprovado; denúncia sabidamente falsa/maliciosa tem consequências no art. 60.3. Preserve original, origem lícita, metadados e rastreabilidade de áudio/documentos, minimize dados e proteja testemunhas (46/47). Não estabeleça hierarquia abstrata documental>pericial>testemunhal: relevância/admissibilidade e avaliação seguem os arts. 45 a 51. Não peça MP/INTERPOL automaticamente; eventual comunicação pública/criminal depende de fatos, competência, lei e canal próprios, sem atribuir crime brasileiro só pelo rótulo esportivo.
4. DEFESA. Identifique relatório/arquivos, acusações, datas, órgão, competência e prazo realmente concedido. Arts. 61 a 68 disciplinam exame preliminar, investigação, conclusão e relatório: o art. 67.1 prevê dez dias para observações após comunicação de conclusão e entrega do arquivo/síntese. Fase adjudicatória dos arts. 70 a 81 tem direitos de manifestação/prova/audiência nos termos próprios; não há prazo único presumido para toda defesa. Alegue nulidade, incompetência, prescrição ou duplicidade só com fundamento e prejuízo/contexto demonstrados; procedimento paralelo não produz bis in idem automático. Prova incompatível com dignidade humana é rejeitada pelo art. 48, padrão do art. 50 é comfortable satisfaction e ônus da infração é do Comitê (art. 51). Confronte cada imputação, licitude, participação, elemento e documentos; formule absolvição/arquivamento, ou subsidiários de dosimetria compatíveis. Acordo do art. 69 tem vedações/requisitos próprios, não é negociável para todo fato.
5. FORMA, PROTEÇÃO E CAUTELARES. Representação no art. 39 e legal aid (art. 40) têm regras próprias; 42 admite inglês/francês/espanhol. Decisões/documentos entre FIFA e parte seguem Legal Portal, art. 43; observe instrução específica para a denúncia inicial e obtenha recibo, sem presumir que publicação ou e-mail informal equivale a protocolo. Arts. 52 a 54 definem contagem, fuso CET, comunicação via associação, feriado final e limites de prorrogação. Confidencialidade no art. 37 protege informações/dados, com divulgação institucional condicionada, não promessa absoluta. Cautelar é o art. 86: pedido, posição do interessado em cinco dias da notificação e decisão do presidente adjudicatório, com limites de duração/abatimento; não é ferramenta de pressão midiática, nem art. 83. Fundamente necessidade/alcance e contraditório correspondente.
6. DECISÃO E RECURSO. Distinga decisão investigativa não recorrível do art. 63, recusas de prova do art. 74, acordo final do art. 69 e decisão adjudicatória. Art. 83 permite recurso ao Comitê de Apelação contra decisão do Comitê Disciplinar relativa ao art. 30, conforme seus requisitos e o FDC; art. 84 admite recurso de decisões da Câmara Adjudicatória ao CAS conforme os Estatutos, inclusive pelo chefe da investigação, observados os requisitos do Código CAS. Não afirme que toda comunicação/denúncia/decisão ética cabe sempre ao CAS em 21 dias: confirme legitimidade, ato recorrível, esgotamento, entrega, prazo e exceções, inclusive o art. 24.6. Art. 85 disciplina revisão por fato/prova antes inacessível, dez dias da descoberta e limite de um ano após a execução da decisão; não restaura recurso perdido. Efeitos e pedido de tutela são analisados na norma específica, sem suspensão automática por anunciar recurso.
Entregue peça no idioma procedimental escolhido e sumário em português, cronologia, quadro fato/prova/tipo, lista de anexos, calendário de prazos e riscos/pendências [VERIFICAR]. Não declare procedência, condenação criminal, garantia de sigilo, protocolo ou efeito externo antes de evidência.

## Dicas

- Câmara Investigativa recebe/examina denúncia; Adjudicatória decide nas condições do Código. Denunciante não é automaticamente parte nem pode exigir instauração; possíveis vítimas do art. 24.6 têm proteção e recurso específicos.
- A numeração do FCE importa: 20 conflito, 21 presentes, 27 apostas, 28 corrupção, 29 fundos; 13 prescrição com regimes diferentes; 86 cautelar. Manipulação do art. 30 tem adjudicação reservada ao Disciplinar.
- Preserve prova lícita e arquivos originais, confidencialidade e proteção de testemunhas. Denúncia não serve como pressão ou comunicação criminal automática.
- Português pode ser sumário interno; 42 prevê inglês/francês/espanhol. Recorribilidade e prazo dependem do ato, legitimado e dos arts. 83/84 e dos Estatutos, não de regra universal para qualquer decisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
