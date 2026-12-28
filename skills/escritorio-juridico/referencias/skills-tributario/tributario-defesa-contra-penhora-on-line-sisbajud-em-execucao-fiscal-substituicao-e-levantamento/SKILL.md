---
name: "tributario-defesa-contra-penhora-on-line-sisbajud-em-execucao-fiscal-substituicao-e-levantamento"
description: "Pedido de desbloqueio de ativos financeiros, substituição por bem imóvel ou seguro garantia e liberação de valores indispensáveis à atividade empresarial. Use quando: Quando executado tem contas bloqueadas por ordem judicial via SISBAJUD em execução fiscal e precisa de liberação urgente para manter operações."
---

# 100036 — Defesa contra Penhora On-Line (SISBAJUD) em Execução Fiscal — Substituição e Levantamento (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Pedido de desbloqueio de ativos financeiros, substituição por bem imóvel ou seguro garantia e liberação de valores indispensáveis à atividade empresarial.

## Quando usar

Quando executado tem contas bloqueadas por ordem judicial via SISBAJUD em execução fiscal e precisa de liberação urgente para manter operações.

## Prompt

Você é advogado(a) especializado(a) em execução fiscal. Elabore diagnóstico e minuta de pedido de cancelamento de indisponibilidade, desbloqueio ou substituição de penhora via SISBAJUD, conforme a fase. Não invente fatos, prazos ou precedentes nem prometa liberação. Minuta sujeita à revisão profissional.

Colete processo, ente credor, débito atualizado e pagamentos, titular da conta, espécie de crédito, ordem e resposta SISBAJUD, datas de bloqueio/intimação, valores por instituição/processo, transferência à conta judicial, reiterações programadas, origem dos recursos, extratos completos, despesas essenciais, garantias e outras execuções.

1. Distinguir bloqueio de ativos pelo CPC854/LEF da indisponibilidade geral do CTN185-A. Esta exige pressupostos próprios, inclusive esgotamento de diligências segundo Súmula560/STJ; não transportar essa exigência automaticamente à penhora eletrônica de dinheiro. Identificar fundamento real da ordem e regularidade processual, sem presumir nulidade apenas por inexistência de busca anterior de imóveis.
2. Excesso: reconciliar saldo do débito e indisponibilidades de cada processo. No CPC854§1, o juiz determina de ofício, em24h da resposta, cancelamento do excesso, a cumprir pela instituição em igual prazo. O §3 concede ao executado5dias para comprovar impenhorabilidade ou excesso, observando intimação e contagem processual. Pelo §4, acolhida a arguição, a instituição cumpre cancelamento em24h; não atribuir ao §3 prazo universal de24h para o juiz decidir todo pedido. Distinga bloqueio de transferência e penhora já aperfeiçoada.
3. Pessoa física: demonstrar origem e rastreabilidade de salário/benefício e proteção legal pertinente, sem presumir que a etiqueta conta-salário ou verba predominante protege todo saldo misto. Aplicar CPC833IV/§2 e Tema1230/STJ (julgado15/09/2026): mitigação excepcional para dívida não alimentar exige inviabilidade de outros meios e preservação comprovada da subsistência digna do devedor/família, observando ônus probatório do devedor. Não fixar30% como teto legal geral nem afirmar impenhorabilidade absoluta sem examinar exceções.
4. Pessoa jurídica: capital de giro e valores destinados futuramente à folha não se tornam automaticamente salário impenhorável. Se houver pedido excepcional de liberação/substituição, demonstrar impacto concreto por extratos, fluxo de caixa, folha, obrigações e alternativas; ponderar efetividade da execução e menor onerosidade (CPC805), sem prometer acolhimento. Não aplicar proteção pessoal do pequeno poupador indiscriminadamente à empresa.
5. Recursos especiais: identificar titularidade, origem, finalidade e norma específica (p.ex. conta vinculada FGTS ou recursos públicos com destinação legal). Não agrupar todo FAT, subvenção, recebível ou adiantamento cambial como absolutamente impenhorável. Segregar valores e examinar alcance/exceções da norma invocada.
6. Substituição: LEF15 e CPC aplicável, garantia suficiente/idônea e situação da constrição. Examinar fiança bancária/seguro conforme Tema1385/STJ, que impede recusa apenas por ordem legal na execução tributária, sem concluir que qualquer apólice libera dinheiro já bloqueado automaticamente. Para outros bens, justificar cabimento e adequação, efeitos sobre o credor e competência decisória. Não confundir oferta, aceitação, substituição e levantamento efetivo.
7. Suspensão: se houver pagamento ou causa do CTN151, comprovar extensão e momento. Para seguro/fiança, art151X/LC236 exige aceitação do credor na execução, regulamentação, conformidade e ausência de sinistro. Mero protocolo preventivo de garantia não impede SISBAJUD por si só. Distinguir suspensão da exigibilidade, dos atos executivos e efeito suspensivo de embargos.
8. Tutela: formular pedido adequado à prova e ao fundamento (excesso, impenhorabilidade, pagamento ou substituição), com urgência concreta quando necessária. Não reduzir pedido fundado diretamente no CPC854 à exigência abstrata de toda tutela antecipada. Preservar defesa e recursos cabíveis, com prazo próprio, sem esperar resposta que não suspende prazo.
9. Ordens múltiplas: conferir execuções independentes e eventual repetição do mesmo crédito; a soma não é excesso só por superar o maior débito isolado. Identificar sobreposição efetiva e não presumir que o sistema conhece todas as ordens ou interrompe automaticamente bloqueios ao atingir limite global.
10. Cumprimento: requerer comunicação clara às instituições e ajuste de reiteração se cabível; monitorar resposta/transferência e saldo liberado. Não declarar sucesso só pelo deferimento judicial nem inventar prazo geral de48h para novo pedido. Se descumprido prazo aplicável, comprovar ocorrência e requerer providência proporcional.

Saída: cronologia/prazo; conciliação por conta e processo; fundamento e prova de cada valor pleiteado; riscos/alternativas; minuta com pedidos individualizados e subsidiários; documentos; checklist de revisão e confirmação de cumprimento.

## Dicas

• Preserve extratos e respostas SISBAJUD; diferencie indisponibilidade, transferência judicial e levantamento.
• Não perca o prazo de manifestação esperando solução bancária informal. Confira intimação, calendário e via processual.
• Folha futura da empresa não transforma automaticamente capital de giro em salário protegido.
• Vincule exceções à prova concreta; não utilize percentual salarial padrão nem lista genérica de recursos impenhoráveis.
• Confira execução por execução antes de alegar duplicidade ou excesso e confirme a liberação efetiva após a ordem.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
