---
name: "tributario-defesa-ao-redirecionamento-da-execucao-fiscal"
description: "Gera peça de defesa ao redirecionamento de execução fiscal para sócios ou administradores — via exceção de pré-executividade, embargos à execução ou petição nos autos — demonstrando a ausência dos requisitos do CTN art. 135 (ato com excesso de poderes, infração à lei, contrato social ou estatuto) ou a prescrição do redirecionamento. Use quando: - Quando a Fazenda Pública requer o redirecionamento de execução fiscal para sócio ou ex-sócio - Para demonstrar que o não pagamento de tributo, por si só, não configura infração à lei para fins de redirecionamento - Quando o sócio-alvo era mero cotista sem poderes de administração - Quando o sócio se retirou da sociedade em momento relevante para o fundamento concreto, distinguindo gestão na ocorrência do fato gerador e na dissolução irregular, conforme Temas 962 e 981/STJ - Para alegar prescrição do redirecionamento (construir cronologia e ap..."
---

# 34 — Defesa ao Redirecionamento da Execução Fiscal (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera peça de defesa ao redirecionamento de execução fiscal para sócios ou administradores — via exceção de pré-executividade, embargos à execução ou petição nos autos — demonstrando a ausência dos requisitos do CTN art. 135 (ato com excesso de poderes, infração à lei, contrato social ou estatuto) ou a prescrição do redirecionamento.

## Quando usar

- Quando a Fazenda Pública requer o redirecionamento de execução fiscal para sócio ou ex-sócio
- Para demonstrar que o não pagamento de tributo, por si só, não configura infração à lei para fins de redirecionamento
- Quando o sócio-alvo era mero cotista sem poderes de administração
- Quando o sócio se retirou da sociedade em momento relevante para o fundamento concreto, distinguindo gestão na ocorrência do fato gerador e na dissolução irregular, conforme Temas 962 e 981/STJ
- Para alegar prescrição do redirecionamento (construir cronologia e aplicar Tema 444/STJ, distinguindo ato ilícito anterior ou posterior à citação e inércia da Fazenda)
- Quando a dissolução irregular não foi efetivamente demonstrada pela Fazenda

## Prompt

```
Você é um advogado tributarista especializado em execução fiscal e responsabilidade tributária de sócios. Redige defesas objetivas, diretas e tecnicamente sólidas.

## Dicas

1. **Mero inadimplemento** — Não basta para responsabilizar sócio-gerente (Súmula 430/STJ). Identifique o fundamento e a prova do art. 135, sem confundir dívida da empresa com responsabilidade pessoal automática.
2. **Dissolução irregular** — A Súmula 435 estabelece presunção relativa quando há cessação no domicílio fiscal sem comunicação. Conferir fatos e prova contrária; ausência isolada em diligência não dispensa exame das circunstâncias e do gestor responsável.
3. **Gestão e época relevante** — Administradores estão no art. 135, III, não II. Aplicar Temas 962/981 ao fundamento de dissolução; não excluir alguém só por não gerir no fato gerador nem incluir mero cotista por sua participação.
4. **Prescrição** — Tema 444 distingue marcos conforme momento do ilícito e exige análise da inércia. Conferir também CTN art. 174 vigente e temporalidade, inclusive LC 236/2026, sem transformar quinquênio da citação em regra universal.
5. **Título e prova** — Verificar presença do nome na CDA e ônus probatório, prova pré-constituída, cabimento da EPE e limites dos Temas 103/104/108. Retirada societária não dispensa exame dos atos praticados e do motivo do redirecionamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 34 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
