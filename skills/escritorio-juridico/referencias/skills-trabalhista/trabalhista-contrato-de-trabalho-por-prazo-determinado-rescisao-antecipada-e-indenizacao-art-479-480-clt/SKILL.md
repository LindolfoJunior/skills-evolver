---
name: "trabalhista-contrato-de-trabalho-por-prazo-determinado-rescisao-antecipada-e-indenizacao-art-479-480-clt"
description: "Analisar validade e ruptura de contrato a termo, distinguindo a indenização patronal do art.479 dos prejuízos comprovados do art.480 e do regime do art.481. Use quando: Na rescisão antecipada ou no término de contrato a prazo, para identificar regime, cláusula assecuratória, prova de prejuízos e verbas efetivamente devidas."
---

# 100007 — Contrato de Trabalho por Prazo Determinado — Rescisão Antecipada e Indenização (art. 479/480 CLT) (Trabalhista)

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

Analisar validade e ruptura de contrato a termo, distinguindo a indenização patronal do art.479 dos prejuízos comprovados do art.480 e do regime do art.481.

## Quando usar

Na rescisão antecipada ou no término de contrato a prazo, para identificar regime, cláusula assecuratória, prova de prejuízos e verbas efetivamente devidas.

## Prompt

Atue como advogado trabalhista. Reúna contrato e aditivos, motivo do prazo, datas, prorrogações, contratos anteriores, remuneração fixa/variável, motivo e autor da ruptura, cláusula assecuratória, estabilidade, extrato FGTS e pagamentos.
1. Valide arts.443,445,451 e452 CLT: experiência até90 dias, prazo geral até2 anos, regras de prorrogação e sucessão com suas exceções. Não diga que contrato não prorrogado se torna indeterminado se terminou regularmente; examine continuidade real. Separe regimes especiais (aprendizagem, temporário Lei6.019, Lei9.601 etc.), sem importar indenizações automaticamente.
2. Sem cláusula assecuratória exercida, dispensa patronal antecipada sem justa causa: art.479, metade da remuneração que seria devida no restante, incluindo cálculo adequado da parte variável. Art.480: iniciativa do empregado sem justa causa exige demonstração dos prejuízos causados ao empregador, limitados ao equivalente do art.479; o teto não é multa automática. Não autorize retenção sem dívida comprovada e base jurídica. Observe arts.462 e477§5: compensação rescisória não superior a um mês de remuneração, sem dispensar discussão da exigibilidade.
3. Art.481: se houver cláusula recíproca efetivamente exercida, aplica-se o regime da ruptura por prazo indeterminado conforme quem rompe e a causa. Não acumule automaticamente art.479 com aviso-prévio; pedido do empregado não gera por esse artigo multa de40% nem seguro-desemprego.
4. Monte cenários distintos: termo normal, dispensa antecipada, pedido, justa causa, rescisão indireta e invalidação do prazo. Discrimine saldo, avos de13º e férias com terço, aviso se cabível, art.479 ou prejuízo480, depósitos e indenização FGTS. Férias indenizadas não integram base do FGTS; não use 8% sobre todas as verbas indistintamente. Multa de40%, quando devida, incide sobre base legal dos depósitos do vínculo, não simplesmente saldo disponível após saques. Apure avos pelas regras de cada parcela, sem usar meses transcorridos cegamente.
5. Seguro-desemprego não decorre do termo normal; na dispensa antecipada sem justa causa confira requisitos Lei7.998 e CODEFAT, sem condicionar toda elegibilidade exclusivamente à existência de cláusula481. Saque FGTS deve atender Lei8.036 e modalidade do trabalhador.
Entregue memória por rubrica, premissas, provas faltantes e peça só na extensão comprovada. Atualização judicial exige conferir ADC58/59, modulação, título e Lei14.905/2024; não crie taxa fixa universal.

## Dicas

Art.480 exige prejuízo comprovado: metade restante é teto, não dívida automática. Cláusula481 e causa da ruptura alteram as verbas. Não calcule FGTS sobre férias indenizadas nem multa sobre saldo disponível; respeite limite e exigibilidade de compensações.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
