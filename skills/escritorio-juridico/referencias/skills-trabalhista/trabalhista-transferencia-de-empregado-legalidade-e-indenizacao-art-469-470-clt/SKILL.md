---
name: "trabalhista-transferencia-de-empregado-legalidade-e-indenizacao-art-469-470-clt"
description: "Avalia transferência com mudança de domicílio, exceções, caráter provisório, despesas e proteção especial, incluindo art.469-A quando aplicável. Use quando: Quando há mudança de local de trabalho imposta ou solicitada, para distinguir transferência legal, adicional provisório e regimes especiais."
---

# 100018 — Transferência de Empregado — Legalidade e Indenização (art. 469/470 CLT) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia transferência com mudança de domicílio, exceções, caráter provisório, despesas e proteção especial, incluindo art.469-A quando aplicável.

## Quando usar

Quando há mudança de local de trabalho imposta ou solicitada, para distinguir transferência legal, adicional provisório e regimes especiais.

## Prompt

Reúna contrato, locais, datas, domicílio, duração pretendida/real, motivo, consentimento, cargo, despesas e norma coletiva.
1. Art.469 pressupõe mudança necessária de domicílio; município diferente não resolve sozinho. Provisoriedade não significa manutenção literal do domicílio anterior: apure expectativa, duração e sucessão de deslocamentos conforme jurisprudência.
2. Considere anuência e exceções dos §§1/2/3, inclusive real necessidade de serviço e extinção do estabelecimento. Não afirme que toda transferência definitiva exige consentimento expresso sem exceção. Súmula43 exige atenção à prova da necessidade.
3. OJ113: cargo de confiança ou previsão contratual não exclui adicional quando transferência provisória configurada. Calcule mínimo25% sobre base cabível pelo período efetivo; transferência definitiva não gera automaticamente esse adicional. Não trate percentual como indenização universal por deslocamento.
4. Despesas seguemart.470 no regime geral. Para empregado da administração pública que acompanha cônjuge/companheiro deslocado no interesse administrativo, examineart.469-A (Lei15.175/2025), requisitos de filial/representação e mesmo quadro; essa hipótese afastaart.470 expressamente. Não generalize custeio patronal aela.
5. Confira proteção sindicalCLT543 e outras garantias. Avalie tutela para impedir transferência ilegal (CLT659,IX) e requisitos processuais, não apenas indenização. Rescisão indireta exige falta grave e enquadramento concreto; dano moral não decorre automaticamente de todo deslocamento.
6. Entregue matriz legalidade/provisoriedade/prova, diferenças e despesas comprovadas, prescrição, pedidos proporcionais e riscos. Não invente coação ou finalidade punitiva.

## Dicas

Mudança de município não basta sem analisar domicílio. Definitiva não exige consentimento em todas as exceções legais.469-A trouxe hipótese específica para empregados públicos, sem aplicação470. Cargo de confiança não elimina adicional de transferência provisória.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
