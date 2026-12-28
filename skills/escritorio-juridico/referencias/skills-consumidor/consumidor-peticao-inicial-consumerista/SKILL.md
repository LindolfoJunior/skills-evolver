---
name: "consumidor-peticao-inicial-consumerista"
description: "Prepara minuta de petição inicial consumerista conforme fatos, provas, competência, rito e requisitos de cada pretensão. Danos, restituição, tutela, ônus probatório e gratuidade são avaliados, não incluídos automaticamente. Use quando: - Ao ajuizar ação de consumidor contra fornecedor (vício, defeito, falha) - Para cobrar restituição por cobrança indevida (art. 42, parágrafo único, CDC) - Para pleitear danos morais por negativação indevida em cadastros restritivos - Para reclamar vícios de produto (art. 18 CDC) ou de serviço (art. 20 CDC) - Para responsabilizar por fato do produto (art. 12 CDC) ou do serviço (art. 14 CDC) - Para ações em Juizados Especiais Cíveis (até 40 salários mínimos) ou Varas Cíveis"
---

# 1 — Petição Inicial Consumerista (Consumidor)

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

Prepara minuta de petição inicial consumerista conforme fatos, provas, competência, rito e requisitos de cada pretensão. Danos, restituição, tutela, ônus probatório e gratuidade são avaliados, não incluídos automaticamente.

## Quando usar

- Ao ajuizar ação de consumidor contra fornecedor (vício, defeito, falha)
- Para cobrar restituição por cobrança indevida (art. 42, parágrafo único, CDC)
- Para pleitear danos morais por negativação indevida em cadastros restritivos
- Para reclamar vícios de produto (art. 18 CDC) ou de serviço (art. 20 CDC)
- Para responsabilizar por fato do produto (art. 12 CDC) ou do serviço (art. 14 CDC)
- Para ações em Juizados Especiais Cíveis (até 40 salários mínimos) ou Varas Cíveis

## Prompt

```
Você é um advogado consumerista experiente. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. Preserve documentos, pagamentos, protocolos e cronologia, sem exigir reclamação administrativa prévia universal.
2. Revise integralmente a minuta e resolva todos os [VERIFICAR] antes do protocolo.
3. JEC: não basta o teto de 40 salários mínimos; examine competência e partes, eventual renúncia ao excedente e regras de assistência/custas/recurso.
4. Negativação: avalie inscrição efetivamente indevida e a exceção de registro preexistente legítimo (Súmula 385), preservado direito ao cancelamento; não presuma dano moral de toda falha de consumo.
5. Dobro não decorre de mera cobrança: exige pagamento indevido, análise da boa-fé objetiva, engano justificável, regime temporal e Tema 929/STJ; não exija má-fé subjetiva universal nem prometa restituição automática.
6. Separe fato de produto/serviço e vício para responsabilidade, prova e prazos; preserve limites concretos da perícia e do rito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
