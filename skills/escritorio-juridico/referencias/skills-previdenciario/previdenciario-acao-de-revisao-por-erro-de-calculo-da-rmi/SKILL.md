---
name: "previdenciario-acao-de-revisao-por-erro-de-calculo-da-rmi"
description: "Analisa erro na RMI com reconstrução da memória e regime aplicável, distinguindo salário de benefício, renda inicial, reajuste e atrasados, com comparação reproduzível e prazos do objeto revisional. Use quando: Quando há divergência documentada em salários, atualização, divisor, média, fator, coeficiente, teto ou regra de cálculo do benefício. Identifique direito adquirido/transição/espécie; a data da DIB sozinha não define média de oitenta ou cem por cento em toda hipótese."
---

# 17 — Acao de Revisao por Erro de Calculo da RMI (Previdenciário)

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

Analisa erro na RMI com reconstrução da memória e regime aplicável, distinguindo salário de benefício, renda inicial, reajuste e atrasados, com comparação reproduzível e prazos do objeto revisional.

## Quando usar

Quando há divergência documentada em salários, atualização, divisor, média, fator, coeficiente, teto ou regra de cálculo do benefício. Identifique direito adquirido/transição/espécie; a data da DIB sozinha não define média de oitenta ou cem por cento em toda hipótese.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Leia carta/memória/processo de concessão, NB/espécie, DIB/DIP e primeiro recebimento, CNIS e salários/contribuições, regra usada e erro alegado. Separe salário de benefício, RMI, renda mensal atual/reajustes e diferenças/atualização judicial. Faça hipótese de erro verificável, sem presumir cálculo do INSS errado ou vantagem positiva por mera estimativa.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei8.213 arts.28/29/29B/32/33/41A/103/135A, Lei9.876 e EC103/art.26 têm âmbito temporal e por espécie. Direito adquirido anterior pode ser exercido após reforma: DIB posterior não impõe média de cem por cento universal. Também não usar oitenta por cento universal para toda espécie/data antiga. Confira período básico, salários atualizados, índice de cada competência, contribuição/teto, concomitância, divisor mínimo e eventual descarte permitido sem reutilizar tempo excluído, coeficiente/fator e piso/teto da espécie. Benefício indenizatório não recebe piso de benefício substitutivo automaticamente. Art.29B e reajuste41A não são a mesma operação nem índice de toda condenação.

CNIS/recolhimentos: confira categoria, responsabilidade, validade, indicador, salário abaixo/acima dos limites, complemento ou atraso e efeito em carência/tempo, sem inventar salário histórico por múltiplo do mínimo. RMI diferente não prova erro se regra ou base proposta não se aplica. Cálculo de incapacidade, pensão, especial e aposentadorias tem coeficientes próprios e exceções, inclusive origem acidentária, sem fórmula única para todas as prestações.

Prazos revisionais: delimite objeto e regime antes de contar. Art.103/Lei8.213 não fixa termo inicial universal na DIB/concessão; confira primeiro dia do mês seguinte ao recebimento da primeira prestação e hipótese legal pertinente de decisão administrativa. Tema975/STJ aplica decadência também a questão não apreciada no ato concessório no seu âmbito, sem exceção automática por PPP novo ou erro técnico. Não invente interrupção/suspensão por simples petição nem force revisão do ato, reajuste, teto e restabelecimento ao mesmo regime. Prescrição de parcelas é distinta, com capacidade, atos e exceções; Súmula85/STJ não certifica toda disputa apenas por cinco anos. A tese favorável da revisão da vida toda foi superada no Tema1102/STF após ADIs2110/2111; não recomendar nova ação/inclusão pré-julho1994 só por vantagem. Modulação e coisa julgada têm condições e marcos, sem proteção universal ou desconstituição automática.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Apresente planilha/memória reproduzível de origem por competência, atualização, seleção/divisor, média, coeficiente/fator, limites e RMI, coluna original/proposto/diferença e fundamento; depois evolução da renda e parcelas, recebimentos e compensações. Identifique dados ausentes e cenários separados, sem líquido/ganho certificado. Software não substitui validação de entradas, versão, método e norma; não exigir produto comercial específico nem afirmar perícia contábil sempre obrigatória. Solicite memória/documentos não disponíveis e avalie prova suficiente. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija partes/competência/benefício, regra e erro específico, conta comparativa e prova, prazo/objeto e interesse, impacto e efeitos sustentados, pedidos em letras de revisão delimitada e diferenças cabíveis, prova técnica quando necessária, tutela se demonstrada e valor da causa. Não usar texto obrigatório para afastar decadência sem base, nem afirmar que erro aritmético dispensa todo prazo ou permite qualquer cumulação.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira data/regra/espécie e direito adquirido, série salarial/contribuições e índices, divisor/média/coeficiente/fator/piso/teto, cálculo reprodutível e vantagem, revisão versus reajuste, objeto/prazos/primeiro recebimento, fonte, provas e pedidos. Sem base essencial, entregue memória parcial marcada e diligência, não RMI validada por estimativa.

## Dicas

• Direito adquirido não é definido só pela DIB: média de80/100% exige regra e espécie próprias.
• Salário de benefício, RMI, reajuste e atrasados são operações distintas; confira fontes e índices.
• Demonstre conta por competência e diferença, sem salário fictício ou ganho garantido por software.
• Decadência não começa sempre na concessão; perícia contábil não é obrigatória em toda revisão.
• Não combine teses incompatíveis ou superadas para criar vantagem; cheque prazo e cálculo real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
