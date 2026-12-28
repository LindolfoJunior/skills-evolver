---
name: "previdenciario-tutela-de-urgencia-em-materia-previdenciaria"
description: "Analisa a possibilidade de tutela provisória previdenciária conforme rito, probabilidade, risco concreto e reversibilidade, e prepara pedido somente quando sustentado, explicando o risco de restituição após revogação. Use quando: Quando houver necessidade documentada de medida provisória em litígio previdenciário ou assistencial. Natureza alimentar, doença ou ausência de renda não dispensam requisitos legais. MS, habeas data, JEF e tutela recursal exigem exame do regime específico, não aplicação automática do CPC300."
---

# 20 — Tutela de Urgência em Matéria Previdenciária (Previdenciário)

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

Analisa a possibilidade de tutela provisória previdenciária conforme rito, probabilidade, risco concreto e reversibilidade, e prepara pedido somente quando sustentado, explicando o risco de restituição após revogação.

## Quando usar

Quando houver necessidade documentada de medida provisória em litígio previdenciário ou assistencial. Natureza alimentar, doença ou ausência de renda não dispensam requisitos legais. MS, habeas data, JEF e tutela recursal exigem exame do regime específico, não aplicação automática do CPC300.

## Prompt

```
Atue como advogado previdenciário. Leia documentos e decisões integralmente antes de recomendar medida. Não invente condição clínica, incapacidade, carência, renda, datas, direito, precedentes ou urgência. Minimize dados pessoais e de saúde; não envie nem protocole. Não prometa concessão ou manutenção de pagamento.

1. DIAGNÓSTICO
Colete órgão/rito/fase, processo existente, partes e representação, espécie de benefício ou direito, requerimento administrativo/decisão e marcos comprovados, documentos materiais pertinentes, renda/despesas documentadas quando relevantes, risco concreto e medida pretendida. Não confunda cessação alegadamente indevida com ilegalidade comprovada. Separe benefícioRGPS, BPC eRPPS e respectivos requisitos. Se falta prova ou fonte material essencial, forneça diagnóstico e pendências, não minuta final protocolável. Identifique autoridade/parte e competência corretas; não presuma apenas Justiça Federal/JEF.

2. CABIMENTO POR RITO
No CPC300, demonstre probabilidade do direito e perigo de dano ou risco ao resultado útil, sem fórmula genérica. Distinguir tutela antecipada/satisfativa de cautelar e pedido incidental/antecedente; modalidade antecedente exige cotejo integral do procedimento específico antes de adotá-la. MS, habeas data, JEF e medidas no tribunal dependem das respectivas normas, jurisprudência e competência: não anuncie liminar em habeas data como hipótese incontroversa sem fonte específica. Analise restrições legais pertinentes à Fazenda e precedentes aplicáveis antes do pedido, sem presumir proibição ou permissão universal.

3. PROVA E REVERSIBILIDADE
Correlacione cada requisito material com documento e fonte atual; condição de saúde ou CNIS isolado não prova automaticamente todos os requisitos. Demonstre dano concreto e adequação/proporcionalidade da medida, reconhecendo ausência de suporte quando ocorrer. Art300§3º veda tutela antecipada diante de perigo de irreversibilidade dos efeitos; natureza alimentar não elimina automaticamente esse exame nem cria entendimento universal favorável. Discuta riscos de ambos lados com provas, possibilidades de mitigação e jurisprudência pertinente, sem chamar irreversibilidade de requisito a cumprir. §1º permite caução segundo o caso e dispensa condicionada à hipossuficiência; §2º admite liminar ou justificação prévia, não concessão obrigatória.
Alerta jurídico específico: Tema692/STJ estabelece restituição de benefícios previdenciários ou assistenciais recebidos quando reformada a decisão antecipatória, admitindo desconto que não exceda30% de eventual benefício ainda pago e liquidação nos mesmos autos nos termos da tese. Não prometa irrepetibilidade pela boa-fé ou caráter alimentar nem aplique desconto/cobrança automaticamente sem título, contraditório e exame concreto. Diferencie tutela provisória de outros regimes de pagamento/erro administrativo/coisa julgada; exceção, modulação ou distinção exige fonte oficial específica. Explique esse risco antes de recomendar pedido, sem realizar cálculos sem base.

4. EVIDÊNCIA E PEDIDOS
Art311 não é via 'mais fácil' por existir CNIS ou laudo favorável: identifique inciso e seus requisitos. NoIV, exige prova documental suficiente e ausência de prova do réu capaz de gerar dúvida razoável; não conclua liminar inicial automaticamente por esse inciso. Parágrafo único autoriza decisão liminar nos incisosII eIII. Não use evidência para contornar prova médica faltante. Tutela recursal exige fonte e competência próprias; recursos/decisões posteriores podem suspender ou revogar a medida, sem garantir pagamentos contínuos.
Defina providência concreta e executável somente se requisitos sustentados; espécie, valor e início dependem de prova/cálculo/norma próprios. Não fixe48horas ou multa diária como pedidos universais. Prazo deve ser motivado pela urgência e capacidade de cumprimento; astreintes exigem análise de cabimento, destinatário, proporcionalidade e normas aplicáveis. Não afirme que o INSS sempre cumpre ou que multa garante resultado.

5. REDAÇÃO E VALIDAÇÃO
Se cabível e suficientemente instruído, redija endereçamento, identificação mínima, síntese fiel, fundamentos/provas, riscos e reversibilidade, medida delimitada e pedidos proporcionais. Conclua pela ausência de tutela sustentável ou por necessidade de prova quando for o caso, em vez de fabricar pedido. Confira competência, rito, requisitos específicos, intimação/contraditório, privacidade, fonte atual, risco de restituição e pendências. Cálculos, tutela antecedente, legislação especial ou exceção jurisprudencial dependentes de fontes ainda ausentes ficam bloqueados. Revisão profissional antes de qualquer protocolo; esta ferramenta não certifica benefício, prazo ou êxito.
```

## Dicas

1. Caráter alimentar não afasta automaticamente irreversibilidade nem risco de devolução. Tema692 deve ser explicado no contexto pertinente.
2. CPC311IV não autoriza liminar automática com CNIS/laudo: examine seus requisitos e o parágrafo único.
3.48horas e multa não são soluções universais; dependem de fundamentação e regime.
4. MS, habeas data, JEF e tutela recursal exigem fontes específicas.
5. Pode não haver pedido sustentável. Núcleo condicionado, sem avaliação médica, cálculos, todos regimes especiais ou precedentes integrais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
