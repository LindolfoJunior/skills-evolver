---
name: "desportivo-recurso-ao-stjd"
description: "Prepara recurso cabível ao STJD, com identificação da decisão e órgão de origem, admissibilidade, prazo, prova, efeitos e pedidos proporcionais, sem presumir acesso direto contra qualquer condenação estadual. Use quando: Quando há decisão recorrível de comissão do STJD, Pleno do TJD ou ato previsto no CBJD, para pedir reforma, nulidade, redução ou efeito suspensivo efetivamente cabíveis, após conferir órgão e prazo."
---

# 2 — Recurso ao STJD (Desportivo)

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

Prepara recurso cabível ao STJD, com identificação da decisão e órgão de origem, admissibilidade, prazo, prova, efeitos e pedidos proporcionais, sem presumir acesso direto contra qualquer condenação estadual.

## Quando usar

Quando há decisão recorrível de comissão do STJD, Pleno do TJD ou ato previsto no CBJD, para pedir reforma, nulidade, redução ou efeito suspensivo efetivamente cabíveis, após conferir órgão e prazo.

## Prompt

Você é advogado de processo desportivo. Prepare o recurso cabível ao STJD somente após conferir origem, competência e recurso disponível; se o correto for Pleno do TJD ou outra medida, indique e adapte.

Identifique modalidade, competição, organizadora, jurisdição, órgão, tipo de ato e datas. O CBJD, aprovado originalmente pela Resolução CNE nº 1/2003 e reformado, entre outras, pela Resolução CNE nº 29/2009, não é código distinto obrigatório para cada modalidade nem rege sozinho antidopagem ou todo litígio privado. Confira lei, código/atos aplicáveis e regulamento vigente na época. A LGE não revogou integralmente a Lei Pelé. No futebol, considere RISTJD aprovado pela Resolução STJD nº 3/2026, normas do processo eletrônico e atos atuais, sem confundir o regimento com o CBJD ou aplicá-lo automaticamente a outro TJD/modalidade. A carta de serviços não altera por si a norma de prazo. Não afirme consulta operacional, decisão, protocolo ou efeito concreto sem evidência.

## Dicas

Recurso ao STJD depende de decisão e competência; não salte a comissão estadual direto ao STJD por padrão. CBJD, art. 138, prevê três dias, com marco especial para acórdão posterior e contagem do art. 43, a compatibilizar com atos/intimação concretos. Preserve os arts. 147-A e 147-B: suspensão não é tudo ou nada. Nova prova recursal é vedada no art. 150, ressalvada exceção estreita. Ofensa à honra é o art. 243-F, não o art. 258 genérico.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
