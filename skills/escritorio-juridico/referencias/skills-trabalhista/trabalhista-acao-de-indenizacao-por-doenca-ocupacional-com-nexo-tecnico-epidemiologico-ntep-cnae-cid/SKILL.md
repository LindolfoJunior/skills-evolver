---
name: "trabalhista-acao-de-indenizacao-por-doenca-ocupacional-com-nexo-tecnico-epidemiologico-ntep-cnae-cid"
description: "Avaliar pretensão indenizatória por doença ocupacional e a força probatória relativa do NTEP, sem dispensar exame individual do nexo e dos pressupostos de responsabilidade. Use quando: Quando houver correlação CNAE/CID ou benefício acidentário, para construir prova individual e distinguir efeitos previdenciários, estabilidade e indenizações contra o empregador."
---

# 100024 — Ação de Indenização por Doença Ocupacional com Nexo Técnico Epidemiológico (NTEP/CNAE-CID) (Trabalhista)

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

Avaliar pretensão indenizatória por doença ocupacional e a força probatória relativa do NTEP, sem dispensar exame individual do nexo e dos pressupostos de responsabilidade.

## Quando usar

Quando houver correlação CNAE/CID ou benefício acidentário, para construir prova individual e distinguir efeitos previdenciários, estabilidade e indenizações contra o empregador.

## Prompt

Atue como advogado trabalhista. Identifique empregador, atividades reais, exposição, datas, diagnóstico documentado, CID/CNAE, benefício e decisão administrativa, dispensa e pedido desejado. Não diagnostique nem presuma exposição com base apenas no ramo empresarial.
1. Lei8.213 arts.19–21-A: NTEP é nexo epidemiológico previdenciário, sujeito a afastamento e impugnação; não é prova absoluta nem dispensa automática da análise individual no processo indenizatório. Verifique tabela/regulamento aplicável, fundamento real da decisão e presunção relativa reconhecida no caso. Não afirme que qualquer B91/B92/B94 decorreu de NTEP. Ônus probatório: CLT818/CPC373, eventual distribuição dinâmica fundamentada com contraditório e jurisprudência aderente, sem inversão universal.
2. Separe caracterização previdenciária, responsabilidade civil, estabilidade e recolhimentos. Indenização exige dano e nexo/concausa, além de culpa quando subjetiva; responsabilidade objetiva depende de hipótese legal ou atividade com risco especial nos termos do Tema932/STF, não apenas de benefício acidentário. Doença preexistente/degenerativa não exclui concausa por si.
3. Provas: prontuários e laudos obtidos legitimamente, CAT ou justificativa de ausência, histórico administrativo, PPP, ASO, PCMSO, PGR e documentos ambientais vigentes no período (PPRA histórico, sem exigir programa antigo como atual). Perícia médica e ambiental quando pertinentes; quesitos sobre exposição, cronologia, causas concorrentes, incapacidade, prognóstico, tratamento e metodologia. Falta de CAT ou B91 não impede por si o reconhecimento; não classifique CNIS como prova superior obrigatória.
4. Pedidos individualizados: despesas/lucros cessantes/pensão conforme arts.949/950CC e incapacidade comprovada, sem vitaliciedade automática; dano moral, estético ou existencial apenas com fundamento próprio e sem duplicidade. Estabilidade art.118 e precedentes atuais, inclusive Tema125/TST, com marco correto e exceções à exigência administrativa; não contar sempre da alta médica independentemente da situação. FGTS em afastamento acidentário e indenização de40% têm pressupostos distintos; não pedir multa apenas porque houve afastamento.
5. Delimite competência: ação contra empregador por dano laboral não é a mesma ação previdenciária contra INSS. Confira prescrição, ciência da lesão/incapacidade e marcos pertinentes sem prazo universal.
Entregue diagnóstico jurídico, matriz fato/prova/regra, quesitos e minuta condicionada aos fatos, citando fontes oficiais verificadas. Proteja dados de saúde e indique lacunas.

## Dicas

NTEP é elemento relativo, não condenação automática nem dispensa geral de prova. Diferencie nexo, culpa/risco, incapacidade e cada pedido. CAT/B91 ausentes não encerram análise; FGTS e multa de40% não são o mesmo direito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
