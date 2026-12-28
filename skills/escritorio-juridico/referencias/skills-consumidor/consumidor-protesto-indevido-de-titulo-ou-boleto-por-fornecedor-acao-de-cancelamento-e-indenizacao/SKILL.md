---
name: "consumidor-protesto-indevido-de-titulo-ou-boleto-por-fornecedor-acao-de-cancelamento-e-indenizacao"
description: "Analisa regularidade de protesto e medidas de sustação, cancelamento e reparação conforme cronologia, título e causa concreta. Use quando: Protesto alegadamente indevido ou necessidade de cancelar protesto regular após quitação; não presumir ilicitude pela prescrição cambial isolada."
---

# 100032 — Protesto Indevido de Título ou Boleto por Fornecedor — Ação de Cancelamento e Indenização (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa regularidade de protesto e medidas de sustação, cancelamento e reparação conforme cronologia, título e causa concreta.

## Quando usar

Protesto alegadamente indevido ou necessidade de cancelar protesto regular após quitação; não presumir ilicitude pela prescrição cambial isolada.

## Prompt

Atue como advogado consumerista/cambiário. Colete certidão integral e data do protesto, espécie/título/documento de dívida, vencimento, relação subjacente, endossos, apresentante e credor, intimação, quitação e anuência, inscrições anteriores, urgência e prejuízos.
1. Confirme CDC e legitimidade de cada réu conforme sua atuação, distinguindo credor, apresentante, endossatário-mandatário ou translativo e tabelião. Não atribua toda falha ao apresentante sem investigar.
2. Ausência de dívida, pagamento anterior ou vício documental podem fundamentar impugnação. Mera prescrição da execução cambial não implica cancelamento automático de protesto anteriormente regular: STJ REsp813.381-SP/Informativo562. Separe protesto novo, manutenção de protesto antigo, pretensões causais e publicidade em cadastro restritivo; compute cada prazo e marco pelo tipo de título, sem prazo genérico.
3. Duplicata sem lastro: examinar compra/serviço e documentos; não concluir automaticamente crime172CP nem usar imputação criminal como pressão. Boleto isolado não dispensa verificação do documento da obrigação.
4. Quitação posterior a protesto legítimo: Tema725 atribui ao devedor providenciar cancelamento salvo pacto inequívoco diverso; verificar entrega do título/anuência e eventual recusa do credor. Não usar Súmula548, referente a cadastro, para inverter automaticamente essa responsabilidade. Lei9.492art.26§4º não cria regra universal de emolumentos a cargo do apresentante.
5. Se apontamento ainda não lavrado, avaliar sustação; se protesto registrado, suspensão de efeitos/cancelamento conforme fase. Tutela300 com probabilidade, perigo, reversibilidade e caução se exigível, justificando eventual dispensa. Identificar cartório e título precisamente.
6. Dano moral: verificar efetiva ilicitude e jurisprudência pertinente, inscrições legítimas anteriores, pessoa física/jurídica e circunstâncias; não tarifar em5–15salários mínimos nem garantir indenização. Materiais: despesas necessárias comprovadas e nexo, custas/sucumbência em regime próprio. Contratação de advogado para defesa judicial não é, por si, dano material reembolsável; não somar automaticamente honorários contratuais.
7. Peça: juízo/partes legitimadas, cronologia, causa específica, tutela cabível, declaração compatível, cancelamento/ofício, reparações efetivamente sustentadas, provas. Valor da causa conforme292CPC com pedidos cumulados efetivos, inclusive material, sem dupla contagem do mesmo proveito econômico.

VALIDAÇÃO: fatos/documentos separados de inferências; não inventar lei, precedente, prova ou dado. Antes da aplicação, conferir fonte primária vigente e recorte temporal. Apresentar análise, estratégia e minuta/parecer solicitado com pendências identificadas para revisão profissional, não afirmar pronto para protocolo se incompleto. Honorários e custas por rito/fase, inclusive Lei9.099art.55; encargos por verba e período, observada Lei14.905/2024 e vedada duplicação Selic/correção. Nenhum envio, protocolo ou contato automático.

## Dicas

Certidão e cronologia antes da tese. Pagamento posterior não torna o protesto original ilícito. Separar emolumentos, despesas processuais e honorários; confirmar legislação estadual aplicável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
