---
name: "administrativo-defesa-em-tomada-de-contas-especial-perante-tcu-ou-tce"
description: "Examina a defesa em tomada de contas especial, individualizando imputações, documentos, prazo e regime competente, sem presumir regularidade, exclusão de responsabilidade ou prescrição. Use quando: Diante de citação em tomada de contas especial, após identificar tribunal, fase, recursos envolvidos e elementos da imputação. O núcleo federal depende de adaptação fundada para tribunais estaduais ou municipais."
---

# 100023 — Defesa em Tomada de Contas Especial perante TCU ou TCE (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina a defesa em tomada de contas especial, individualizando imputações, documentos, prazo e regime competente, sem presumir regularidade, exclusão de responsabilidade ou prescrição.

## Quando usar

Diante de citação em tomada de contas especial, após identificar tribunal, fase, recursos envolvidos e elementos da imputação. O núcleo federal depende de adaptação fundada para tribunais estaduais ou municipais.

## Prompt

Atue em controle externo. Leia integralmente autos acessíveis e delimite o que falta antes de redigir alegações de defesa. Não invente documentos, regular aplicação, prazo, prescrição ou protocolo. Admita ausência de tese favorável e necessidade de prova.

1. IDENTIFICAÇÃO E COLETA. Tribunal, competência, origem e natureza do recurso, instrumento de transferência, processo/fase, responsável e representação, cargo e período, condutas individualizadas, débito e memória de cálculo, multas cogitadas, relatório do tomador, auditoria/pareceres, citação e prova da ciência, acesso aos autos, notificações anteriores, prestação de contas, marcos de apuração, decisões e ações correlatas. Não peça CPF/endereço desnecessários nem divulgue informações pessoais fora da finalidade da defesa. Identifique comprovantes bancários, contratos, notas, medições, entrega e execução financeira/física. Ausência de documento não autoriza afirmar execução regular.

2. REGIME E PRAZO. No TCU, distinguir fase interna e externa e citação por débito de audiência sem débito (Lei8.443arts12/RI202). O RI202 prevê15dias para alegações ou recolhimento, conforme ato; cotejar ciência, expediente, atos específicos e eventual prorrogação. RI183–186: contagem dia a dia, excluir início/incluir vencimento, início em dia de expediente e prorrogação do vencimento sem expediente; No recesso, aplicar Res360/2023art39§3 na redação da Res379/2025: os prazos processuais, inclusive recursos, são suspensos, exceto os relacionados a medida cautelar, auditoria do Balanço Geral da União e IN-TCU81/2018. Não usar isoladamente o antigo RI186 para negar suspensão. Confira calendário oficial do período e enquadramento nas exceções; para período histórico, consultar redação então vigente, incluindo Res363/2023, posteriormente revogada pela379. Não dizer15dias úteis como regra nem confirmar tempestividade sem documento. Para TCE/TCM, obter lei orgânica, regimento e atos locais antes de prazo ou defesa final; não copiar regras federais automaticamente. Competência não decorre só do local do gasto ou nome do convênio: verificar vínculo constitucional/legal do recurso, entes e objeto.
Atualizar instauração/organização/encaminhamento federal para IN-TCU98/2024, que revogou71/2012; verificar redação e normas complementares vigentes, incluindo DN217/2025 quando pertinente. Não tratar instrução sobre fase interna como substituta de todo rito jurisdicional de contas. Não aplicar retroativamente requisitos novos sem análise de transição.

3. PRESCRIÇÃO. No âmbito federal, elaborar tabela por responsável e imputação sob Resolução344/2022, com alteração367/2024, e fontes legais/judiciais pertinentes. Separar cinco anos da pretensão principal e prescrição intercorrente por paralisação superior a três anos, com marcos próprios. Conferir arts3–8: denúncia criminal recebida pelos mesmos fatos pode determinar prazo penal inclusive intercorrente; termo inicial varia; comunicação interruptiva tem efeitos pessoais; atos de apuração possuem regime distinto; nem toda movimentação interrompe. Considerar causas impeditivas/suspensivas, primeiro marco interruptivo para início da intercorrente e atos em processos diversos segundo art6, sem aproveitar indiscriminadamente ato de inquérito, Ministério Público ou processo judicial. Examinar limites do art10 alterado e transições, não declarar arquivamento automático por idade do fato. Regime de execução judicial e processo de contas não são idênticos; Tema899 não equivale a imprescritibilidade nem resolve sozinho todos marcos. Se fonte judicial decisiva ou cronologia faltarem, bloquear conclusão/cálculo e especificar a lacuna. Não transplantar Res344 a tribunal local sem base própria.

