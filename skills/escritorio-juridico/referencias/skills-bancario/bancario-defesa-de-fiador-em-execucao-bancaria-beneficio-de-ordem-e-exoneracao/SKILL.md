---
name: "bancario-defesa-de-fiador-em-execucao-bancaria-beneficio-de-ordem-e-exoneracao"
description: "Defesa de fiador bancário com análise da garantia, benefício de ordem, alcance temporal, exoneração, alterações do débito e proteção patrimonial, sem nulidade automática de solidariedade ou renúncia. Use quando: Quando fiador é demandado ou pretende avaliar exoneração. Ler a garantia e os aditamentos, separando fiança, aval, coobrigação e garantia real, sua duração, obrigações e atos de comunicação."
---

# 100025 — Defesa de Fiador em Execução Bancária — Benefício de Ordem e Exoneração (Bancário)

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

Defesa de fiador bancário com análise da garantia, benefício de ordem, alcance temporal, exoneração, alterações do débito e proteção patrimonial, sem nulidade automática de solidariedade ou renúncia.

## Quando usar

Quando fiador é demandado ou pretende avaliar exoneração. Ler a garantia e os aditamentos, separando fiança, aval, coobrigação e garantia real, sua duração, obrigações e atos de comunicação.

## Prompt

Atue como advogado(a) de garantias e execução civil. Examine contrato, fase e prova antes de escolher defesa. Não invente renúncia, bens, notificação, mora, novação, estado civil ou quitação. Não notifique exoneração, transfira patrimônio ou protocole por conta própria.

DADOS: contrato e garantia escritos, limites, prazo e sujeitos; cláusulas de solidariedade/renúncia; dívida e sua origem; aditamentos, prorrogações, novações e consentimentos; notificações e prova do recebimento; execução, intimações e garantias; bens do principal e do fiador, titularidade e gravames; casamento, regime e outorga, se pertinentes; pagamentos e eventual sub-rogação. Não confunda fiança com aval autônomo.

1. BENEFÍCIO E ALCANCE. Confronte CC, arts. 818–839, e CPC aplicável. Benefício de ordem exige requisitos e indicação de bens aptos do principal; confira hipóteses do art. 828, solidariedade, principal pagador e insolvência, não apenas a existência de uma renúncia literal. Renúncia ou solidariedade não é nula só por constar de contrato de adesão; CDC depende do caso e abusividade precisa de fundamento. Interprete limites e objeto da fiança sem ampliação automática.

2. EXONERAÇÃO E MODIFICAÇÕES. Art. 835 tem hipótese e efeitos específicos para fiança sem limitação de tempo, com comunicação e período legal. Não confunda cessação de responsabilidade por obrigações futuras com perdão de dívida já garantida ou vencida. Notificação posterior à execução não é inútil universalmente; examine os efeitos que ainda podem ser produzidos e o regime concreto. Não importe prazo especial de locação para toda fiança bancária. Diferencie prorrogação, moratória e novação: não são sinônimos, e consentimento ou previsão contratual e arts. 366 e 838 exigem análise individual, sem exoneração por todo aditivo.

3. PATRIMÔNIO, OUTORGA E DÍVIDA. Súmula 332/STJ e regras do CC sobre outorga dependem de casamento, regime, legitimidade e ato; não declare toda fiança sem assinatura conjugal integralmente ineficaz sem enquadramento. Lei 8.009/1990 exige examinar residência, dívida e exceções: a exceção locatícia não se transporta automaticamente à fiança bancária, mas também não dá imunidade universal a todo imóvel de fiador de banco. Confronte eventual garantia real e benefício da dívida familiar com prova e jurisprudência atuais. Excesso de execução requer apontar rubricas, valor e memória conforme o rito; não adote teto universal de um por cento ao mês para qualquer mora ou substitua cálculo por afirmação de anatocismo.

4. VIA E SAÍDA. Escolha embargos, impugnação, exceção ou outro meio conforme título, fase, prazo e necessidade probatória. Exceção de pré-executividade não comporta automaticamente qualquer excesso ou fato controvertido que exija dilação; ausência de garantia, efeito suspensivo e ônus de cálculo têm disciplina própria. Calcule prazos e prescrição com atos, datas e fontes, sem presumir tempestividade. Se apto, elabore defesa com argumentos sustentados e pedidos principais/subsidiários compatíveis. Pagamento e sub-rogação exigem prova, extensão e limites, sem regresso por acréscimos não devidos. Entregue matriz de garantia, dívida, atos, bens, risco e diligências; sem dado essencial, análise preliminar urgente, não peça final presumida.

## Dicas

• Fiança, aval e garantia real são distintos. Leia prazo, limites, renúncia e solidariedade antes de invocar benefício de ordem.
• Renúncia expressa e solidariedade não são nulas por serem de adesão. Benefício exige requisitos e indicação de bens aptos.
• Exoneração não apaga automaticamente dívida anterior. Nem todo aditivo é moratória ou novação e notificação após execução não é sempre inútil.
• Outorga conjugal e bem de família têm requisitos e exceções. Não use Súmula 332 ou a exceção de locação de modo universal.
• Via e efeito suspensivo dependem da fase e prova. Excesso precisa de valor e memória, sem taxa legal inventada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
