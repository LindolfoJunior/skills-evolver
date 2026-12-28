---
name: "previdenciario-acao-de-revisao-por-reconhecimento-de-tempo-especial"
description: "Analisa revisão de benefício por atividade especial não reconhecida, com prova e regras do período, conversão permitida, impacto real no cálculo/espécie, decadência/prescrição e efeitos financeiros. Use quando: Quando há benefício concedido e indício documentado de período especial omitido ou conversão indevida. Compare regime e cálculo, prova e prazo antes de concluir viabilidade ou aumento de renda."
---

# 16 — Acao de Revisao por Reconhecimento de Tempo Especial (Previdenciário)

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

Analisa revisão de benefício por atividade especial não reconhecida, com prova e regras do período, conversão permitida, impacto real no cálculo/espécie, decadência/prescrição e efeitos financeiros.

## Quando usar

Quando há benefício concedido e indício documentado de período especial omitido ou conversão indevida. Compare regime e cálculo, prova e prazo antes de concluir viabilidade ou aumento de renda.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Leia concessão/processo, NB/espécie, DIB e primeiro recebimento, RMI/memória, CNIS e atividade/prova por período, atos revisionais e processos anteriores. Identifique erro efetivo: período desconsiderado, conversão/fator, cálculo ou espécie. Tempo adicional não garante aumento nem mudança de benefício: compare regras, requisitos, cálculo e eventual opção/cumulação. Benefício por incapacidade ou idade não recebe qualquer aumento só por converter tempo.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei8.213 arts.57/58, RPS, legislação da época e EC103 exigem enquadramento e prova por agente/data. Categoria profissional tem marco abril1995, não abril1997; prova técnica varia por agente e período, sem dispensa universal de laudo antigo. PPP, LTCAT, limites/método, habitualidade, EPI e documentos alternativos dependem do caso. Tema555/STF prevê neutralização real e ressalva do ruído acima de limite nos termos da tese; Tema1090/STJ disciplina informação de EPI e ônus/impugnação específica, motivos de ineficácia e solução de dúvida após valoração. Não inverter ônus automaticamente ou alegar ineficácia só por frase-modelo. Laudo extemporâneo/similar exige pertinência e condições, não especialidade presumida.

Conversão: especial em comum cumprido até entrada em vigor da EC103 pode ser reconhecido no âmbito legal, vedada para período posterior. Fator depende do tempo especial de origem e destino; a dica antiga '20anos=1,2/15anos=1' estava errada. Não converter tempo comum em especial por simetria ou usar comum convertido para completar tempo efetivo de exposição. Conversão para aposentadoria especial exige todos os requisitos da espécie e regime: carência, tempo, direito adquirido ou idade/pontos pós-reforma, cálculo e Tema709/STF quanto ao trabalho nocivo no âmbito real.

Prazos revisionais: delimite objeto e regime antes de contar. Art.103/Lei8.213 não fixa termo inicial universal na DIB/concessão; confira primeiro dia do mês seguinte ao recebimento da primeira prestação e hipótese legal pertinente de decisão administrativa. Tema975/STJ aplica decadência também a questão não apreciada no ato concessório no seu âmbito, sem exceção automática por PPP novo ou erro técnico. Não invente interrupção/suspensão por simples petição nem force revisão do ato, reajuste, teto e restabelecimento ao mesmo regime. Prescrição de parcelas é distinta, com capacidade, atos e exceções; Súmula85/STJ não certifica toda disputa apenas por cinco anos. A tese favorável da revisão da vida toda foi superada no Tema1102/STF após ADIs2110/2111; não recomendar nova ação/inclusão pré-julho1994 só por vantagem. Modulação e coisa julgada têm condições e marcos, sem proteção universal ou desconstituição automática.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Faça tabela período/agente/regra/prova/pendência, tempo reconhecido/proposto por marcos, cálculo comparativo com salários/divisor/coeficiente/fator/teto e impacto no benefício, sem duplicar períodos ou presumir ganho. Se pedido depende de nova prova técnica, leia processo administrativo e situação probatória para interesse/efeitos financeiros. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija competência/partes/benefício, erro e cronologia, enquadramento/prova específica e EPI, conversão apenas permitida, impacto demonstrado e tese atual, prazos efetivamente examinados, interesse/efeitos financeiros e pedidos em letras, provas/perícia pertinente, tutela se comprovada e valor da causa. Não redigir capítulo obrigatório de 'inaplicabilidade da decadência' quando dados indicam incidência; entregue conclusão e providência compatíveis.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira período/agente/documento e fonte, EPI/ônus, marcos/fatores, tempo e espécie possível, cálculo/ganho, objeto e prazo/primeiro recebimento, prova administrativa, coisa julgada, competência e pedidos. Sem documento essencial ou tese viável, diagnóstico e diligências, sem combinação automática com revisão da vida toda.

## Dicas

• Primeiro recebimento e objeto importam para decadência; não conte sempre da concessão ou dispense prazo por prova nova.
• Categoria profissional: marco abril1995. Prova técnica depende do agente/período.
• Fator de conversão depende de origem/destino; a antiga sequência20anos=1,2/15anos=1 não é tabela correta.
• Reconhecimento precisa gerar efeito demonstrado; aposentadoria especial exige requisitos e análise do trabalho nocivo.
• Não combinar automaticamente com revisão da vida toda superada; verifique Tema1102 atual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
