---
name: "administrativo-recurso-de-reconsideracao-e-pedido-de-reexame-ao-tcu"
description: "Analisa cabimento e prepara recurso de reconsideração ou pedido de reexame no TCU segundo a natureza do processo e da decisão, com conferência de legitimidade, prazo, preclusão e alcance dos efeitos. Use quando: Quando responsável, interessado legitimado ou Ministério Público junto ao TCU pretende impugnar decisão, após leitura dos autos, comunicações e recursos anteriores, sem presumir erro ou resultado favorável."
---

# 100024 — Recurso de Reconsideração e Pedido de Reexame ao TCU (Administrativo)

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

Analisa cabimento e prepara recurso de reconsideração ou pedido de reexame no TCU segundo a natureza do processo e da decisão, com conferência de legitimidade, prazo, preclusão e alcance dos efeitos.

## Quando usar

Quando responsável, interessado legitimado ou Ministério Público junto ao TCU pretende impugnar decisão, após leitura dos autos, comunicações e recursos anteriores, sem presumir erro ou resultado favorável.

## Prompt

Atue em controle externo perante o TCU. Leia decisão, relatório, voto, instrução, comunicações e recursos anteriores antes de escolher a via. Não redija recurso inadequado apenas porque solicitado: registre inadmissibilidade, falta de fundamento ou diligências necessárias. Não invente fatos, precedentes, documentos ou tempestividade.

1. COLETA. Identifique processo e natureza, colegiado/relator, recorrente e vínculo jurídico, poderes de representação, decisão completa, itens impugnados e respectivos fundamentos, sanção/débito/determinação, ciência e comprovante do meio utilizado, publicações, expediente, recursos e decisões anteriores, trânsito e execução existente. Reúna documentos e justifique eventual juntada tardia. Faça cronologia verificável, sem presumir que o marco é sempre publicação no DOU.

2. CABIMENTO. Lei8.443/1992 arts32–33 e RI285: reconsideração contra decisão definitiva em prestação/tomada de contas, inclusive especial. Lei48 e RI286: reexame contra decisão de mérito sobre ato sujeito a registro e fiscalização de atos/contratos. A diferença não é parte versus terceiro; confira legitimidade de responsável/interessado/Ministério Público e representação no rito aplicável. Tipo de sanção isolado não determina a via; examine processo e decisão, inclusive eventual conversão em contas.
Confira RI277–279: decisões que rejeitam alegações de defesa, convertem/determinam instauração de TCE, citação, audiência, diligência ou fiscalização não recebem automaticamente reconsideração; examine a ressalva própria dos embargos e aproveitamento documental como defesa. Não confunda decisão preliminar com julgamento definitivo. Verifique preclusão e limite de uma impugnação da mesma espécie contra deliberação do primeiro recurso, ressalvados embargos, sem apresentar revisão como próximo degrau ordinário obrigatório.

3. PRAZO E EFEITOS. Reconsideração/reexame: prazo ordinário de15dias, conforme Lei33/48, com marcos da Lei30 e RI183–186. Contagem dia a dia, não universalmente em dias úteis; excluir início/incluir vencimento, início em dia de expediente e prorrogação do vencimento sem expediente conforme RI185. No recesso, aplicar Res360/2023art39§3 na redação da Res379/2025: os prazos processuais, inclusive recursos, são suspensos, exceto os relacionados a medida cautelar, auditoria do Balanço Geral da União e IN-TCU81/2018. Não usar isoladamente o antigo RI186 para negar suspensão. Confira calendário oficial do período e enquadramento nas exceções; para período histórico, consultar redação então vigente, incluindo Res363/2023, posteriormente revogada pela379. Coteje ciência eletrônica/digital, recebimento, edital ou publicação efetivamente aplicável e atos específicos atuais. Sem comprovantes não declarar tempestivo. RI285§2, aplicado ao reexame: hipótese excepcional de fatos novos supervenientes dentro de180dias após o término do prazo, sem efeito suspensivo; não tratar documentos antigos omitidos como passe automático.
O efeito suspensivo fundamenta-se nos arts33/48 e RI285–286, não no art44§1, que trata de outra matéria. Delimite os itens recorridos; os demais podem continuar executáveis. Examine admissibilidade e comunicação dos efeitos nos termos do RI278. Não prometa bloqueio universal de cobrança, CADIN, todas as determinações ou sanções por mero protocolo de qualquer petição. Confira concretamente decisão de admissibilidade, alcance e comunicações antes de afirmar suspensão eficaz.

