---
name: "agrario-penhor-agricola-e-pecuario-defesa-em-execucao"
description: "Analisa penhor agrícola ou pecuário e defesa contra cobrança/constrição, com objeto, constituição, registro, substituição, extensão da garantia e proteção legal, sem confundir extinção do penhor com quitação da dívida. Use quando: Quando safra, animais ou equipamentos estão vinculados em penhor ou são alcançados em execução. Leia título e atos para distinguir invalidade, perecimento, substituição, preferência e excesso."
---

# 100032 — Penhor Agrícola e Pecuário — Defesa em Execução (Agrário)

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

Analisa penhor agrícola ou pecuário e defesa contra cobrança/constrição, com objeto, constituição, registro, substituição, extensão da garantia e proteção legal, sem confundir extinção do penhor com quitação da dívida.

## Quando usar

Quando safra, animais ou equipamentos estão vinculados em penhor ou são alcançados em execução. Leia título e atos para distinguir invalidade, perecimento, substituição, preferência e excesso.

## Prompt

Atue como advogado(a) de direito agrário, crédito e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente contratação, cálculo, pagamento, ciência, prazo, enquadramento, prova, consulta ou precedente. Separe fato comprovado, alegação e hipótese. Documento ausente exige diligência, não nulidade ou regularidade presumida. Não negocie, pague, assine, envie, protocole ou pratique ato por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado.

DADOS: partes/poderes e proprietário dos bens; contrato/cédula/aditivos, natureza da dívida e garantias; bens, safra/rebanho/identificação/quantidade/local, registros e graus; vencimentos/pagamentos e saldo; perdas/substituições/seguros e prova; autorização de venda/cessão; processo, citação, penhora, avaliação, depósito/leilão, ciência e urgência; exploração familiar e outros direitos.

1. OBJETO/CONSTITUIÇÃO. Penhor de bens móveis/safra/rebanho difere de hipoteca do imóvel e alienação fiduciária. Leia CC 1.431–1.446 e DL 167 no âmbito cedular, especialmente arts. 14–15 e 56–71; CPR tem Lei 8.929 própria. Não classificar DL 167, arts. 56–68, como capítulo só agrícola e 69–79 como só pecuário: as disposições têm objetos diversos. No penhor rural a posse pode permanecer com o devedor, sem inexistência de garantia pela ausência de entrega física. Examine instrumento, legitimidade, anuência de terceiro, descrição permitida, registro competente, aditivos, prazo, extensão e prioridade; não exigir documento vedado por regra específica ou invalidar todo título pela ausência de requisito de outro tipo.

2. SUBSISTÊNCIA/PERECIMENTO. CC 1.436–1.437 diferencia extinção e cancelamento registral; perda do objeto não implica automaticamente extinção da obrigação. Leia CC 1.439, 1.443 e 1.446, DL 167, arts. 57–58/61–65, e título: frustração/insuficiência de colheita, safra seguinte, substituição de animais, reforço e seguro/sub-rogação têm efeitos próprios. Não liberar garantia nem dívida apenas por morte de animais ou safra perdida, sem examinar bens substitutos, indenização, obrigação e causa da perda. Venda de animais apenhados exige consentimento escrito no âmbito CC 1.445/DL 167, art. 59; não invocar art. 73 como autorização de livre venda de fungíveis. Retirada, venda antecipada, depósito ou substituição dependem de contrato/lei/ato competente; não orientar alienação autônoma.

3. COBRANÇA/CONSTRIÇÃO. DL 167, art. 69, protege bens cedularmente vinculados contra outras dívidas no alcance e com interpretação pertinente, não imuniza contra a própria garantia ou todo credor privilegiado por frase genérica. Penhor não confere benefício de ordem universal ao avalista/garantidor. Verifique dívida garantida, solidariedade/fiança/aval e condições. Identifique bem indevido, grau/preferência, avaliação e depreciação, proporção da constrição e meio menos oneroso igualmente eficaz; não opor preservação da empresa como dispensa automática da garantia. Não existe proteção universal de rebanho mínimo/safra inteira pela subsistência: exige fundamento específico e prova.

GARANTIAS/PROTEÇÃO. Separe imóvel rural, penhor de safra/rebanho, equipamento, hipoteca, alienação fiduciária, aval e fiança. Pequena propriedade rural não equivale a um módulo fiscal nem a qualquer fazenda: identifique módulo fiscal municipal, área e continuidade dos terrenos, exploração familiar e prova dos requisitos. CF 5º, XXVI, CPC 833, VIII, Lei 8.629, art. 4º, e Temas 961/STF e 1234/STJ têm objetos e alcance próprios; o executado deve provar a exploração familiar. Não confundir com bem de família residencial da Lei 8.009/1990 ou presumir que residência protege toda área rural. CPC 833, V e § 3º, contempla equipamentos/implementos/máquinas agrícolas no âmbito pessoal legal e exceções para financiamento com garantia e dívidas alimentar, trabalhista ou previdenciária; examine também § 1º e jurisprudência pertinente. Não declarar toda ferramenta, safra, rebanho ou imóvel impenhorável por ser produtivo. Outorga, poderes e direitos de terceiro exigem regime de bens, natureza do ato, legitimidade e efeitos: falta de outorga não anula automaticamente toda dívida/cédula, nem aval, fiança e garantia real se confundem. CC 1.647–1.650 e normas/jurisprudência especiais devem ser cotejados no caso.

VIA E PRAZO. Identifique título, obrigação, procedimento e fase: execução extrajudicial, cumprimento de sentença, conhecimento ou procedimento extrajudicial não têm a mesma defesa. Embargos dos arts. 914–920 do CPC independem de garantia para serem apresentados; art. 915 prevê quinze dias contados pelos marcos aplicáveis do art. 231, com contagem processual e calendário, sem prazo universal da intimação da penhora. Efeito suspensivo depende do art. 919, § 1º, inclusive garantia suficiente e requisitos de tutela, não decorre de ajuizar revisional ou alegar perda de safra. Impugnação do art. 525 é do cumprimento de sentença. Exceção de pré-executividade exige matéria cognoscível nessa via e prova disponível sem dilação incompatível; não a usar para toda perícia contábil ou climática. Art. 917, §§ 3º–4º, exige valor correto e demonstrativo discriminado/atualizado para excesso quantitativo, com consequências se ausentes; não postergar todo cálculo para futura perícia. Contestação, recurso e petição contra penhora têm cabimento/marcos próprios. Tutela requer probabilidade, perigo, adequação e decisão; não informar suspensão já produzida.

4. PEÇA/VALIDAÇÃO. Se apto, redija a medida adequada com síntese, via/prazo, título/bens e atos, teses individualizadas, cálculo se excesso, prova e pedidos sustentados de liberação/substituição/redução/nova avaliação ou reconhecimento de efeito jurídico comprovado. Laudo veterinário/agrônomo, registros, inventário, seguro e perícia contábil dependem da controvérsia; não afirmar que foram produzidos. Confira objeto e dono, existência/registro/grau, extensão/substituição, saldo, atos/prazos e efeito preciso do pedido. Sem elemento essencial, diligência e minuta condicionada.

## Dicas

• Penhor rural pode manter bens com o devedor; não exige sempre tradição física.
• Perda do objeto, sub-rogação, cancelamento e quitação da dívida têm efeitos distintos.
• CC 1.443 trata de safra seguinte; 1.446, de animais substitutos e terceiros.
• Venda depende de consentimento no âmbito; DL 167, art. 73, não autoriza livre alienação.
• Máquina/rebanho produtivo não é protegido em toda situação; leia exceções e prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
