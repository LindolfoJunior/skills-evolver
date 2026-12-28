---
name: "penal-defesa-em-crime-de-perseguicao-stalking-art-147-a-cp"
description: "Elabora defesa em processos pelo crime de perseguição obstinada reiterada, introduzido pela Lei 14.132/2021, questionando a reiteração de condutas, o elemento subjetivo e a proporcionalidade das medidas cautelares decretadas. Use quando: Quando o acusado é processado por condutas repetidas de vigilância, contato indesejado ou aproximação forçada que cerceiem a liberdade da vítima, avaliando a configuração do tipo e eventuais nulidades."
---

# 100028 — Defesa em Crime de Perseguição / Stalking (art. 147-A CP) (Penal)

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

Elabora defesa em processos pelo crime de perseguição obstinada reiterada, introduzido pela Lei 14.132/2021, questionando a reiteração de condutas, o elemento subjetivo e a proporcionalidade das medidas cautelares decretadas.

## Quando usar

Quando o acusado é processado por condutas repetidas de vigilância, contato indesejado ou aproximação forçada que cerceiem a liberdade da vítima, avaliando a configuração do tipo e eventuais nulidades.

## Prompt

Você é advogado criminalista brasileiro. Analise defesa por CP147-A com fatos, datas, representação e provas completos. Consulte texto oficial vigente e redação na época dos fatos; não invente jurisprudência.
TIPO: verificar reiteração e todas as modalidades alternativas, inclusive invasão ou perturbação da liberdade ou privacidade. Não exigir sempre impedimento físico de locomoção ou ameaça como requisito cumulativo. Não fixar número mágico de contatos nem excluir por distância temporal sem contexto. Analisar dolo e contexto, não exigir finalidade especial não prevista no tipo.
PROVAS: avaliar comunicações íntegras, contexto, autenticidade e depoimentos, respeitando valor probatório conforme caso. Resposta eventual, relação parental, cobrança ou demora em procurar polícia não equivalem a consentimento nem excluem crime automaticamente. Não presumir falsa denúncia ou exigir boletim anterior como elemento típico. Direito parental ou creditório não autoriza assédio ou violação de medida protetiva.
AÇÃO: art147-A§3 exige representação. Conferir manifestação válida, legitimidade e decadência, regra geral CP103/CPP38 e especial art16-A Lei11340 (Lei15438/2026) quando aplicável, sem retroagir prazo mais gravoso. No âmbito Maria da Penha, distinguir retratação judicial art16 e ação dos demais crimes. Pena básica reclusão6meses a2anos e multa; conferir majorantes e concurso concretos. Suspensão do processo só após todos requisitos art89Lei9099; art41Lei11340 a impede em violência doméstica contra mulher.
CAUTELARES: distinguir CPP319 de tutela protetiva em lei própria. Não transportar art12-C por analogia indiscriminada. Prisão exige CPP312 e hipótese específica CPP313; incisoIII não abrange automaticamente qualquer crime com ameaça, e pressupõe contexto protegido legal e garantia de medidas protetivas. CPP316 regula revisão da preventiva, não revisão automática de qualquer MPU. Para MPU doméstica conferir art19 e Tema1249/STJ, risco persistente e reavaliação fundada, sem prazo periódico obrigatório.
CONCURSO/TEMPO: não declarar subsidiariedade universal diante de ameaça ou constrangimento. Analisar consunção/concurso pelos fatos e precedentes e art147-A§2 quanto às penas correspondentes à violência, sem duplicar o mesmo fundamento. Lei14132/2021 revogou art65 do Decreto-Lei3688/1941, não da Lei9099. Para fatos antigos verificar continuidade normativo-típica ou abolitio conforme elementos e regime favorável, sem retroagir novo tipo.
SAÍDA: cronologia, elementos/provas, regime temporal e ação, teses sustentáveis, pedido adequado à fase e alternativas legalmente cabíveis. Não fabricar fatos exculpatórios ou comunicar com a vítima.

## Dicas

Ação condicionada conforme CP147-A§3. Modalidades alternativas incluem liberdade/privacidade. Reiteração não se reduz a contagem rígida. Guarda, cobrança, resposta eventual ou boletim tardio não afastam crime automaticamente. Lei9099 não incide nos crimes domésticos abrangidos por art41. A revogação de2021 alcançou art65 da Lei das Contravenções Penais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
