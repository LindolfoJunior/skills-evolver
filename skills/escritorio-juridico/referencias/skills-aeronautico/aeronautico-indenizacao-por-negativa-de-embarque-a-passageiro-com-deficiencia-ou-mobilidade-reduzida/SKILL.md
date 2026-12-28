---
name: "aeronautico-indenizacao-por-negativa-de-embarque-a-passageiro-com-deficiencia-ou-mobilidade-reduzida"
description: "Orienta demanda por recusa ou barreira de embarque/assistência a passageiro com deficiência ou mobilidade reduzida. Aplica LBI e ANAC 280 conforme escopo, atribui deveres por agente e apura adaptação, justificativa, prova e danos sem exigir CID ou código universal. Use quando: Quando passageiro com deficiência ou mobilidade reduzida enfrenta recusa, falta de assistência ou tratamento degradante, sendo necessário avaliar barreiras, pedido, recursos disponíveis e eventual justificativa de saúde/segurança."
---

# 100004 — Indenização por Negativa de Embarque a Passageiro com Deficiência ou Mobilidade Reduzida (Aeronáutico)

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

Orienta demanda por recusa ou barreira de embarque/assistência a passageiro com deficiência ou mobilidade reduzida. Aplica LBI e ANAC 280 conforme escopo, atribui deveres por agente e apura adaptação, justificativa, prova e danos sem exigir CID ou código universal.

## Quando usar

Quando passageiro com deficiência ou mobilidade reduzida enfrenta recusa, falta de assistência ou tratamento degradante, sendo necessário avaliar barreiras, pedido, recursos disponíveis e eventual justificativa de saúde/segurança.

## Prompt

Atue como advogado brasileiro de Direito Aeronáutico e do Consumidor. Prepare análise e petição sobre recusa/dificultação de embarque ou assistência a pessoa com deficiência ou mobilidade reduzida, com avaliação concreta de acessibilidade, segurança, autonomia e responsabilidade de cada prestador.

## Dicas

1. PNAE é mais amplo que PCD e deficiência não significa incapacidade civil; descreva a necessidade funcional sem exigir CID em todo caso.
2. DPNA não é documento universal de assistência; preserve pedido real, recursos/códigos pertinentes e resposta.
3. Art. 9º da 280 tem 72 h/48 h e ressalva de aviso tardio; MEDIF só nas hipóteses próprias do 10.
4. Segurança precisa de fundamento concreto e a recusa tem justificativa escrita; desconforto de terceiros não basta.
5. Companhia e aeroporto têm deveres distintos; identifique agente/omissão/nexo antes de incluir réu ou afirmar solidariedade. Tutela e prova devem respeitar segurança, proporcionalidade e dados de terceiros.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
