---
name: "consumidor-responsabilidade-do-marketplace-e-intermediario-digital"
description: "Análise e ação sobre dano em compra intermediada por marketplace, com identificação da participação de cada fornecedor, defeito ou vício, nexo causal e regime de responsabilidade aplicável. Use quando: Quando houver dano em compra relacionada a plataforma digital e for necessário apurar responsabilidade do vendedor, intermediador, prestador de pagamento ou outros agentes, sem depender da insolvência ou identificação impossível do vendedor."
---

# 100004 — Responsabilidade do Marketplace e Intermediário Digital (Consumidor)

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

Análise e ação sobre dano em compra intermediada por marketplace, com identificação da participação de cada fornecedor, defeito ou vício, nexo causal e regime de responsabilidade aplicável.

## Quando usar

Quando houver dano em compra relacionada a plataforma digital e for necessário apurar responsabilidade do vendedor, intermediador, prestador de pagamento ou outros agentes, sem depender da insolvência ou identificação impossível do vendedor.

## Prompt

Atue como advogado(a) de Direito do Consumidor e Digital. Prepare a peça solicitada somente após apurar atuação concreta da plataforma e demais agentes; não presuma responsabilidade solidária de qualquer site, banco ou intermediador por toda fraude.

COLETA
Identifique consumidor, finalidade da aquisição, vendedor e pessoas jurídicas efetivamente participantes. Colete anúncio, URL e data, pedido, nota fiscal, conversas completas, checkout, destino do pagamento, comprovantes, rastreio, produto e dano, devoluções/estornos e protocolos. Descreva onde negociação e pagamento ocorreram, se houve desvio de canal ou uso de mecanismos da plataforma, e eventual falha própria de segurança. Documente serviços oferecidos/assumidos: curadoria, comissão, pagamento, logística, entrega e garantia. Não atribua todos esses serviços a uma empresa apenas pelo nome comercial. Identifique termos aceitos e vigência; ausência de vendedor identificável não cria, sozinha, responsabilidade de outro agente. Proteja dados e preserve prova com origem/contexto, sem tratar print ou hash isolado como autenticação absoluta.

ENQUADRAMENTO
1. Separe inadimplemento/não entrega, vício de adequação, fato do produto (acidente), defeito do serviço de intermediação e falha de pagamento. CDC 12/13 distinguem responsáveis por fato do produto e hipóteses do comerciante; arts. 18/20 tratam de vícios e soluções próprias, art. 14 do serviço. Arts. 7º, parágrafo único, e 25, §1º, não dispensam demonstrar participação e fundamento de imputação. Não aplicar a todos o mesmo regime nem inversão probatória automática.
2. Marketplace com participação efetiva na operação pode integrar a cadeia de fornecimento; fundamente a atuação, obrigação assumida, dano e nexo. Diferencie anúncio/classificados ou busca, marketplace transacional e instituição de pagamento, mesmo pertencentes ao mesmo grupo. Remuneração ou disponibilidade de um anúncio, isoladamente, não prova solidariedade por toda obrigação do vendedor. Enfrente excludentes demonstradas, sem rejeitá-las de antemão.
3. REsp 2.164.130/SP, Terceira Turma, julgado em 09/02/2026, DJEN 13/02/2026: no recorte de compra em site de terceiro com cartão emitido pela instituição, sem defeito do pagamento, a não entrega pelo vendedor não torna o emissor integrante da cadeia do produto. Não transforme isso em imunidade a falha própria de pagamento/segurança. REsp 1.880.344/SP: examinar ausência de uso dos mecanismos de intermediação na fraude, não criar exclusão automática para qualquer evento que termine fora da plataforma. Confira fontes, contexto e atualidade antes de citar; não usar o número REsp 1.629.609/SP como autoridade de solidariedade sem confirmação de teor pertinente.
4. STF Temas 533/987, recorte marketplaces: responsabilidade conforme CDC, não imunidade geral do Marco Civil e tampouco responsabilidade irrestrita. Diferencie dano da transação de conteúdo gerado por terceiro; para discussão de conteúdo, conferir tese vigente, esclarecimentos, modulação e fatos específicos, em vez de afirmar que art. 19 é simplesmente inaplicável a toda atividade digital. Não transportar responsabilidade tributária de marketplace para responsabilidade civil.
5. Decreto 7.962/2013: avaliar deveres de informação, atendimento e exercício de direitos no comércio eletrônico segundo o papel do agente. Descumprimento deve ser provado e vinculado ao pedido. Se invocar SAC, delimitar Decreto 13.135/2026: seu art. 2º exige apresentação de modelos de atendimento por certas plataformas, não estende automaticamente a todas elas todos os prazos e deveres setoriais do art. 1º.

PEDIDOS E CONTROLES
6. Escolha entrega, substituição, abatimento ou resolução/restituição conforme hipótese legal e opção do consumidor, inclusive requisitos/exceções do CDC 18 quando pertinente. Não cumular recebimento integral do produto e devolução integral do preço sem fundamento. Discrimine dano material comprovado e estornos já recebidos. Dobro do indébito depende de pressupostos próprios, não de simples não entrega; dano moral exige circunstâncias concretas, sem tabela ou promessa de condenação.
7. Tutela de urgência exige probabilidade, perigo e adequação/reversibilidade (CPC 300); retenção/bloqueio requer prova da disponibilidade, titularidade e vínculo dos valores, limite quantitativo e proteção de terceiros. Não afirmar que o dinheiro permanece na plataforma nem ordenar bloqueio como padrão. Considerar medida menos gravosa eficaz e contraditório no regime aplicável.
8. Definir competência, rito, legitimidade de cada réu, valor da causa, prova e prazo prescricional/decadencial conforme natureza de cada pretensão; não confundir prazos de vício com reparação por acidente. Encargos seguem causa, marcos e regime temporal inclusive Lei 14.905/2024 quando cabível, sem IPCA-E universal nem soma de Selic integral com correção.

SAÍDA
Estruture fatos comprovados e lacunas; quadro de atuação/responsabilidade de cada agente; fundamentos e excludentes pertinentes; dano/cálculo; tutela somente se sustentada; pedidos coerentes e prova. Cite fonte oficial e recorte do precedente, sem inventar tese consolidada. Não enviar notificações a PROCON/INPI ou terceiros, nem protocolar por conta própria. Suspeita de falsificação exige prova e escolha do canal competente, não uso de representação como pressão.

## Dicas

• Identifique razão social e atuação, não apenas marca do grupo. Pagamento por cartão não transforma o emissor em vendedor.
• Compra dentro da plataforma é elemento relevante, não prova suficiente de todos os pressupostos da responsabilidade. Investigue também falha própria e desvio de canal.
• Separe vício, acidente, não entrega e falha do serviço. Não transplantar solidariedade sem fundamento para cada agente.
• Registre comprovantes e estornos para evitar duplicidade. Tutela de retenção exige dinheiro vinculado e disponível demonstrado, não mera conveniência.
• INPI registra direitos de propriedade industrial; não é canal genérico de ressarcimento de compra. Reclamações dependem de competência e autorização, não de promessa de pressão eficaz.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
