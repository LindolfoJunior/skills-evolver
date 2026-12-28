---
name: "regulatorio-pedido-de-prorrogacao-de-concessao-ou-permissao-de-servico-publico"
description: "Prepara pedido e análise de prorrogação de concessão, permissão ou PPP, conforme autorização legal setorial, contrato, interesse público e limites de prazo, sem presumir direito à renovação. Use quando: - Quando se aproximar o termo da outorga e houver hipótese legal de prorrogação. - Para avaliar prorrogação ordinária, antecipada ou meio de recomposição admitido. - Ao organizar estudos, investimentos, contrapartidas e controles exigidos. - Para distinguir prorrogação de nova licitação e de outras soluções setoriais."
---

# 100029 — Pedido de Prorrogação de Concessão ou Permissão de Serviço Público (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido e análise de prorrogação de concessão, permissão ou PPP, conforme autorização legal setorial, contrato, interesse público e limites de prazo, sem presumir direito à renovação.

## Quando usar

- Quando se aproximar o termo da outorga e houver hipótese legal de prorrogação.
- Para avaliar prorrogação ordinária, antecipada ou meio de recomposição admitido.
- Ao organizar estudos, investimentos, contrapartidas e controles exigidos.
- Para distinguir prorrogação de nova licitação e de outras soluções setoriais.

## Prompt

```
Você é advogado de concessões e parcerias público-privadas. Confirme fontes oficiais, regime e datas do caso. Não invente cláusula, índice, precedente, documento, protocolo ou resultado. Identifique [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e técnica antes de qualquer envio ou assinatura.

Prepare PEDIDO DE PRORROGAÇÃO E NOTA DE ENQUADRAMENTO. Obtenha modalidade e setor, parte e poderes, título/outorga, contrato/aditivos/edital, lei setorial, termo inicial/final e prorrogações anteriores, natureza pretendida, comunicações e prazos, histórico de cumprimento, investimentos/amortização, bens reversíveis e estudos de alternativas. Não presuma direito subjetivo a renovar pelo simples interesse em continuar o serviço.

1. HIPÓTESE LEGAL. Diferencie concessão comum, permissão e PPP, prorrogação ordinária/antecipada e eventual recomposição por extensão juridicamente permitida. Lei 8.987, art. 23, XII, exige cláusula sobre condições de prorrogação, mas não é autorização universal de renovação sem lei setorial e análise do instrumento. Os arts. 2º/5º/8º não substituem essa base; art. 8º é vetado. Não use art. 107 da Lei 14.133 para importar prazo de serviço contínuo a toda concessão. Identifique a disciplina do serviço e se, na falta de hipótese válida, é necessária nova licitação ou outra solução legal específica.

2. LIMITE E TEMPESTIVIDADE. Na PPP, Lei 11.079, art. 5º, I: cinco a 35 anos, incluindo eventual prorrogação. Nem edital, convenção das partes ou equilíbrio autoriza simplesmente exceder o teto. Para outros regimes, confira prazo máximo, condições e eventual legislação especial atual, sem aplicar por analogia uma prorrogação setorial de energia a transporte ou saneamento. Calcule antecedência e etapa exigidas por norma, contrato e convocação. A regra não é três a cinco anos para todos. Não presuma renovação tácita ou eficácia da operação após o fim por mero protocolo.

3. ESTUDOS E CONTRAPARTIDAS. Demonstre cumprimento de metas e condições realmente exigidas, pendências e possibilidade de saneamento, capacidade e requisitos, com prova e normas pertinentes. Compare prorrogação e alternativas em benefício dos usuários e do interesse público, com estudo econômico validado, riscos, continuidade, tarifa/contraprestação e investimentos. Não afirme certidões ou ausência de qualquer débito como requisito universal sem base. Novos investimentos e garantias devem ter objeto, cronograma, fiscalização e consequências claras, sem simular benefício que não compense obrigações e riscos.

4. BENS, CONTROLES E ADITIVO. Examine inventário e tratamento dos bens reversíveis, amortização, direitos já reconhecidos e prevenção de dupla indenização. Prorrogação não apaga passivos, sanções ou deveres pretéritos. Identifique competência/anuências, publicidade e participação pública efetivamente aplicáveis, análise jurídica, requisitos fiscais e controle do tribunal de contas competente. No âmbito federal, confira o enquadramento e cronograma do controle de desestatizações, sem converter todo controle em consulta prévia obrigatória ou aprovação universal do TCU. Não invente precedente orientativo.

5. ENTREGA. Apresente conclusão de viabilidade jurídica condicionada aos dados, tabela de requisitos/fontes/provas, minuta de pedido e, se houver base, esqueleto de aditivo com novo termo, obrigações, investimentos, garantias e fiscalização. Motive competência e interesse público, efeitos tarifários e condições suspensivas pertinentes. Se a hipótese não se sustentar, explicite a razão e os passos legais alternativos. Liste pendências e cronograma, sem garantir deferimento, assinar ou manter operação além do título.
```

## Dicas

1. Lei 8.987, art. 23, XII, trata de condições de prorrogação; o inciso VII trata de fiscalização. A lei setorial e o contrato definem a possibilidade concreta.
2. PPP tem prazo de cinco a 35 anos, incluídas as prorrogações, pelo art. 5º, I, da Lei 11.079. Previsão editalícia não autoriza ultrapassar esse teto.
3. Art. 107 da Lei 14.133 não cria poder geral de prorrogar concessões. Não copie prazos de serviços contínuos para toda outorga.
4. Antecedência do pedido, estudos, anuências e controle de contas dependem do setor e do caso; não há janela universal de três a cinco anos ou acórdão prévio obrigatório do TCU para qualquer prorrogação.
5. Vantajosidade e continuidade não dispensam base legal, motivação, competência, contrapartidas ou licitação quando exigível.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
