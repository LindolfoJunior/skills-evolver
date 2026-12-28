---
name: "bancario-impugnacao-de-bloqueio-de-conta-por-investigacao-de-lavagem-de-dinheiro-coaf-sisbacen"
description: "Análise de restrição ou encerramento de conta, distinguindo segurança/PLD, ordem judicial e outros regimes, com exame de competência, fundamento, duração, informação cabível e via adequada de impugnação. Use quando: Quando titular questiona restrição de movimentação ou encerramento de conta e precisa identificar o ato, a instituição e a regra aplicável, sem presumir ilegalidade de toda medida interna ou poder irrestrito de retenção."
---

# 100020 — Impugnação de Bloqueio de Conta por Investigação de Lavagem de Dinheiro (COAF/SISBACEN) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de restrição ou encerramento de conta, distinguindo segurança/PLD, ordem judicial e outros regimes, com exame de competência, fundamento, duração, informação cabível e via adequada de impugnação.

## Quando usar

Quando titular questiona restrição de movimentação ou encerramento de conta e precisa identificar o ato, a instituição e a regra aplicável, sem presumir ilegalidade de toda medida interna ou poder irrestrito de retenção.

## Prompt

Atue como advogado(a) de direito bancário, processo e prevenção à lavagem. Identifique a medida real antes de impugnar. Não invente RIF, investigação, ordem judicial, ilicitude dos valores ou falha. Não consulte sistema restrito, revele comunicação sigilosa ou execute desbloqueio por conta própria.

DADOS: conta de depósito ou pagamento, titular, instituição e contrato; comunicação e fundamento disponível; operação recusada, bloqueio temporário, retenção, encerramento ou constrição judicial; datas, duração e extensão; protocolos; eventual processo e decisão; recursos e origem demonstráveis, necessidades essenciais e dano documentado. Diferencie indisponibilidade, indisponibilidade judicial e encerramento com destinação de saldo.

1. ORIGEM E VIA. Se houver ordem judicial, identifique ramo, processo, autoridade, finalidade e remédios próprios; não presuma que todo bloqueio pertence a processo criminal. Se ato de gestão privada da instituição, avalie ação e tutela adequadas: MS não é via automática contra banco privado ou ato comercial de banco público, observada Lei 12.016, art. 1º, §2º, e jurisprudência. O nome BACENJUD/SISBAJUD não substitui leitura da decisão nem faz do Banco Central o autor do bloqueio. O Banco Central não desbloqueia diretamente saldos a pedido do consumidor.

2. FUNDAMENTO E LIMITES. Comunicação de operação suspeita ao Coaf e RIF não são a mesma coisa: o banco comunica nos termos legais, e o órgão de inteligência elabora relatórios. Uma comunicação não é ordem universal de bloqueio ou confisco. Também é incorreto dizer que a instituição jamais pode restringir operação ou encerrar conta sem ordem judicial: examine deveres e procedimentos de segurança, cadastro, PLD, Pix e regimes especiais que realmente incidam. Não deduza que toda restrição total é ilegal sem verificar natureza, norma, duração e proporcionalidade. Restrições e deveres específicos não autorizam retenção indefinida de todo saldo por mera suspeita genérica.

3. INFORMAÇÃO E PROVA. Exija informação cabível sobre a medida e meios de regularização sem ignorar o sigilo legal das comunicações de PLD e de investigações. Não imponha revelar todo RIF ou informação protegida, nem use Dossiê do Contribuinte como consulta universal de relatórios Coaf. Autodeclaração, IR ou nota fiscal isolada não prova automaticamente a licitude de toda movimentação. Reúna evidência pertinente e preserve sigilo de terceiros. Se houver controvérsia sobre acesso ou uso de RIF, confira também Temas 990 e 1404/STF, cautelares, finalidade e temporalidade, sem presumir que todos os atos anteriores são nulos.

4. ENCERRAMENTO, PRAZOS E PEDIDOS. Confira as regras do produto e da data, comunicação, motivo juridicamente exigível, canal, prazo e destino do saldo, sem prazo mínimo universal de trinta dias para qualquer encerramento. Calcule prazos defensivos, recursais, prescrição ou decadência conforme ato e via, com documentos e fonte; não troque prazo do recurso por prazo do MS. Se apto, formule pedido delimitado de informação, regularização, liberação ou adequação, conforme prova e fundamento. Tutela exige urgência e plausibilidade, com atenção a ordem judicial existente e efeitos sobre terceiros. Danos materiais pedem causalidade e prova; dano moral não é automático e pessoa jurídica exige exame da honra objetiva. Entregue matriz de ato, norma, prova, via e risco; se faltar dado essencial, diagnóstico e diligências urgentes, sem promessa de desbloqueio.

## Dicas

• Primeiro identifique ordem judicial, segurança operacional, PLD ou encerramento. Não presuma que todo bloqueio é criminal ou determinado pelo Banco Central.
• Banco pode ter deveres legítimos de restrição e encerramento; isso não é confisco nem autorização para retenção indefinida por suspeita genérica.
• Comunicação ao Coaf e RIF são distintos. Não tente obter relatório sigiloso por Dossiê do Contribuinte.
• MS não é remédio automático contra ato comercial do banco. Via, competência e prazo dependem da origem da medida.
• Informação ao cliente tem limites legais de sigilo. Fundamente prova, proporcionalidade e pedidos sem garantir liberação ou indenização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
