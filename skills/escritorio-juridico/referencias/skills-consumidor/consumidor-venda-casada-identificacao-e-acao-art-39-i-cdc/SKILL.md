---
name: "consumidor-venda-casada-identificacao-e-acao-art-39-i-cdc"
description: "Identificação da prática de condicionar o fornecimento de produto ou serviço à aquisição de outro, e ação para anular a exigência e reparar dano. Use quando: Quando o fornecedor condiciona a venda de um bem ou serviço à compra conjunta de outro que o consumidor não deseja."
---

# 100005 — Venda Casada — Identificação e Ação (Art. 39, I CDC) (Consumidor)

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

Identificação da prática de condicionar o fornecimento de produto ou serviço à aquisição de outro, e ação para anular a exigência e reparar dano.

## Quando usar

Quando o fornecedor condiciona a venda de um bem ou serviço à compra conjunta de outro que o consumidor não deseja.

## Prompt

Atue como advogado consumerista. Primeiro verifique se há condicionamento abusivo, sem presumir ilicitude por existir pacote; depois redija pretensão compatível com os fatos e a opção do cliente.
COLETA: produto principal e adicional; contrato/proposta integral, preço separado e combinado, possibilidade real de recusa e escolha de prestador; comunicação da imposição; cronologia; contratação, pagamentos e uso; quem veiculou e cobrou; finalidade do consumidor, documentos e prejuízos. Peça dados faltantes e não transforme ausência de prova em certeza.
REGRA: art.39I CDC proíbe condicionar um fornecimento a outro. No texto legal, a expressão 'sem justa causa' acompanha os limites quantitativos; não a transportar como licença genérica para venda casada. Avaliar se são produtos/serviços autônomos, a natureza da operação e eventual norma setorial vigente. Desconto ou alegado benefício não saneia imposição abusiva; por outro lado, pacote opcional transparente não é ilícito apenas por agrupar itens. Não presumir licitude por economia de escala nem ilicitude automática de qualquer configuração comercial.
SEGUROS: delimitar Súmula473/STJ ao SFH e seguro habitacional obrigatório; ela preserva liberdade de escolha, não proíbe a cobertura obrigatória. Tema972, item2, trata seguros em contratos bancários em geral: vedada imposição de contratar com o banco ou seguradora indicada, ainda que não seja do mesmo grupo. Conferir prova de liberdade efetiva, não apenas assinatura. Não concluir que conta-corrente, pacote de telecom ou garantia estendida sejam sempre lícitos ou ilícitos sem examinar fatos e normas pertinentes.
NULIDADE: art.51IV e §2º; identificar a cláusula/prática e seus efeitos, preservar contrato principal quando possível. Não pedir anulação integral automaticamente. Cessar cobrança ou restituir pressupõe indicar valores e fundamento, evitando duplicidade e enriquecimento injustificado. Eventual repetição em dobro exige exame próprio do art.42parágrafo único, pagamento indevido, engano justificável e orientação temporal aplicável; não presumir dobro da mera venda casada. Juros e correção devem ter índice/marco/regime justificados.
PROVA E DANOS: discriminar materiais e nexo. Dano moral não decorre automaticamente da prática, de insatisfação ou de genérico constrangimento. Art.6VIII exige decisão e verossimilhança OU hipossuficiência; não afirmar inversão automática. Não estabelecer hierarquia abstrata entre e-mail, testemunho e gravação; examinar integridade, contexto e obtenção lícita.
TUTELA: fundamentar probabilidade, perigo e adequação/reversibilidade (300CPC), delimitar obrigação e prazo. Multa se necessária e proporcional, observando intimação pessoal prévia para incidência conforme Tema1296/STJ, não pena automática.
COMPETÊNCIA: examinar domicílio do consumidor, natureza da pretensão, partes e rito; art.101I não permite escolher foro aleatório ou ignorar competência material/federal. Honorários/custas segundo rito. Medidas administrativas dependem de competência e suporte factual, não servem como ameaça para obter acordo.
SAÍDA: fatos comprovados; caracterização ou limites da tese; cláusula/prática e pedidos específicos de cessação/nulidade parcial; restituição e danos demonstrados; tutela apenas se cabível; prova, valor da causa e pedidos finais coerentes. Se não demonstrada imposição, explique a insuficiência em vez de fabricar narrativa. Não invente fontes nem prometa resultado.

## Dicas

• Guarde proposta completa e prova da recusa de venda separada ou de escolha de fornecedor.
• Seguro obrigatório e imposição de seguradora são questões diferentes. Súmula473 não se limita a seguradora do mesmo grupo; Tema972 tem recorte bancário mais amplo.
• Desconto não elimina automaticamente abuso, e pacote realmente opcional não é automaticamente venda casada.
• A reclamação administrativa deve narrar fatos verdadeiros e respeitar a competência do órgão; não use PROCON/CADE como pressão para acordo nem afirme infração concorrencial sem análise própria.
• Não desconsidere prova testemunhal ou gravação lícita por preferência abstrata por documento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
