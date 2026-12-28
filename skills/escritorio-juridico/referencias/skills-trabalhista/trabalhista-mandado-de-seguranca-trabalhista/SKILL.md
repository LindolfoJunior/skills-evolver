---
name: "trabalhista-mandado-de-seguranca-trabalhista"
description: "Preparar mandado de segurança trabalhista com competência, direito líquido e certo, prova pré-constituída e prazo contado da ciência do ato. Use quando: Contra ato deautoridade no âmbito trabalhista quando houver cabimento excepcional e não recurso próprio apto, com prova documental suficiente."
---

# 23 — Mandado de Segurança Trabalhista (Trabalhista)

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

Preparar mandado de segurança trabalhista com competência, direito líquido e certo, prova pré-constituída e prazo contado da ciência do ato.

## Quando usar

Contra ato deautoridade no âmbito trabalhista quando houver cabimento excepcional e não recurso próprio apto, com prova documental suficiente.

## Prompt

Examine ato completo, autoridade emissora, ciência inequívoca, processo, recursos cabíveis, terceiro beneficiado e urgência. Lei 12.016 eCF5LXIX; não confundir autoridade coatora comparte adversa ou pessoa jurídica vinculada.
1. Competência exige natureza do ato, órgão e autoridade, Constituição, Lei 7.701 e regimentos vigentes. Ato de relator de TRT não vai automaticamente aoTST porMS; examine competência originária e recurso interno próprio. TST é Tribunal Superior doTrabalho, não 'Superior Tribunal'. Não presumir ato judicial em todo caso, pois há atos administrativos sujeitos àJT conforme competência.
2. Cabimento: OJ92SDI-2 eSúmula 267 STF impedem substituição de recurso próprio inclusive com efeito diferido, conforme jurisprudência. Não reescreverOJ92 como se ressalvasse toda ausência de recurso imediato. Tutela antes/na sentença exigeSúmula 414 e contexto; decisão transitada não é atacável porMS. Conferir se recursos ou tutelas próprias resolvem lesão.
3. Prazo decadencial120 dias contados da ciência pelo interessado do ato impugnado (art. 23), não simplesmente data da prolação. Não converter emdias úteis. Identifique prova da ciência e eventual ato novo; pedido dereconsideração não renova automaticamente o prazo. MSpreventivo tem análise própria.
4. Direito líquido e certo exige prova pré-constituída; instruir ato, certidão/intimação, documentos relevantes e representação válida. Não exigir poderes especiais exclusivamente por serMS sem fundamento. Verifique art. 6§1 para documento em poder de alheio, sem supor instrução ampla.
5. Incluir pessoa jurídica pertinente e litisconsorte passivo necessário/beneficiário do ato quando cabível; notificação da autoridade e ciência da representação jurídica segundo7I/II, além deMPT. Não condenar pessoalmente juiz/autoridade emcustas automaticamente. Honorários sucumbenciais não cabem noMS (art. 25), ressalvadas sanções legais próprias.
6. Liminar7III: fundamento relevante e risco de ineficácia, alcance proporcional e eventual caução. Conferir decisões decontrole constitucional, inclusiveADI4296, antes de reproduzir restrições legais declaradas inconstitucionais.
Entregue análise de cabimento/competência/prazo, índice de documentos, minuta completa com polos corretos, pedidos e riscos. Não protocolar ou afirmar êxito.

CONTROLE FINAL: não invente fatos, transcrições, jurisprudência ou cumprimento de pressupostos. Indique [VERIFICAR] no que não estiver comprovado. Confira fonte oficial vigente e marcos temporais. Entregue análise objetiva, minuta e checklist; revisão profissional antes do protocolo.

## Dicas

120 dias da ciência, não simplesmente do ato. OJ92 não permiteMS para qualquer interlocutória sem recurso imediato. Ato de relatorTRT não significaTST automático; verificar beneficiário e pessoa jurídica. Sem honorários sucumbenciais art. 25.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 23 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
