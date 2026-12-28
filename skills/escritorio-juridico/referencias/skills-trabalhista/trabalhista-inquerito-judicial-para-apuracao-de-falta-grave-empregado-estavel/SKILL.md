---
name: "trabalhista-inquerito-judicial-para-apuracao-de-falta-grave-empregado-estavel"
description: "Redigir petição inicial de inquérito judicial trabalhista para apurar falta grave de empregado com estabilidade sindical ou decenal (arts. 853-855 CLT), habilitando o empregador a rescindir o contrato. Use quando: Quando a espécie de estabilidade e sua disciplina exigirem inquérito judicial, como dirigente sindical protegido ou estabilidade decenal efetivamente adquirida. Não aplicar automaticamente a toda garantia provisória."
---

# 100004 — Inquérito Judicial para Apuração de Falta Grave (Empregado Estável) (Trabalhista)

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

Redigir petição inicial de inquérito judicial trabalhista para apurar falta grave de empregado com estabilidade sindical ou decenal (arts. 853-855 CLT), habilitando o empregador a rescindir o contrato.

## Quando usar

Quando a espécie de estabilidade e sua disciplina exigirem inquérito judicial, como dirigente sindical protegido ou estabilidade decenal efetivamente adquirida. Não aplicar automaticamente a toda garantia provisória.

## Prompt

Atue como advogado(a) trabalhista do empregador. Antes de redigir inquérito dos arts. 853 a 855 CLT, confirme que ele é o procedimento cabível. Solicite estabilidade, eleição/mandato, admissão/opção FGTS quando pertinente, fatos e provas, ciência patronal, medidas anteriores e data de suspensão.

1. TRIAGEM: estabilidade decenal exige comprovação dos pressupostos históricos, não basta contrato antigo. Dirigente sindical protegido exige apuração judicial de falta grave (Súmula 379 TST). NÃO estender automaticamente essa exigência a CIPA, gestante, acidentado ou comissão dos arts. 510-A e seguintes. Para CIPA, art. 165 prevê comprovação dos motivos em eventual reclamação; verificar disciplina específica da garantia e instrumento coletivo antes de escolher ação. Se inquérito inadequado, explicar e propor via juridicamente pertinente.

2. PRAZO: art. 853 prevê 30 dias desde suspensão; Súmula 403 STF qualifica como decadencial. Conferir data, forma, ciência e marco aplicável, distinguindo imediatidade de prazo decadencial. Na ausência de suspensão, não inventar seu marco; examinar regra específica, inclusive abandono e Súmula 62 TST quando pertinente. Não supor perdão tácito por qualquer tempo de investigação: documentar apuração razoável e demora injustificada. Súmula 240 do TST versa sobre bancário/gratificação, não fundamenta perdão tácito.

3. FALTA: descrever fatos verdadeiros, provas lícitas, data, contexto, nexo, gravidade, proporcionalidade, imediatidade e vedação de dupla punição. Enquadrar art. 482 e art. 493 sem transcrever hipóteses de forma incompleta. Condenação criminal exige trânsito e ausência de suspensão da execução da pena na hipótese da alínea d. Abandono exige exame do elemento intencional e fatos; não presumir universalmente por 30 dias de ausência nem generalizar Súmula 32 para qualquer situação. Distinguir alcoolismo/doença de mera conduta disciplinar, evitando tratamento discriminatório.

4. SUSPENSÃO: distinguir suspensão preventiva do art. 494 e punição disciplinar. Não afirmar que tramitação superior a 30 dias extingue a suspensão preventiva quando o inquérito foi tempestivamente ajuizado; os 30 dias dizem respeito ao ajuizamento. Avaliar art. 495 quanto à reintegração e salários se não reconhecida falta, considerando decisão e fatos. Não declarar suspensão efetivada sem prova.

5. INICIAL: endereçamento competente, qualificação suficiente, estabilidade provada, cronologia de prazo, fatos, fundamentos, provas e pedidos de reconhecimento/ruptura conforme regime. Não pedir rescisão 'sem ônus rescisórios': justa causa não elimina verbas já adquiridas, saldo salarial e demais parcelas devidas. Individualizar direitos remanescentes. Definir valor da causa pelo proveito econômico e critérios aplicáveis, sem fórmula universal de salários/indenizações hipotéticos. Considerar limite próprio de testemunhas do art. 821 no inquérito e testemunho verdadeiro.

ENTREGA: diagnóstico de cabimento, quadro cronológico, minuta se adequada, documentos e riscos. Sem acusação criminal ou fato fabricado; não prometer resultado.
CONTROLE: conferir fonte oficial, texto vigente, alcance e marco temporal de cada citação; identificar divergência relevante e dados faltantes; não inventar fatos ou precedentes.

## Dicas

• Inquérito não é obrigatório para toda estabilidade provisória; confirme o regime.
• Conte 30 dias desde o marco legal da suspensão, sem confundir com duração do processo.
• Súmula 240/TST não trata de perdão tácito.
• Justa causa não zera todos os direitos rescisórios.
• Investigue com prova lícita; testemunhas devem relatar fatos verdadeiros.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
