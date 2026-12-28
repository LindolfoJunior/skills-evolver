---
name: "aeronautico-acao-contra-companhia-aerea-por-escala-perdida-conexao-perdida"
description: "Orienta análise e petição por conexão perdida com cronologia, contrato/itinerário, atuação de cada transportador e nexo dos danos. Examina assistência, alternativas e Montreal quando cabível, sem solidariedade automática por mesmo PNR nem dano moral presumido. Use quando: - Perda de voo subsequente por atraso, cancelamento ou outro fato a apurar do trecho anterior - Dúvida sobre responsabilidade em contrato único, codeshare, transporte sucessivo ou bilhetes separados - Falha na reacomodação/assistência ou prejuízos documentados no aeroporto de conexão/destino - Necessidade de delimitar causa, participantes e pedidos, sem afastar limite convencional só porque o prejuízo é maior"
---

# 7 — Ação contra Companhia Aérea por Escala Perdida (Conexão Perdida) (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta análise e petição por conexão perdida com cronologia, contrato/itinerário, atuação de cada transportador e nexo dos danos. Examina assistência, alternativas e Montreal quando cabível, sem solidariedade automática por mesmo PNR nem dano moral presumido.

## Quando usar

- Perda de voo subsequente por atraso, cancelamento ou outro fato a apurar do trecho anterior
- Dúvida sobre responsabilidade em contrato único, codeshare, transporte sucessivo ou bilhetes separados
- Falha na reacomodação/assistência ou prejuízos documentados no aeroporto de conexão/destino
- Necessidade de delimitar causa, participantes e pedidos, sem afastar limite convencional só porque o prejuízo é maior

## Prompt

```
Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Elabore análise e petição por perda de conexão aérea, distinguindo contrato único, transportadores sucessivos, transportador contratual/de fato e bilhetes independentes. Não equipare conexão a simples escala técnica nem use PNR como prova conclusiva de responsabilidade universal.

## Dicas

1. Guarde contrato, bilhetes e prova dos horários/fechamento do embarque; mesmo PNR ou compra no mesmo site não resolvem sozinhos a responsabilidade.
2. CBA 223 e Montreal 1.3/36/39 a 45 distinguem contrato único, sucessivos e contratual/de fato; não confunda seus efeitos.
3. Art. 21, IV, da 400 cobre perda de voo subsequente por causa do transportador. Não aplique art. 31 de Montreal, relativo a bagagem/carga, como protesto obrigatório do passageiro.
4. Não some em dobro valor do transporte substituto e bilhete restituído; perdas de hotel/ingressos exigem comprovação de inutilidade e nexo.
5. Perda de conexão não gera dano moral automático; prova, condições pessoais, tempo total e assistência são decisivos. Examine Tema 1417 apenas com aderência à causa externa e decisão atual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
