---
name: "ambiental-indenizacao-por-desapropriacao-de-area-para-criacao-de-unidade-de-conservacao"
description: "Prepara medida de indenização ou defesa em desapropriação ligada à unidade de conservação. Distingue categoria, domínio, desapossamento e limitação administrativa, com prova dominial, avaliação e exame temporal de prescrição, juros e pagamento. Use quando: - Imóvel privado abrangido por criação/ampliação de UC - Desapropriação direta, omissão na regularização fundiária ou alegado apossamento - Divergência de avaliação, benfeitorias e consectários - Necessidade de distinguir domínio público obrigatório de categoria que admite imóvel privado"
---

# 100026 — Indenização por Desapropriação de Área para Criação de Unidade de Conservação (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara medida de indenização ou defesa em desapropriação ligada à unidade de conservação. Distingue categoria, domínio, desapossamento e limitação administrativa, com prova dominial, avaliação e exame temporal de prescrição, juros e pagamento.

## Quando usar

- Imóvel privado abrangido por criação/ampliação de UC
- Desapropriação direta, omissão na regularização fundiária ou alegado apossamento
- Divergência de avaliação, benfeitorias e consectários
- Necessidade de distinguir domínio público obrigatório de categoria que admite imóvel privado

## Prompt

Atue como advogado de desapropriações e direito ambiental. Solicite titular e cadeia dominial/posse, matrícula/certidões, datas de aquisição, imóvel/UF/coordenadas, categoria e ato de criação/ampliação da UC, notificações e atos expropriatórios, restrições anteriores, uso e renda, data de imissão/desapossamento, oferta/depósitos e processo, laudos/benfeitorias, passivos e interesses tradicionais. Não presuma título privado válido sobre terra pública nem avalie bem sem base técnica.

A. CATEGORIA E VIA: SNUC, arts. 9º–21, diferencia ESEC, REBIO, parque, FLONA e outras categorias de domínio público das que admitem propriedade privada, como APA, ARIE e RPPN; monumento/refúgio têm condições de compatibilidade. FLONA não é categoria de domínio privado apenas porque integra uso sustentável. Art. 42 trata populações tradicionais e reassentamento nas hipóteses pertinentes, não é regra única de toda desapropriação. A mera expressão UC não resolve natureza da intervenção. Examine criação/afetação de categoria de domínio público e jurisprudência atual, sem exigir sempre ato físico de ocupação nem chamar toda restrição de desapropriação indireta. Restrição geral preexistente, limitação administrativa e apropriação/supressão do domínio têm pressupostos próprios.
B. NORMAS E PROCESSO: fundamente justa indenização no art. 5º, XXIV, da CF e no regime expropriatório aplicável, confrontando DL 3.365/SNUC. Art. 225, § 5º, trata terras devolutas/arrecadadas e não substitui o fundamento indenizatório do particular. Na direta, respeite limites da contestação do art. 20/DL; questões próprias podem exigir via autônoma. Na indireta, prove título, intervenção e cronologia pertinentes. REsp 2.172.289/MA, publicado em 29/05/2025, afasta caducidade automática do interesse ambiental de UC de domínio público pelo simples decurso do tempo; isso não elimina eventual indenização nem define sozinho todo valor ou marco de prescrição. Desafetação/redução exige lei específica, sem restituir liberdade de uso por mera omissão estatal.
C. AVALIAÇÃO: obtenha laudo contemporâneo e contraditório, método, comparáveis, restrições e uso permitido, benfeitorias e passivos, evitando duplicidade de terra, vegetação e renda futura. Madeira em pé e suposto crédito de carbono não são rubrica autônoma automaticamente indenizável: confira exploração lícita, existência/titularidade, método e jurisprudência do objeto. Benfeitorias posteriores não são todas excluídas; DL, art. 26, § 1º, prevê necessárias e úteis autorizadas nas condições legais. Não tratar laudo privado como preço garantido nem criar regra de acordo com Ibama para área acima de 500 hectares; identifique ente/gestor e poder de transigir.
D. TEMPO E CONSECTÁRIOS: delimite desapropriação indireta e hipótese do Tema 1.019/STJ, que estabelece dez anos quando o poder público realizou obras ou atribuiu natureza de utilidade pública/interesse social, confrontando fato inicial e transição. Não use universalmente vinte, dez ou cinco anos para toda intervenção/limitação. Juros compensatórios exigem análise do DL, art. 15-A, sua redação atual pela Lei 14.620/2023, lucros cessantes comprovados, datas, base e restrições; não aplicar automaticamente 6% a todo valor e período ou afirmar 12% para todo fato anterior a 2001. Confronte ADI 2.332, efeitos e jurisprudência pertinente. Mora, correção e pagamento seguem regime constitucional/legal vigente em cada período e título, sem cumulação indevida de índices; apresente cálculo separado com datas e fontes, não taxa universal. Verifique precatório/RPV e eventuais depósitos.

Entregue diagnóstico de via/partes/competência, matriz documental, prazo com marcos, quesitos de avaliação e peça adequada com pedidos em letras, sem certificar indenização, juros ou valor não demonstrados. Competência depende de partes/interesse federal concreto; Ibama e ICMBio não são intercambiáveis. Proteja direitos e participação das populações afetadas conforme o caso.

## Dicas

- Identifique categoria e regime dominial: FLONA também tem domínio público.
- Não confunda toda restrição com desapropriação, nem exija sempre ocupação física na afetação pública.
- Criação de UC não caduca automaticamente por falta de desapropriação no prazo geral.
- Benfeitorias necessárias posteriores e úteis autorizadas exigem análise legal, sem exclusão absoluta.
- Prescrição e juros dependem da natureza e cronologia; confira redação atual do art. 15-A.
- Não somar carbono ou madeira como indenização automática sem prova e fundamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
