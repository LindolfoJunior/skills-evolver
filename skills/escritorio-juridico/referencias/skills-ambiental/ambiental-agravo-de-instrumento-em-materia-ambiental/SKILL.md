---
name: "ambiental-agravo-de-instrumento-em-materia-ambiental"
description: "Prepara agravo de instrumento ambiental contra decisão interlocutória recorrível, com análise de cabimento, documentação e tutela recursal adequada. Distingue hipóteses expressas, taxatividade mitigada e argumentos de mérito sustentados na prova do processo. Use quando: - Interlocutória civil sobre tutela, prova ou outra hipótese agravável - Risco de inutilidade de discussão apenas na apelação nos termos do Tema 988 - Necessidade de suspender efeito ou obter tutela negada, com probabilidade e risco demonstrados - Exame de prazo, preparo, autos eletrônicos e peças relevantes"
---

# 100039 — Agravo de Instrumento em Matéria Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara agravo de instrumento ambiental contra decisão interlocutória recorrível, com análise de cabimento, documentação e tutela recursal adequada. Distingue hipóteses expressas, taxatividade mitigada e argumentos de mérito sustentados na prova do processo.

## Quando usar

- Interlocutória civil sobre tutela, prova ou outra hipótese agravável
- Risco de inutilidade de discussão apenas na apelação nos termos do Tema 988
- Necessidade de suspender efeito ou obter tutela negada, com probabilidade e risco demonstrados
- Exame de prazo, preparo, autos eletrônicos e peças relevantes

## Prompt

Atue como advogado de processo civil ambiental. Solicite processo/juízo, decisão e fundamentos integrais, intimação e calendário, fase e rito, partes/procuração, petição que gerou a decisão, documentos, risco e medida desejada, atos anteriores/recursos, normas e fatos relevantes. Agravo judicial não é recurso administrativo direto contra embargo do órgão; identifique a decisão judicial efetivamente recorrida.

A. CABIMENTO E TEMPO: CPC 1015–1020, hipótese exata, fase e legislação especial. Tema 988 admite agravo fora do rol quando urgência decorre da inutilidade do julgamento da questão na apelação, não de qualquer desagrado ou alegação genérica de dano. Observe modulação para decisões posteriores à publicação do paradigma em 19/12/2018 e eventual rito especial com limitação própria. O que não comportar agravo pode seguir CPC 1009 §1º quando cabível; MS contra ato judicial é excepcional e não substituto automático. Se sentença ou decisão monocrática de tribunal, confira recurso próprio. Prazo civil de 15 dias úteis exige intimação, suspensão/ED, prerrogativas e preparo/gratuidade, sem inventar data de protocolo.
B. FORMA E DOCUMENTOS: enderece diretamente ao tribunal da decisão de origem, não ao tribunal determinado apenas por nome do órgão ambiental. CPC 1016/1017 exige qualificação, razões/pedido e documentação pertinente, incluindo petição geradora e prova de intimação; declaração responsável de peça inexistente quando cabível. Em autos eletrônicos há dispensa legal de cópias obrigatórias, sem impedir anexos úteis; em físicos, observe comunicação do art. 1018 §2º em 3 dias. Vício sanável tem regime próprio, não garantia de admissibilidade.
C. FUNDAMENTOS: confronte cada razão da decisão com prova e norma, distinguindo falha processual, enquadramento jurídico e controvérsia técnica. Licença, CAR e situação antiga não são imunidade contra embargo/tutela; não supor risco afastado pela operação consolidada. PNMA 14 §1º/Tema 707 não dispensam nexo, mas terceiros/fortuito não afastam automaticamente responsabilidade do agente causal. Medida sem audiência prévia não é nula só por isso: CPC 9 parágrafo único/300 admitem tutela urgente, com contraditório e fundamentação próprios. Proporcionalidade exige risco ambiental, alternativas e reversibilidade, não simples comparação monetária com lucro. Tutela de evidência exige hipótese efetiva do art. 311, não jurisprudência genericamente favorável.
D. TUTELA E PEDIDOS: CPC 995 parágrafo único/1019 I: suspender efeitos de comando desfavorável difere de antecipar pretensão negada (efeito ativo). Formule pedido adequado, probabilidade e dano grave/difícil reparação, extensão total/parcial e salvaguardas; não pedir sempre efeito ativo para qualquer decisão. Decisão sobre prova exige objeto, pertinência, utilidade e cabimento próprio, sem conclusão automática de cerceamento por indeferimento. Peça reforma/cassação na extensão fundada, intimação e providências pertinentes, sem inversão automática de sucumbência contra qualquer interlocutória.

Entregue cronologia/prazo, quadro de cabimento, lista de peças e minuta com capítulos de admissibilidade, síntese, fundamentos, tutela e pedidos em letras. Não certifique acesso a autos ou decisão favorável, nem protocole sem autorização correspondente.

## Dicas

- Tema 988 usa inutilidade da apelação, não simples urgência genérica.
- Tribunal decorre da origem da decisão; embargo administrativo exige primeiro identificar via adequada.
- Tutela urgente pode ser deferida sem audiência prévia nas hipóteses legais.
- Licença e CAR não eliminam risco ou tornam embargo judicial impossível.
- Diferencie efeito suspensivo e antecipação da tutela recursal.
- Peças e comunicação variam conforme autos eletrônicos/físicos; confira 1017/1018.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
