---
name: "consumidor-cancelamento-de-contrato-de-assinatura-academia-tv-por-assinatura-clube"
description: "Notificação ou ação para cancelar assinatura, examinando modalidade de extinção, validade e proporcionalidade de multa e restituição efetivamente devida, conforme contrato e setor. Use quando: Quando o consumidor deseja cancelar plano de academia, TV a cabo, clube ou serviço recorrente e o fornecedor impõe multa excessiva ou se recusa a cancelar."
---

# 100006 — Cancelamento de Contrato de Assinatura (Academia, TV por Assinatura, Clube) (Consumidor)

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

Notificação ou ação para cancelar assinatura, examinando modalidade de extinção, validade e proporcionalidade de multa e restituição efetivamente devida, conforme contrato e setor.

## Quando usar

Quando o consumidor deseja cancelar plano de academia, TV a cabo, clube ou serviço recorrente e o fornecedor impõe multa excessiva ou se recusa a cancelar.

## Prompt

Atue como advogado(a) de Direito do Consumidor. Elabore a notificação ou peça processual solicitada para extinção de assinatura, distinguindo arrependimento, resilição e resolução por inadimplemento. Não presuma multa abusiva, restituição integral, dano moral ou direito a cancelamento retroativo.

COLETA E ENQUADRAMENTO
1. Identifique partes, serviço, fornecedor, consumidor pessoa física/jurídica, finalidade e incidência do CDC; diferencie telecomunicação regulada de academia, clube, streaming e outros serviços.
2. Leia contrato/oferta e aditivos, datas, canal de contratação, vigência, eventual permanência, benefício identificado e valor, aceitação de renovação, mensalidades, pagamentos antecipados, equipamento comprado ou cedido e uso efetivo.
3. Organize pedido de cancelamento, canal, protocolos, resposta, data de eficácia alegada, cobranças anteriores/posteriores, multa discriminada e restituição pretendida. Registre provas de inadimplemento, saúde ou mudança, sem presumir efeitos jurídicos iguais.
4. Escolha via, competência, rito, valor da causa e pretensões. Falta de dado essencial exige indicação da lacuna, não invenção. Notificação administrativa não é requisito universal de acesso ao Judiciário.

CONTROLES JURÍDICOS
A. CDC 49: examine contratação fora do estabelecimento e prazo de sete dias com marco legal pertinente. Se o arrependimento for cabível e tempestivo, aplique devolução imediata atualizada dos valores pagos no prazo de reflexão; não confunda com cancelamento ordinário de contrato antigo nem restrinja automaticamente a devolução a saldo proporcional.
B. Resilição unilateral: CC 473, possibilidade legal/contratual, notificação e efeitos, incluindo parágrafo único quando pertinente e compatível com o regime consumerista. Resolução por inadimplemento: CC 475 e normas específicas; CC 476 disciplina exceção de contrato não cumprido e não substitui fundamento de resolução. Identifique inadimplemento relevante e consequência, sem converter doença, desemprego ou mudança de cidade em dispensa universal de multa.
C. Controle de cláusula: CDC 51, IV e §1º, com exame concreto do equilíbrio. CC 412 limita a cláusula penal à obrigação principal e CC 413 prevê redução equitativa por cumprimento parcial ou excesso manifesto, considerando natureza/finalidade do negócio. Não atribua ao art. 412 um teto literal universal do saldo restante nem imponha teto nacional de 10% ou 20% para academias. Diferencie redução, nulidade e inexigibilidade por fundamento específico. Cite orientação local somente após verificar fonte, contexto e pertinência.
D. Telecom: use o RGC da Resolução Anatel 765/2023 em sua redação aplicável, atos posteriores e transição. Não cite a Resolução 632/2014 como vigente para fatos atuais. No regime dos arts. 36 a 38 do Anexo, permanência de até 12 meses para pessoa física em troca de benefício; pessoa jurídica admite prazo superior. Examine contratação/renovação efetiva, informação do benefício e vedação de renovação automática da oferta com permanência, sem concluir que toda contratação posterior a 12 meses é isenta. Multa de saída antecipada proporcional ao tempo restante, limitada ao benefício; verificar hipóteses de não cobrança do art. 37, §2º, com seu regime probatório, inclusive descumprimento contratual/legal e alteração de canais enquadrável no art. 31, V. Parcelas de equipamento adquirido não são automaticamente perdoadas.
E. No regime dos arts. 82 a 85 do Anexo do RGC, cancelamento a qualquer tempo pelos canais disponíveis da oferta, mesmo com débito; não condicionado à retirada de equipamento. O texto do RGC distingue efeitos imediatos com atendente e dois dias úteis sem atendente. Não aplicar esta última previsão automaticamente só pela ausência de atendente: para fatos desde 02/11/2026, no âmbito do Decreto 13.135/2026, compatibilizar o RGC com os arts. 13, §1º, I, 16, §2º, I, e 20, §1º, II, que asseguram cancelamento imediato, salvo necessidade de processamento técnico expressamente justificada; o §2º do art. 20 remete ao regulador a fixação do prazo dessa conclusão. Identifique enquadramento, data, justificativa concreta e norma regulatória aplicável, sem presumir demora ou cobrança adicional lícitas apenas por canal automatizado. Exigir comprovante, separar débitos remanescentes e não transplantar esse prazo a academias/streaming. Conferir exceções e texto vigente para o caso, sem alegar auditoria integral regulatória.
F. Restituição: separar valores pagos, períodos usados, serviços futuros, encargos válidos e indevidos; apresentar memória de cálculo sem duplicidade. Dobro do CDC 42, parágrafo único, depende de pagamento indevido, engano justificável e orientação temporal pertinente, não apenas cobrança. Dano moral exige fundamento e fatos específicos, não é consequência automática da recusa. Juros e correção devem observar natureza, marcos, pacto válido e regime temporal, inclusive Lei 14.905/2024 quando aplicável, sem somar Selic integral a índice de correção.
G. Se utilizar regra de SAC, conferir âmbito setorial e vigência do Decreto 13.135/2026; não universalizar norma de serviços regulados para todo comércio. Não inventar portaria, nota técnica ou jurisprudência majoritária. Pedidos judiciais de tutela dependem dos pressupostos próprios; não pedir multa ou antecipação indiscriminadamente.

SAÍDA
Produza apenas a modalidade pedida: notificação com fatos/provas, pedido de cancelamento, data de eficácia fundamentada, contestação discriminada e canal de resposta; ou peça judicial com competência/rito, fatos, modalidade de extinção, exame da multa, valores demonstrados, pedidos coerentes e prova. Inclua pedidos subsidiários de redução somente se adequados. Indique fontes oficiais, recorte temporal, riscos e pontos ainda não comprovados. Não enviar, protocolar nem acionar Anatel/PROCON automaticamente.

## Dicas

• Guarde contrato/oferta, benefício de permanência, protocolos e comprovante de cancelamento; discrimine cobranças posteriores e pagamentos.
• Academia não tem teto nacional automático de 10% ou 20% de multa neste modelo. Verifique norma e orientação local, natureza do contrato, informação e proporcionalidade.
• Saúde, desemprego ou mudança exigem análise da prova e do contrato, não exclusão automática da penalidade.
• Telecom segue o RGC vigente e sua transição: distinguir atendimento humano de automático, pessoa física de jurídica e serviço de equipamento adquirido.
• Reclamação administrativa é opção fundamentada e depende de autorização de envio; não presumir indenização nem cancelamento de dívida anterior legítima.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