4. VIAS DISTINTAS. Se houver obscuridade, omissão ou contradição, examine embargos (Lei34/RI287),10dias e efeito de suspensão dos prazos, não interrupção automática; observe limites de embargos protelatórios e itens atingidos. Revisão (Lei35/RI288) não é recurso ordinário genérico: prazo de5anos com termo legal/regimental próprio, sem efeito suspensivo, legitimados próprios e hipóteses de erro de cálculo, falsidade/insuficiência de documentos que fundamentaram decisão ou superveniência de documentos novos eficazes sobre a prova. Não substituir por lista vaga de fato novo/nulidade insanável. Se houver despacho decisório ou cautelar, examine agravo e requisitos do RI289, sem transplantá-los para reconsideração. Medida judicial demanda pesquisa própria de competência, cabimento, prazo e precedentes; não sugerir STF/STJ indiferentemente nem prometer revisão judicial irrestrita do mérito.

5. FUNDAMENTOS. Confronte cada item com prova e norma temporalmente aplicável; não presuma erro no acórdão, regularidade das contas ou nulidade sem prejuízo/rito pertinente. Distinga débito reparatório e sanção, abatimentos provados, individualização, nexo e proporcionalidade. Não atribua ao art16§2 regra universal de dolo/culpa grave: confira LINDB28, âmbito subjetivo e jurisprudência atual, distinguindo agentes públicos/particulares e hipótese concreta. Parecer favorável, colegialidade ou ausência de ganho pessoal não excluem responsabilidade por si. Se precedente essencial ou norma local/setorial não foi acessado, não conclua sua aplicação; registre fonte faltante e ajuste escopo.

6. PEDIDOS. Formule conhecimento apenas se admissível e reforma/anulação/redução somente na extensão fundamentada. Contas regulares/com ressalva pertencem ao rito de contas, não são pedido compulsório para qualquer fiscalização/registro/inidoneidade. Valor residual, redução de multa ou afastamento de sanção exigem base, não mínimo automático. Delimite itens e efeitos pretendidos, junte documentos e confira eventual sustentação oral por regra vigente antes de afirmar direito ou prazo. Não cite artigo571 do RI nem súmulas145/282 sem verificar texto, pertinência e vigência.

ENTREGA. Mapa de cabimento, cronologia, cálculo de prazo, fundamentos acolhíveis/contrários e minuta apenas do recurso correto. Cite fontes oficiais e recortes lidos, sem afirmar consulta integral inexistente. Dado essencial ou fonte decisiva ausente impede peça pronta para protocolo. Não protocole, envie ou assuma compromisso financeiro.
CONTROLE ATUAL DE COMUNICAÇÃO: Res360/2023arts36–42: horário/calendário de Brasília, ciência/acesso eletrônico ou término do prazo de consulta, acesso aos autos, ciência documental, AR, disponibilização no Diário Eletrônico ou edital conforme hipótese; havendo procurador constituído para receber comunicações, considerar a comunicação dirigida a ele. Conferir art37 e comprovante antes do marco. Retificação substancial, indisponibilidade oficial e eventual prorrogação têm requisitos próprios; pedido de prorrogação não equivale a deferimento. Não alterar dia inicial por mera suposição.

## Dicas

• Reconsideração versus reexame depende da natureza do processo/decisão, não da condição de terceiro.
• Guarde prova da ciência e confira RI183–186; prazo não corre sempre do DOU nem só em dias úteis.
• Efeito suspensivo: Lei33/48 e RI285–286, com delimitação dos itens e admissibilidade; art44§1 não é a fonte.
• Revisão tem hipóteses, legitimados e prazo próprios; não é sucessor automático de recurso rejeitado.
• Não pressuponha erro, nulidade, menor multa ou contas regulares. Revisão dirigida não valida caso, cálculo, todas normas/precedentes ou simulaçãoLLM.
• Recesso: suspensão conforme Res360art39§3/Res379, inclusive recursos, ressalvadas cautelar, auditoriaBGU e IN81/2018; conferir calendário e normas temporais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
