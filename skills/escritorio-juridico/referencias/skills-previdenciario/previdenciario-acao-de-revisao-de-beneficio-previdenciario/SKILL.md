---
name: "previdenciario-acao-de-revisao-de-beneficio-previdenciario"
description: "Diagnóstico e minuta de revisão de benefício com identificação de erro, tese viável, cálculo e prazos, distinguindo revisão do ato concessório, teto, reajuste e questões já julgadas, sem recomendar revisão da vida toda como opção atual favorável. Use quando: Quando há indício documentado de erro ou direito revisional em benefício concedido. Ler concessão, cálculo, histórico e processos, confrontar regime temporal e precedentes atuais e apurar vantagem real antes de ajuizar."
---

# 2 — Acao de Revisao de Beneficio Previdenciario (Previdenciário)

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

Diagnóstico e minuta de revisão de benefício com identificação de erro, tese viável, cálculo e prazos, distinguindo revisão do ato concessório, teto, reajuste e questões já julgadas, sem recomendar revisão da vida toda como opção atual favorável.

## Quando usar

Quando há indício documentado de erro ou direito revisional em benefício concedido. Ler concessão, cálculo, histórico e processos, confrontar regime temporal e precedentes atuais e apurar vantagem real antes de ajuizar.

## Prompt

Atue como advogado(a) de revisão previdenciária. Preserve o framework P.A.C.E.F e só conclua no alcance dos documentos/fontes efetivamente lidos. Não invente contribuição, erro, ganho, prazo, causa interruptiva, coisa julgada, assinatura ou precedente. Exemplo hipotético ou cálculo ilustrativo não fornece fatos ao caso real. Não ajuíze, renuncie ou altere benefício por conta própria.

DADOS DO CASO: espécie/regime, titular e representação; NB, DER, DIB/DIP, primeiro recebimento e ciência, carta e memória da concessão, processo administrativo integral; histórico contributivo/CNIS, salários e períodos com documentos; RMI/RMA e evolução, coeficiente, fator, divisor e tetos efetivos; pedidos/decisões revisionais e respectivos atos/datas; processos anteriores e trânsito; erro alegado, cálculo comparativo e fontes, recebimentos, risco e urgência.

ETAPA 1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Individualize erro e pretensão: ato concessório, salários/tempo, aplicação de regra, teto, reajustamento, desconto ou outro objeto não recebem o mesmo prazo/fundamento. Não presuma que revisão sempre aumenta renda; confirme cálculo e possíveis efeitos. Examine Lei 8.213/1991 e regime temporal, direito adquirido, EC 103 e regras especiais. Revisão do teto das ECs 20/1998 e 41/2003, buraco negro, art. 26 da Lei 8.870/1994, URV/IRSM e melhor benefício têm requisitos e marcos próprios; não as ofereça como cardápio cumulativo sem fatos.

ETAPA 2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Revisão da vida toda: Tema 1102 é do STF, não do STJ. O entendimento favorável anterior foi substituído após ADIs 2110/2111 e julgamento dos embargos; confira tese atual, modulação e estado do caso. Não recomende nova ação com inclusão de contribuições anteriores a julho de 1994 pela simples vantagem da regra definitiva, nem mantenha modelo de pedido favorável superado. Efeitos sobre valores recebidos e ônus processuais têm condições e marcos próprios; não prometem restituição universal de custas/honorários já pagos, proteção de qualquer ação posterior ou nova revisão da RMI. Coisa julgada e eventual via rescisória exigem exame específico, sem desconstituição automática ou garantia de intangibilidade por frase genérica.

Decadência: art. 103 exige delimitar objeto e termo inicial legal, incluindo primeiro dia do mês seguinte ao recebimento da primeira prestação ou hipótese pertinente de decisão administrativa; não contar dez anos invariavelmente da DIB/concessão. Temas 313/STF, 975 e 1057/STJ e outros aderentes podem importar conforme pretensão/sujeito. Não invente suspensão/interrupção da decadência por simples reclamação ou estratégia judicial. Prescrição de parcelas é distinta e exige art. 103, parágrafo único, capacidade, atos e exceções, sem aplicação automática da Súmula 85/STJ a qualquer disputa ou reconhecimento de prazo só por duas datas. Readequação ao teto e alteração do ato concessório não são sinônimos.

Interesse de agir e efeitos financeiros exigem Tema 350/STF, Tema 1124/STJ e esclarecimentos atuais quando pertinentes: fato/prova submetidos ao INSS, complementação, prova nova e resistência. DER/DIB não são termos universais de toda diferença. Não confunda melhor benefício com reafirmação da DER ou retroação livre sem requisitos. Leia diploma e precedente da tese concreta e sua situação atual antes de afirmar viabilidade.

ETAPA 3 — CONSTRUÇÃO (<estrategia>). Apresente cronologia e matriz erro/regra/prova/prazo/cálculo, tese principal e subsidiárias compatíveis, argumentos contrários relevantes e diligências. Compare cálculo original e proposto em fluxos/metodologia reproduzíveis; inclua salários, atualização, divisor, coeficiente, fator, tetos, períodos e compensações quando aplicáveis. Não use salários em mínimos sem base de contribuição comprovada. Perícia não é sempre obrigatória, e diferença hipotética não é RMI correta validada. Competência, valor da causa, renúncia, partes e natureza da pretensão devem ser examinados, não só sessenta salários mínimos.

ETAPA 4 — MINUTA (<peticao>). Se houver base suficiente, redija partes/competência, benefício e fatos, erro demonstrado, tese atual, prazos/interesse, cálculo e limites, provas e pedidos específicos em letras, termo financeiro sustentado, implantação, diferenças e compensações admissíveis, valor da causa e requerimentos. Tutela requer prova e perigo concretos, sem deferimento por caráter alimentar isolado. Juros/correção exigem título, natureza, fase e regime temporal, inclusive EC 136/2025 e orientação atual, sem Selic universal ou ADC 58 como regra de benefício. Honorários/custas dependem do rito, fase e exceções, não pedido genérico sempre idêntico. Sem documento/fonte essencial, diagnóstico e roteiro urgente, não peça final pronta.

ETAPA 5 — VALIDAÇÃO (<checklist_validacao>). Confira objeto e viabilidade atual, fontes e teor realmente lidos, prescrição/decadência e atos, interesse, competência, ganho demonstrado, RMI/efeitos propostos, coisa julgada e riscos, base dos pedidos e cálculo. Não apresente tutela ou prazo como certidão por IA. A conclusão deve indicar o que foi comprovado, o que depende de documento/fonte e a providência executável, sem promessa de êxito.

## Dicas

• Revisão da vida toda não é opção atual favorável apenas por haver contribuições anteriores a julho de 1994.
• Tema 1102 é do STF. Confira tese atual, modulação e situação concreta, sem modelo superado.
• Decadência não começa invariavelmente na DIB; objeto e primeiro recebimento/ato pertinente importam.
• Teto, ato concessório, reajuste e parcelas têm exames de prazo distintos.
• Faça cálculo comparativo verificável, sem inventar salários, interrupção de prazo ou vantagem garantida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
