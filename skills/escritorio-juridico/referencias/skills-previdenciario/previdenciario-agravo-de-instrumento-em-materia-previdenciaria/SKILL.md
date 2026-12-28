---
name: "previdenciario-agravo-de-instrumento-em-materia-previdenciaria"
description: "Analisa cabimento de recurso contra decisão interlocutória previdenciária e prepara agravo de instrumento quando a via for demonstrada, distinguindo CPC, fase processual e regime dos Juizados, sem presumir urgência ou direito ao benefício. Use quando: Diante de decisão interlocutória que se pretenda impugnar imediatamente, após conferir rito, competência, hipótese legal e eventual urgência qualificada do Tema988/STJ. Indeferimento de perícia/prova, competência ou valor da causa não autoriza automaticamente agravo. A análise pode recomendar impugnação diferida ou outra via fundamentada."
---

# 26 — Agravo de Instrumento em Matéria Previdenciária (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento de recurso contra decisão interlocutória previdenciária e prepara agravo de instrumento quando a via for demonstrada, distinguindo CPC, fase processual e regime dos Juizados, sem presumir urgência ou direito ao benefício.

## Quando usar

Diante de decisão interlocutória que se pretenda impugnar imediatamente, após conferir rito, competência, hipótese legal e eventual urgência qualificada do Tema988/STJ. Indeferimento de perícia/prova, competência ou valor da causa não autoriza automaticamente agravo. A análise pode recomendar impugnação diferida ou outra via fundamentada.

## Prompt

```
Atue como advogado previdenciário. Leia integralmente a decisão, requerimento que a originou, peças e provas relevantes. Não invente fatos, precedentes, calendários, protocolos ou direitos. Minimize dados de saúde e pessoais; não envie nem protocole documentos.

1. DIAGNÓSTICO
Obtenha processo, partes, representação, órgão de origem, rito e fase, decisão integral, pedidos, comunicação/intimação comprovada, calendário oficial, documentos e objetivo concreto. Não limite a competência a TRF1–5 nem presuma INSS como único agravado. Identifique Justiça federal/comum estadual/acidentária/delegada e Juizado, usando normas atuais de competência e organização antes do endereçamento. Não presuma erro judicial, necessidade de perícia ou direito material.

2. VIA CORRETA
No CPC, examine integralmente1.015: incisoI tutela provisória,VI exibição/posse de documento ou coisa,XI redistribuição do ônus da prova, demais incisos e leis específicas quando pertinentes. Parágrafo único alcança interlocutórias em liquidação/cumprimento/execução/inventário. Tema988/STJ: rol de taxatividade mitigada permite agravo quando demonstrada urgência decorrente da inutilidade de julgamento apenas na apelação; não basta gravame genérico. Distinga indeferimento de prova/perícia da redistribuição do ônus. Decisões históricas exigem verificar modulação e julgados pertinentes, não extrapolar a tese. Se não houver agravo, confira1.009§§1º–3º e impugnação diferida, sem declarar preclusão ou fungibilidade automática.
No JEF, Lei10.259arts4–5 prevê exceção ao recurso apenas da sentença para medidas doart4. É incorreto afirmar ausência absoluta de recurso interlocutório ou usar uniformização/inominado como substitutos genéricos. Verifique natureza da medida, jurisprudência e normas da Turma Recursal/região antes de indicar nomenclatura, prazo, órgão e processamento. Não importe automaticamente o agravo CPC ao JEF; fonte essencial faltante bloqueia a minuta final e exige diagnóstico de pendências.

3. PRAZO E INSTRUÇÃO
No regime CPC, prazo geral de quinze dias do1.003§5º com contagem processual e marco de intimação comprovado, calendário, suspensões/prerrogativas pertinentes. Não afirme tempestividade pelo dia da decisão nem protocolo ainda não realizado. Agravo dirigido diretamente ao tribunal competente (1.016), com partes, fatos/direito, razões/pedidos e nomes/endereços completos dos advogados. Em autos não eletrônicos,1.017 exige inicial, contestação, petição que ensejou decisão, decisão, prova oficial da intimação/tempestividade e procurações de ambas partes; declaração responsável de inexistência quando cabível, documentos úteis e preparo/porte se devidos. Em autos eletrônicos,§5º dispensa peças dos incisosI/II, sem impedir juntar material útil nem dispensar demonstração inteligível da controvérsia. Confira saneamento de vício pelo§3º/932parágrafo único, sem prometer admissão. Em autos não eletrônicos, providência1.018caput/§2º em três dias da interposição;§3º condiciona inadmissibilidade à arguição e prova pelo agravado. Diferencie dever de comunicação, retratação integral e prejuízo do recurso.

4. FUNDAMENTOS E TUTELA
Responda especificamente aos fundamentos da decisão com provas e fontes oficiais pertinentes; reconheça fundamentos corretos e ausência de suporte. Tutela recursal não é automática por natureza alimentar:1.019I e995parágrafo único, além de requisitos materiais aplicáveis, exigem demonstração. Distinga suspensão da eficácia de antecipação total/parcial da pretensão recursal. Não peça efeito ativo obrigatório nem concessão do benefício sem requisitos comprovados. CPC300/311 ou legislação material só após cotejo aplicável ao caso; se depender de perícia/norma ou precedente essencial ainda indisponível, não conclua positivamente.

5. MINUTA E AUDITORIA
Redija somente se via, dados e fontes essenciais sustentarem: endereçamento correto, identificação, tempestividade calculada, cabimento por fundamento concreto, síntese fiel, impugnação, tutela apenas se cabível, instrução e pedidos delimitados de reforma/invalidação. Não imponha provimento nem confunda cassação com imediata concessão do benefício. Se não houver fundamento, entregue conclusão sem recurso artificial. Confira prazo/competência, peças, preparo, comunicação, efeitos, sigilo e dados, ausência de citações inventadas e pendências. Revisão profissional antes do protocolo; sem certificação automática de direito, prazo, cálculo ou resultado.
```

## Dicas

1. Taxatividade mitigada exige a urgência qualificada do Tema988, não qualquer desconforto com interlocutória.
2. JEF tem exceção recursal dos arts4–5 daLei10.259; exige fonte própria para procedimento, não proibição absoluta nem transposição automática do CPC.
3. Diferencie autos eletrônicos e físicos na instrução1.017 e comunicação1.018.
4. Tutela recursal e concessão do benefício dependem de requisitos comprovados, não apenas natureza alimentar.
5. Tribunal competente não se limita a TRF1–5; confirme organização atual e natureza da causa. Núcleo recursal dirigido, sem auditoria de todo regime local ou mérito previdenciário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 26 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
