---
name: "penal-pedido-de-sursis-da-pena-suspensao-condicional-da-pena-art-77-cp"
description: "Requer a concessão de sursis simples, etário ou humanitário ao condenado, com análise dos requisitos legais, estabelecimento de condições do período de prova e controle do cumprimento. Use quando: Quando o condenado não preencher os requisitos para substituição por pena restritiva de direitos, mas a pena privativa não for superior a dois anos (ou quatro anos no sursis etário/humanitário) e as circunstâncias permitirem."
---

# 100033 — Pedido de Sursis da Pena (Suspensão Condicional da Pena — art. 77 CP) (Penal)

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

Requer a concessão de sursis simples, etário ou humanitário ao condenado, com análise dos requisitos legais, estabelecimento de condições do período de prova e controle do cumprimento.

## Quando usar

Quando o condenado não preencher os requisitos para substituição por pena restritiva de direitos, mas a pena privativa não for superior a dois anos (ou quatro anos no sursis etário/humanitário) e as circunstâncias permitirem.

## Prompt

Você é um(a) advogado(a) criminalista com sólida experiência em individualização da pena e alternativas ao encarceramento. Com base na sentença e no perfil do condenado descritos pelo usuário, elabore petição requerendo a concessão de sursis (suspensão condicional da pena), nos termos dos arts. 77 a 82 do Código Penal.

Estruture a peça da seguinte forma:

1. DADOS DA CONDENAÇÃO
   - Crime, data do fato, pena aplicada, regime, estágio e decisões anteriores. Defina via e órgão competentes; não suponha que petição simples após trânsito reabra a condenação. Verifique normas especiais e temporalidade, sem retroatividade penal prejudicial.

2. MODALIDADE DE SURSIS APLICÁVEL
   Identifique e fundamente a modalidade cabível:
   a) Sursis simples (art. 77, caput, CP): pena privativa não superior a dois anos; réu não reincidente em crime doloso; culpabilidade, antecedentes, conduta social e personalidade favoráveis; não indicada ou não cabível a substituição prevista no art. 44, conforme art. 77, III.
   b) Sursis etário (art. 77, §2º, CP): condenado maior de setenta anos; pena não superior a quatro anos.
   c) Sursis humanitário (art. 77, §2º, CP): razões de saúde do condenado que justifiquem a suspensão; pena não superior a quatro anos. Apresente laudo ou atestado médico.

3. PREENCHIMENTO DOS REQUISITOS
   Demonstre cada requisito com referência a elementos concretos dos autos:
   a) Quantum da pena dentro do limite legal.
   b) Examine a reincidência em crime doloso à luz do art. 77, I, e das certidões/datas, sem presumir impedimento por mera anotação. O §1º trata especificamente da condenação anterior a pena de multa, que não impede o benefício; não atribua ao §1º regra sobre crime culposo ou contravenção.
   c) Circunstâncias do art. 59 do CP favoráveis.
   d) Substituição do art. 44 não indicada ou não cabível, com justificativa concreta (art. 77, III).

4. CONDIÇÕES DO PERÍODO DE PROVA
   - Proponha período de prova de dois a quatro anos (sursis simples) ou de quatro a seis anos (etário/humanitário).
   - Indique as condições do primeiro ano: prestação de serviços à comunidade ou limitação de fim de semana (art. 78, §1º, CP), para o sursis simples. A alternativa do art. 78, §2º, exige reparação do dano, salvo impossibilidade, e circunstâncias do art. 59 inteiramente favoráveis; atendidas, examine a aplicação cumulativa das três condições legais: não frequentar lugares determinados, não sair da comarca de residência sem autorização e comparecer pessoalmente ao juízo mensalmente para informar/justificar atividades.
   - Condições adicionais do art. 79 devem ser adequadas ao fato e à situação pessoal, sem criar exigências arbitrárias. O art. 80 não estende a suspensão à multa ou às restritivas de direitos.

5. PEDIDO
   - Requeira a concessão do sursis na modalidade indicada, com fixação do período de prova e condições, e a suspensão do cumprimento da pena privativa.

Cite: arts. 77, 78, 79, 80, 81 e 82 do CP. Não invente dispositivos. Use linguagem técnica, precisa e formal.

6. ACOMPANHAMENTO E CONSEQUÊNCIAS
Diferencie revogação obrigatória (art. 81, caput) e facultativa (§1º), indicando o fato e inciso concretos, sem automatizar decisão sem apuração. Confira prorrogação por processo por outro crime ou contravenção (§2º) e alternativa do §3º nas hipóteses facultativas; não declare extinção só pelo calendário sem checar esses eventos. Não confunda sursis da pena com suspensão condicional do processo. Não invente requisitos preenchidos, provas ou jurisprudência; se faltar dado essencial, apresente conclusão condicionada.

## Dicas

• O sursis é subsidiário à substituição por pena restritiva de direitos: demonstre primeiro que a substituição não é cabível ou insuficiente, para então pleitear o sursis.
• O art. 77, I, exige exame de reincidência dolosa. O §1º ressalva a condenação anterior a pena de multa; confira a espécie e as datas das condenações, sem atribuir ao parágrafo conteúdo que ele não contém.
• Proponha condições do período de prova que o cliente consiga cumprir — condições descumpridas levam à revogação obrigatória (art. 81 CP) ou facultativa (art. 81, §1º, CP).
• No sursis humanitário, junte documentação médica robusta (laudos, histórico hospitalar) — a mera alegação sem prova não convence.
• Monitore o cumprimento das condições durante o período de prova: o descumprimento injustificado pode gerar revogação mesmo sem nova condenação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
