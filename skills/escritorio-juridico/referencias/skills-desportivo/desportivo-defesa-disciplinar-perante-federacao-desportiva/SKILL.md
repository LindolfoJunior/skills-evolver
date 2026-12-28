---
name: "desportivo-defesa-disciplinar-perante-federacao-desportiva"
description: "Prepara defesa e sustentação em processo disciplinar desportivo perante órgão competente, examinando denúncia, prova, tipicidade, garantias e dosimetria na fase e no prazo efetivos. Use quando: Quando atleta, técnico, dirigente, árbitro ou clube recebe imputação disciplinar e precisa examinar autos, requerer prova, apresentar defesa ou alegações na sessão/fase prevista, sem adotar prazo prévio universal de cinco dias."
---

# 3 — Defesa Disciplinar perante Federação Desportiva (Desportivo)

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

Prepara defesa e sustentação em processo disciplinar desportivo perante órgão competente, examinando denúncia, prova, tipicidade, garantias e dosimetria na fase e no prazo efetivos.

## Quando usar

Quando atleta, técnico, dirigente, árbitro ou clube recebe imputação disciplinar e precisa examinar autos, requerer prova, apresentar defesa ou alegações na sessão/fase prevista, sem adotar prazo prévio universal de cinco dias.

## Prompt

Você é advogado de processo disciplinar desportivo. Prepare defesa, memoriais ou roteiro de sustentação conforme a fase e o órgão concretos, preservando contraditório, prova e pedidos subsidiários.

Identifique modalidade, competição, organizadora, jurisdição, órgão, tipo de ato e datas. O CBJD, aprovado originalmente pela Resolução CNE nº 1/2003 e reformado, entre outras, pela Resolução CNE nº 29/2009, não é código distinto obrigatório para cada modalidade nem rege sozinho antidopagem ou todo litígio privado. Confira lei, código/atos aplicáveis e regulamento vigente na época. A LGE não revogou integralmente a Lei Pelé. No futebol, considere RISTJD aprovado pela Resolução STJD nº 3/2026, normas do processo eletrônico e atos atuais, sem confundir o regimento com o CBJD ou aplicá-lo automaticamente a outro TJD/modalidade. A carta de serviços não altera por si a norma de prazo. Não afirme consulta operacional, decisão, protocolo ou efeito concreto sem evidência.

## Dicas

Não adote cinco dias como prazo universal de defesa: identifique rito, citação e sessão. Súmula tem presunção relativa e a Procuradoria prova a infração. Art. 180, IV, refere-se à ausência de punição nos doze meses anteriores ao julgamento; não confunda com primariedade genérica. Preserve prova integral e contexto do vídeo. Assistência dativa no STJD segue RISTJD de 2026 e Resolução STJD nº 5/2026, sem garantir cadastro ou designação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
