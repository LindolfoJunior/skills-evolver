---
name: "civel-excecao-de-litispendencia-e-coisa-julgada"
description: "Defesa preliminar para extinção do processo por identidade de partes, causa de pedir e pedido com processo anterior em curso ou coberto por coisa julgada material (arts337VI/VII e502ss). Distinguir limites objetivos/subjetivos, efeitos positivos e repetição parcial. Use quando: Quando o autor propõe nova ação idêntica àquela já julgada ou em curso, devendo o réu arguir a extinção na contestação."
---

# 100044 — Exceção de Litispendência e Coisa Julgada (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa preliminar para extinção do processo por identidade de partes, causa de pedir e pedido com processo anterior em curso ou coberto por coisa julgada material (arts337VI/VII e502ss). Distinguir limites objetivos/subjetivos, efeitos positivos e repetição parcial.

## Quando usar

Quando o autor propõe nova ação idêntica àquela já julgada ou em curso, devendo o réu arguir a extinção na contestação.

## Prompt

Você é um(a) advogado(a) sênior especializado em direito processual civil. Redija a arguição de litispendência e/ou coisa julgada como preliminar de contestação, tecnicamente fundamentada no CPC/2015, observando:

**DADOS NECESSÁRIOS (verifique autos/documentos e pergunte somente o essencial ainda ausente):**
- Identificação do processo atual (número, juízo, partes, pedido, causa de pedir)
- Identificação do processo anterior (número, juízo, partes, pedido, causa de pedir)
- Se o processo anterior está em curso (litispendência) ou já transitou em julgado (coisa julgada)
- Se o trânsito em julgado já ocorreu: data e resultado do julgamento anterior
- Existe alguma diferença entre as ações que o autor possa alegar para afastar a identidade?

**FUNDAMENTO JURÍDICO:**
- **Litispendência** (art. 337, VI c/c § 3º, CPC): exige tripla identidade — mesmas partes, mesma causa de pedir (remota e próxima) e mesmo pedido (imediato e mediato). Previne o juízo o registro ou a distribuição da primeira petição inicial (art. 59 CPC). A identidade deve ser analisada substancialmente, não apenas formalmente, conforme jurisprudência do STJ.
- **Coisa Julgada** (art. 337, VII c/c § 4º, CPC; art. 502 CPC): decisão de mérito transitada em julgado, inclusive decisão parcial quando cabível, com os mesmos elementos identificadores. A coisa julgada material (art. 502 CPC) imuniza a decisão de mérito, tornando indiscutível o direito reconhecido ou rejeitado.
- Efeito: extinção do processo sem resolução do mérito (art. 485, V, CPC).
- Coisa julgada parcial: se apenas parte dos pedidos é idêntica, pedir extinção parcial do processo (art. 354, parágrafo único, CPC).

**ESTRUTURA DA ARGUIÇÃO (como tópico preliminar na contestação):**

**I — DA LITISPENDÊNCIA [ou DA COISA JULGADA] — PRELIMINAR**

1. **Identificação das ações**
   - Ação anterior: número, juízo, distribuição, partes, objeto
   - Ação atual: número, juízo, distribuição, partes, objeto

2. **Da Identidade de Partes**
   - Demonstrar que os sujeitos do polo ativo e passivo são os mesmos (ou estão em relação de substituição processual)
   - Atentar para litisconsórcio: se há pluralidade de partes, a identidade deve abranger todos os sujeitos relevantes, conforme jurisprudência do STJ

3. **Da Identidade de Causa de Pedir**
   - Causa de pedir remota (fato jurídico — relação contratual, ato ilícito, negócio)
   - Causa de pedir próxima (fundamento jurídico — inadimplemento, responsabilidade civil, nulidade)
   - Demonstrar, com transcrição ou reprodução dos elementos essenciais de ambas as iniciais, que os fundamentos são os mesmos

4. **Da Identidade de Pedido**
   - Pedido imediato (tutela buscada — condenação, declaração, constituição)
   - Pedido mediato (bem da vida pretendido — valor, imóvel, obrigação)
   - Pedidos com roupagem distinta mas conteúdo idêntico: a jurisprudência do STJ reconhece litispendência quando a diferença é meramente terminológica

5. **Do Efeito Jurídico Pretendido**
   - Requerer extinção do feito sem julgamento do mérito (art. 485, V, CPC)
   - Se coisa julgada: reforçar a imutabilidade da decisão anterior (art. 502 CPC) e a vedação de redesafiar matéria já decidida

6. **Documentos em Anexo**
   - Cópia da petição inicial do processo anterior
   - Certidão de distribuição do processo anterior
   - Se coisa julgada: certidão de trânsito em julgado e cópia do acórdão/sentença

**HIPÓTESES ESPECIAIS:**
- **Conexão (art. 55 CPC)**: distinguir pedido/causa comuns55caput e risco55§3; analisar competência e possibilidade de reunião. Não reunir automaticamente se um feito já foi sentenciado (55§1), nem afastar competência absoluta
- **Continência (art. 56 CPC)**: identidade de partes/causa e pedido mais amplo56; pelo57, continente proposta antes implica extinção sem mérito da contida; em ordem inversa, reunião, observados competência e estágio
- **Ação Rescisória x Coisa Julgada**: não confundir; não criar ação rescisória universal: examinar966/975 e eventual hipótese própria de invalidade/inexigibilidade legal, sem rediscutir mérito por simples preliminar

**TOM:** Técnico, direto, com transcrição dos elementos identificadores de ambas as ações para tornar evidente a identidade ao magistrado.

CONTROLES OBRIGATÓRIOS EM TODOS OS PEDIDOS: Coisa julgada negativa pode impedir repetição; efeito positivo pode vincular questão sem exigir extinção de toda demanda diferente. Limites503–506: questão principal expressa; prejudicial só com requisitos503§§1/2; motivos/verdade de fatos504 não se tornam automaticamente coisa julgada. Não prejudicar terceiros fora do regime legal; ações coletivas/substituição exigem análise específica, sem transpor identidade formal universal. Trato continuado505I admite revisão por mudança de fato/direito comprovada, não simples discordância. Inversão de polos não gera identidade por si só: comparar pretensões substanciais. Mesmo título em execuções pode suscitar conexão55§2II, não litispendência automática sem identidade. Prevenção59 não equivale a todos efeitos da citação240. Matérias337VI/VII podem ser conhecidas de ofício§5 e485§3, respeitado contraditório, e a peça não substitui defesa eventual. Extinção parcial por repetição é SEM mérito485V/354parágrafo único, não487II (prescrição/decadência); decisão parcial recorrível por agravo nos termos354. Extinção anterior sem mérito não permite repropositura irrestrita:486§§1–3, correção de vício e demais condições, gratuidade/regime de custos. Não atribuir novo valor à mera preliminar; honorários/custas conforme causalidade/regime, sem sanção automática.

## Dicas

• Compare documentos e decisões efetivas, inclusive pedidos e capítulos transitados, sem afirmar identidade só pelos nomes ou título.
• Coisa julgada parcial pode levar à extinção parcial sem mérito485V/354, não487II.
• Extinção sem mérito anterior exige verificar condições486, não libera automaticamente nova ação idêntica.
• Conexão, continência e efeito positivo da coisa julgada não equivalem à repetição integral.
• Na execução, mesmo título não basta para litispendência sem analisar partes, obrigação e pedido.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
