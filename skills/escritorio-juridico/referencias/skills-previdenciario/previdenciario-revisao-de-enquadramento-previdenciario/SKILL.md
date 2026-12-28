---
name: "previdenciario-revisao-de-enquadramento-previdenciario"
description: "Analisa reenquadramento de benefício, categoria ou períodos com erro documentado, regime e prova, cálculo comparativo, interesse processual e decadência/prescrição próprias do objeto. Use quando: Quando o benefício concedido diverge dos requisitos/provas ou houve erro de categoria, cálculo ou período. Identifique objeto e fato originário ou superveniente; mudança clínica posterior pode demandar outra pretensão, sem reenquadramento retroativo automático."
---

# 18 — Revisão de Enquadramento Previdenciário (Previdenciário)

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

Analisa reenquadramento de benefício, categoria ou períodos com erro documentado, regime e prova, cálculo comparativo, interesse processual e decadência/prescrição próprias do objeto.

## Quando usar

Quando o benefício concedido diverge dos requisitos/provas ou houve erro de categoria, cálculo ou período. Identifique objeto e fato originário ou superveniente; mudança clínica posterior pode demandar outra pretensão, sem reenquadramento retroativo automático.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Leia benefício e ato integral, NB/DIB/primeiro recebimento, CNIS, documentos médicos/rurais/especiais pertinentes, cálculo e histórico administrativo/judicial. Individualize categoria, espécie, tempo ou RMI incorretos e o enquadramento proposto. Diferencie erro original, revisão de reajuste, conversão por fato superveniente, novo benefício e restabelecimento. Não presumir que toda incapacidade temporária deveria ser aposentadoria ou que insalubridade trabalhista prova tempo especial.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Aplique diploma e regime temporal da espécie/data, Lei8.213, RPS e EC103, ou LOAS/RPPS se objeto não é benefício contributivo do RGPS. Categoria depende de atividade, filiação, contribuições e requisitos, não rótulo escolhido para evitar carência. Para incapacidade, avalie atividade/reabilitação, requisitos e art.129-A; para especial, agente/prova, EPI/Temas555/1090, marcos/conversão; para renda, reconstrua regra/cálculo. Fungibilidade não autoriza qualquer concessão sem requisitos ou contraditório.

Prazos revisionais: delimite objeto e regime antes de contar. Art.103/Lei8.213 não fixa termo inicial universal na DIB/concessão; confira primeiro dia do mês seguinte ao recebimento da primeira prestação e hipótese legal pertinente de decisão administrativa. Tema975/STJ aplica decadência também a questão não apreciada no ato concessório no seu âmbito, sem exceção automática por PPP novo ou erro técnico. Não invente interrupção/suspensão por simples petição nem force revisão do ato, reajuste, teto e restabelecimento ao mesmo regime. Prescrição de parcelas é distinta, com capacidade, atos e exceções; Súmula85/STJ não certifica toda disputa apenas por cinco anos. A tese favorável da revisão da vida toda foi superada no Tema1102/STF após ADIs2110/2111; não recomendar nova ação/inclusão pré-julho1994 só por vantagem. Modulação e coisa julgada têm condições e marcos, sem proteção universal ou desconstituição automática.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Monte matriz erro/fato/prova/norma/efeito e linha do tempo, comparativo de benefício/cálculo original e proposto, requisitos/termo de cada hipótese e opções/cumulações. Nem todo reenquadramento gera renda maior; natureza acidentária e direitos trabalhistas têm vias próprias e não devem ser somados à ação contra INSS fora de competência. Recurso ao CRPS é alternativa a avaliar conforme cabimento/prazo e situação atual, não condição universal nem solução comprovadamente mais rápida/gratuita em qualquer fase. Ação judicial idêntica pode repercutir na via administrativa segundo a lei. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija competência/partes, benefício e objeto, erro demonstrado e enquadramento sustentado, provas/requisitos/conta, prazos e interesse, tutela se comprovada e pedidos delimitados em letras com termo e diferenças cabíveis, provas e valor da causa. Implantação/efeito não nasce sempre apenas da decisão nem retroage por rotina à DIB; justifique conforme pretensão e prova.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira objeto/espécie/categoria e marcos, requisitos/prova, decadência além de prescrição e exceções, conta e efeito, ação anterior/contraditório, competência/interesse e pedidos. Data de ciência subjetiva do erro não reinicia automaticamente prazo revisional. Diante de lacuna, indique documento e providência, sem minuta final com enquadramento presumido.

## Dicas

• Enquadramento exige erro e requisitos demonstrados; fato posterior pode ter outra via/termo.
• Além da prescrição, examine decadência e objeto; ciência do erro não reinicia automaticamente o prazo.
• Valor sozinho não define competência/JEF; natureza acidentária, partes e exclusões importam.
• Calcule efeito real sem presumir renda maior ou mudança de espécie por rótulo.
• CRPS tem cabimento/prazo próprios e não é esgotamento obrigatório universal nem promessa de rapidez.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
