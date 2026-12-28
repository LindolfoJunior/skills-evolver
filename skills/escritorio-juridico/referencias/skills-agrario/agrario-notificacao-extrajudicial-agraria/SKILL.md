---
name: "agrario-notificacao-extrajudicial-agraria"
description: "Prepara notificação agrária adequada à finalidade, contrato e regime, com fatos/valores, destinatário, forma, prazo e efeitos sustentados, distinguindo oferta de preferência, retomada, mora e contas. Use quando: Quando comunicação formal é útil ou exigida para providência específica. Confirme hipótese e efeito antes de afirmar indispensabilidade, mora ou prazo; minuta não prova envio/ciência."
---

# 100052 — Notificação Extrajudicial Agrária (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara notificação agrária adequada à finalidade, contrato e regime, com fatos/valores, destinatário, forma, prazo e efeitos sustentados, distinguindo oferta de preferência, retomada, mora e contas.

## Quando usar

Quando comunicação formal é útil ou exigida para providência específica. Confirme hipótese e efeito antes de afirmar indispensabilidade, mora ou prazo; minuta não prova envio/ciência.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: notificante/notificado e poderes/endereços; natureza real da relação, contrato verbal/escrito e prova, imóvel/área/atividade; finalidade e obrigação/fato, datas, preço/condições/conta e documentos; prazo/termo/colheita, propostas/retomada e ciência; forma exigida/pactuada e tentativas/respostas; providência pretendida e urgência.

1. ESCOLHA A HIPÓTESE. Não misturar aviso de venda/preempção, preferência de renovação, retomada, cobrança/mora e apuração de contas. Estatuto92–96/Decreto59.566 vigentes têm regras obrigatórias e alterações; contrato verbal pode ser provado no âmbito legal, sem artigo inventado. Natureza, perfil/atividade, poderes e disponibilidade importam, não só rótulo do contrato.

2. MORA/INADIMPLEMENTO. Identifique obrigação/vencimento e necessidade de interpelação no regime, prova do saldo e conta de encargos. Art.32/Decreto contém hipóteses de despejo e purgação na falta de pagamento em seu parágrafo único, no processo e prazos próprios. Não inventar §3º, prazo extrajudicial universal30dias ou importar automaticamente Lei8.245art62. Prazo concedido para resposta/pagamento deve ser identificado como negocial/contratual/legal conforme fundamento e não eliminar oportunidade legal de purgação.

3. VENDA/PREFERÊNCIA. Art.92,§3º prevê30dias de notificação válida com condições iguais; §4º tem pretensão de haver imóvel mediante depósito e requerimento no prazo de seis meses do registro/transcrição, conforme requisitos. Notifique negócio/objeto/preço e todas condições relevantes com prova de entrega, sem dizer silêncio renuncia para sempre a qualquer venda futura/modificada ou que falta de aviso garante adjudicação sem depósito/requisitos. Perfil e outras preferências exigem lei/jurisprudência atual. Parceria não recebe preempção de compra automática.

4. RENOVAÇÃO/RETOMADA E CONTAS. Art.95,IV/V e Decreto22 tratam das notificações do arrendador no âmbito e marco de seis meses para propostas/retomada; VI é subarrendamento, não aviso de retomada. Prazo/atividade, colheita, força maior, finalidade e efeitos da falta de aviso exigem cronologia, sem não renovação livre ao simples termo ou universal30dias para desocupar. Decreto13 distingue3/5/7anos conforme hipótese, não5para toda pecuária nem1para toda parceria. Contas de parceria dependem aporte/riscos, resultados, prova e disciplina atual96, sem art.96-A fictício ou percentagem universal. Conceda prazo justificado para esclarecimento/contas, sem simular título executivo ou rescisão já ocorrida.

5. CONTA E MINUTA. Art.95,XII tem base legal e limite15%com exceção30%nas condições, sem teto10%por ser pecuária, nem base 'terra nua de mercado' automática. Preço em dinheiro e pagamento em produto têm distinção e jurisprudência atual. Se apto, redija qualificação/poderes, imóvel/relação, finalidade específica, fatos/documentos e conta transparente, fundamento, providência pedida/prazo correto, condições de resposta e consequências juridicamente possíveis, data/assinaturas em branco e anexos. Não usar ameaça penal/retirada irregular ou certeza de condenação.

6. FORMA E VALIDAÇÃO. Diferencie notificação pelo serviçoRTD,AR, ato judicial ou meio eletrônico, com identidade/teor/entrega/certidão e exigência do regime. LRP160 não é fundamento universal de toda notificação; confira atribuição/procedimento atual pertinente, inclusive161 e normas locais/CNJ conforme ato. RTD não é único meio válido em toda hipótese, eAR/email/WhatsApp não são inválidos por natureza. Cheque destinatário/poderes, negócio/finalidade, norma/prazo/conta, prova e efeitos antes de concluir. Produção do texto não equivale a envio, recebimento, mora ou rescisão consumados.

## Dicas

• Minuta não prova envio/ciência; forma e efeito dependem da hipótese e documentação.
• Art32 não tem §3º com purga extrajudicial universal30dias; não importar locação urbana por rotina.
• Venda:30dias da notificação e seis meses do registro são hipóteses distintas, com requisitos próprios.
• Retomada/renovação: arts95IV/V e Decreto22, sem aviso livre ao simples termo ou artigoVI invertido.
• Preço não tem teto10%pecuária; prazos3/5/7 e quotas de parceria dependem das condições legais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