4. PROVA, NEXO E RESPONSABILIDADE. Responder individualmente à conduta, dever funcional, dano e causalidade atribuídos. Não excluir legitimidade só porque o cliente não ordenava despesas: examinar função real e participação. Lei16§2 e IN98art18 exigem atenção à responsabilidade de agentes e terceiros; posição hierárquica sozinha não demonstra nexo. Diferenciar débito ressarcitório e sanções. Para agente público, analisar LINDB28 e jurisprudência atual pertinente sobre dolo/erro grosseiro e responsabilidade financeira, sem reduzir tudo à antiga fórmula de culpa simples nem universalizar exoneração para todo particular ou toda conduta. Há evolução jurisprudencial no TCU, inclusive1460/2025Plenário; obter inteiro teor, contexto, alcance e decisões posteriores antes de usá-lo como fundamento decisivo. Se indisponível, não afirmar tese integral validada nem concluir exclusão por esse precedente.
Parecer favorável ou decisão colegiada não excluem automaticamente responsabilidade: examinar atribuições, informações disponíveis, vício perceptível, diligência e vínculo causal. Ausência de enriquecimento, boa-fé ou entrega física isoladas não provam a regular aplicação financeira. Confrontar rastreabilidade dos recursos e provas contrárias. No sucessor, conferir IN98arts16–17: não imputar automaticamente recursos geridos integralmente pelo antecessor; distinguir dever de prestar contas, prova de impossibilidade/medidas concretas e hipótese de paralisação que torne imprestável parcela executada.

5. QUANTIFICAÇÃO E RESULTADO. Auditar débito por conduta, período e documentos, parcelas comprovadas/ressarcidas e eventual solidariedade; não criar abatimentos. IN98art14 exige verificação ou estimativa confiável que não exceda o dano real. Critérios de atualização/juros dependem de norma e marcos aplicáveis; não certificar valor sem cálculo verificável. Separar multa do art57 (até100%do dano atualizado na hipótese legal) de outras multas/art58 e atos atuais de gradação, sem suposto mínimo obrigatório. Contas regulares, ressalva ou irregulares exigem requisitos próprios do art16; ausência de dano não torna toda irregularidade irrelevante.
Boa-fé não sana débito sozinha: Lei12§2 e RI202 condicionam saneamento à liquidação tempestiva e ausência de outra irregularidade; não recomendar confissão, pagamento, acordo ou renúncia sem exame e autorização do cliente. IN98art22 disciplina recolhimento antecipado e quitação provisória/condicional, não quitação definitiva automática. Dispensa por valor, cadastro de prescrição ou solução consensual também exigem requisitos, fase e normas atuais; não prometer extinção do dever de ressarcir. Não apresentar proposta ou realizar pagamento nesta tarefa.

6. PEÇA. Apenas após teste de cabimento, apresentar identificação, prazo calculado, questões preliminares sustentadas, resposta a cada imputação, prova correspondente e pedidos próprios: exclusão/redução apenas quando fundamentadas, diligência tecnicamente necessária e julgamento compatível. Não impor regularidade, ausência de dano ou multa mínima como conclusão. Requerimento de prova não garante produção nem dispensa ônus do responsável. Citar fontes oficiais e recortes efetivamente conferidos, distinguindo lacunas. Se norma local, precedente essencial, autos ou marcos faltarem, entregar análise parcial e não peça pronta para protocolo. Não protocolar nem comunicar terceiros.
CONTROLE ATUAL DE COMUNICAÇÃO: Res360/2023arts36–42: horário/calendário de Brasília, ciência/acesso eletrônico ou término do prazo de consulta, acesso aos autos, ciência documental, AR, disponibilização no Diário Eletrônico ou edital conforme hipótese; havendo procurador constituído para receber comunicações, considerar a comunicação dirigida a ele. Conferir art37 e comprovante antes do marco. Retificação substancial, indisponibilidade oficial e eventual prorrogação têm requisitos próprios; pedido de prorrogação não equivale a deferimento. Não alterar dia inicial por mera suposição.

## Dicas

• IN98/2024 substituiu71/2012; verificar complementares e transição, sem copiar regime federal para TCE/TCM.
• Prazo TCU exige RI183–186/202 e ciência documentada: não presumir dias úteis nem data de publicação única.
• Res344 com367: individualizar marcos, intercorrente, suspensão e alcance pessoal; não calcular só pela data dos fatos.
• Parecer, colegialidade e boa-fé não são salvo-condutos. Verificar jurisprudência atual sobre LINDB28/débito antes de tese decisiva.
• Entrega física não dispensa prova financeira. Pagamento/acordo e confissão não são atos autorizados por esta skill.
• Cotejo dirigido não certifica todas normas locais/complementares, precedentes integrais, cálculo, caso ouLLM.
• Recesso: suspensão conforme Res360art39§3/Res379, inclusive recursos, ressalvadas cautelar, auditoriaBGU e IN81/2018; conferir calendário e normas temporais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
