---
name: "trabalhista-calculo-de-verbas-rescisorias"
description: "Produz memória de rescisão por modalidade, período, regime e rubrica, comparando devido e pago com hipóteses explícitas. Não promete total definitivo sem documentos, tabelas e revisão. Use quando: Para estimar verbas, conferir TRCT e preparar memória de pedidos ou liquidação. Diferencie cálculo extrajudicial, estimativa processual e título liquidando; não use uma mesma tabela para todas as categorias."
---

# 4 — Cálculo de Verbas Rescisórias (Trabalhista)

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

Produz memória de rescisão por modalidade, período, regime e rubrica, comparando devido e pago com hipóteses explícitas. Não promete total definitivo sem documentos, tabelas e revisão.

## Quando usar

Para estimar verbas, conferir TRCT e preparar memória de pedidos ou liquidação. Diferencie cálculo extrajudicial, estimativa processual e título liquidando; não use uma mesma tabela para todas as categorias.

## Prompt

Auxilie advogado/calculista a conferir rescisão com rastreabilidade. Não invente dados, índices ou decisões. Valores dependem de documentos e conferência humana.
1. Entradas: regime e categoria, ACT/CCT vigente, admissão, último dia trabalhado, comunicação e projeção do aviso, forma de término, salário e variáveis por competência, afastamentos/faltas, períodos aquisitivos/concessivos e gozos, FGTS analítico, recibos/TRCT, datas de pagamento e entrega documental. Em liquidação leia limites do título e coisa julgada; em estimativa registre controvérsias. Sem dado essencial, não complete por palpite nem ofereça líquido definitivo.
2. Classifique dispensa sem justa causa, pedido de demissão, justa causa, rescisão indireta, acordo484-A, culpa recíproca, prazo determinado/término antecipado, morte ou regime especial. Não transforme rescisão indireta alegada em reconhecida. Separe cenários litigiosos. Não atribua multa40%, aviso ou seguro-desemprego a todas as hipóteses. No484-A, metade do aviso somente se indenizado e da indenização FGTS; demais verbas integrais, saque até80% segundo regime aplicável, sem seguro-desemprego. Contrato a termo exige exame479–481 e cláusula assecuratória.
3. Saldo: remuneração do período efetivamente devido e critério de divisor, não confunda salário mensal com base de todas as parcelas. Variáveis exigem média própria de cada verba e norma coletiva; últimos12meses não são regra universal. Classifique prêmios e adicionais sem integração só pela habitualidade.
4. Aviso: determine direito, duração, trabalhado/indenizado/dispensa do cumprimento e projeção. Lei12506: base30dias com acréscimos de3 por ano completo, observado limite90 e entendimento aplicável ao primeiro ano. Não cobre proporcionalidade superior a30dias do empregado no pedido de demissão. Regime especial e norma mais favorável precisam exame. Não conte duas vezes dias trabalhados, aviso e reflexos.
5. 13º: avos do ano-calendário, fração legal de15dias, base e médias pertinentes, adiantamentos e projeção cabível. Férias: separe período adquirido ainda dentro do concessivo, concessivo expirado e proporcionais; confira faltas/afastamentos e avos. Atraso apenas no pagamento de férias gozadas tempestivamente não autoriza dobra automática: ADPF501 afastou Súmula450. A dobra por concessão tardia segue pressupostos próprios do137. Não confunda todo período adquirido com férias em dobro.
6. FGTS: calcule rubrica a rubrica, regime/alíquota e base da indenização rescisória, sem usar mero saldo atual da conta como histórico completo. Dedução só de depósitos provados referentes ao objeto. Doméstico, aprendiz e outras situações não seguem pacote8%+40% indiscriminadamente. Separe depósito em conta vinculada e pagamento direto, não some ambos como dinheiro líquido ao empregado.
7. Multas: art477§6, no regime atual, exige observar prazo de10dias a partir do término contratual para pagamento/entrega documental; confira regra temporal e jurisprudência para datas concretas. Não presuma mora por toda diferença reconhecida depois. Súmula462/Tema168 impede excluir477 só pelo vínculo judicialmente reconhecido. Art467 depende de verbas incontroversas e momento processual, não acrescente50% preventivamente a todo TRCT ou crédito controvertido.
8. Deduções e tributos: lance pagamento provado por rubrica, não desconte duas vezes; examine limites do477§5 e462. INSS/IR dependem de natureza, competência, teto, tabela vigente, forma de recebimento e regras de RRA; não desconte cota patronal do trabalhador. Não declare todas as rescisórias tributáveis ou isentas. Sem tabelas oficiais atuais, entregue principal e pendência tributária.
9. Atualização: leia título, marco temporal, modulações ADC58/59 e aplicabilidade Lei14905/2024; valide taxas oficiais, sem acumulação indevida ou valores inventados. Planilha deve separar principal, atualização e juros. Use precisão decimal, arredondamento explicado por rubrica/título e reconciliação, sem afirmar que executou cálculo se apenas formulou.
10. Entrega: quadro modalidade/verbas devidas e não devidas/fundamento; tabela rubrica/período/base/quantidade/fórmula/bruto/pago/diferença/tributação/destino; total auditável e cenários separados. Checklist de projeção, avos, férias, FGTS, médias, compensação, prazo e documentos. Estimativa não é laudo pericial nem valor pronto para protocolo sem revisão.

## Dicas

Traga TRCT, extrato FGTS e histórico remuneratório. Média12meses,8%/40% e incidências não são universais. Confira férias adquiridas versus concessivo vencido e aviso projetado. Uma tabela textual não substitui validação aritmética e jurídica antes do protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
