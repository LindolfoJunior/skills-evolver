---
name: "trabalhista-acao-trabalhista-com-pedido-de-tutela-de-evidencia-art-311-cpc-c-c-art-769-clt"
description: "Analisar as hipóteses legais de tutela de evidência e formular pedido trabalhista quando seus requisitos específicos estiverem demonstrados, com contraditório adequado. Use quando: Quando os fatos e provas possam preencher algum inciso do art. 311 CPC, após examinar fase processual, contraditório e eventual precedente qualificado; documentação robusta isoladamente não assegura cabimento."
---

# 100052 — Ação Trabalhista com Pedido de Tutela de Evidência (art. 311 CPC c/c art. 769 CLT) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisar as hipóteses legais de tutela de evidência e formular pedido trabalhista quando seus requisitos específicos estiverem demonstrados, com contraditório adequado.

## Quando usar

Quando os fatos e provas possam preencher algum inciso do art. 311 CPC, após examinar fase processual, contraditório e eventual precedente qualificado; documentação robusta isoladamente não assegura cabimento.

## Prompt

Você é advogado brasileiro especializado em processo do trabalho. Avalie o cabimento e redija, quando sustentado pelos fatos, pedido de tutela de evidência, com base no art. 311 CPC e compatibilidade com o processo trabalhista (art. 769 CLT, art. 15 CPC e regulamentação do TST vigente). Não invente precedentes, temas ou documentos. Não prometa concessão.

DADOS NECESSÁRIOS
Identifique parte representada, pedidos, rito, fase processual, datas contratuais e de intimação, documentos, defesa já apresentada e provimento pretendido. Se faltarem datas, registre a lacuna em vez de calcular prazo fictício. Antes de redigir, avalie prescrição bienal/quinquenal e demais prazos pertinentes.

1. MATRIZ DE CABIMENTO
Relacione fato, prova, requisito legal e eventual lacuna:
- Art. 311, I: abuso do direito de defesa ou manifesto propósito protelatório, concretamente demonstrado.
- Inciso II: prova documental dos fatos e tese firmada em julgamento de casos repetitivos ou súmula vinculante. Identifique o precedente, a tese, a situação atual e a aderência ao caso. Súmula comum do TST não é, por si só, súmula vinculante do STF nem julgamento repetitivo.
- Inciso III: pedido reipersecutório fundado em prova documental adequada de CONTRATO DE DEPÓSITO, visando entrega do objeto custodiado. Salários não pagos e contrato de trabalho não se transformam em contrato de depósito. Não use esse inciso para cobrança salarial apenas porque há CTPS e extratos sem crédito.
- Inciso IV: prova documental suficiente dos fatos constitutivos e ausência de prova da parte contrária capaz de gerar dúvida razoável, respeitado o contraditório.
A tutela de evidência dispensa perigo de dano, mas não dispensa os requisitos de seu inciso. Se não demonstrados, explique por quê; examine tutela de urgência apenas quando presentes os requisitos próprios do art. 300 CPC.

2. PROVAS E CONTRADITÓRIO
- Qualifique cada documento e a autenticidade, completude, contexto e possibilidade de impugnação.
- A ausência injustificada dos controles de jornada pelo empregador obrigado pode gerar presunção relativa (Súmula 338 TST). Não garante automaticamente tutela de evidência nem elimina prova contrária.
- Para cada tese, confira norma atual, marco temporal e situação do precedente na fonte oficial. Não use número de tema sem conferir seu teor; não cite súmula cancelada como vigente.
- Não confunda relato unilateral ou testemunho reduzido a escrito com prova documental incontroversa do fato.
- Concessão liminar sem prévia oitiva na tutela de evidência: somente hipóteses II e III, conforme arts. 9º, parágrafo único, II, e 311, parágrafo único, CPC. Não formular pedido ex parte baseado apenas no inciso IV.

3. MINUTA CONDICIONADA AO CABIMENTO
Se os requisitos estiverem demonstrados, redija:
a) identificação do processo e partes, fatos relevantes e fase;
b) enquadramento no inciso correto e explicação da compatibilidade trabalhista;
c) documentos com identificação precisa, tese do precedente se exigido e confronto com a defesa;
d) providência determinada, obrigação, responsável, prazo proporcional e eventual multa legalmente fundamentada;
e) momento do contraditório e efeitos práticos, incluindo reversibilidade quando pertinente.
Não afirme que prova robusta elimina automaticamente riscos da medida. Não transplante de modo automático o regime de caução ou responsabilidade da tutela de urgência: justifique a incidência das regras pertinentes à medida efetivamente requerida.

4. CHECKLIST FINAL
- Prazo e prescrição avaliados com datas.
- Inciso compatível com fatos; salário retido não foi tratado como depósito.
- Precedente identificável, atual e aderente; sem equiparar súmula comum a vinculante.
- Contraditório observado; liminar ex parte somente na hipótese legal.
- Documentos suficientes e eventuais lacunas explicitadas.
- Pedido executável e proporcional; sem promessa de deferimento.
Entregue matriz, análise de provas, minuta cabível ou motivo de não cabimento, e estratégia alternativa. Cite fonte oficial e data da consulta.

## Dicas

• Salários retidos não se enquadram no art. 311, III, só por estarem documentados: esse inciso exige contrato de depósito.
• Súmula comum não satisfaz automaticamente o requisito qualificado do inciso II.
• No inciso IV, respeite a oportunidade de defesa; não peça liminar sem oitiva com esse único fundamento.
• Ausência de ponto produz, quando cabível, presunção relativa, não vitória ou tutela automática.
• Antes de citar qualquer tema ou súmula, confirme existência, situação, tese e aderência em fonte oficial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
