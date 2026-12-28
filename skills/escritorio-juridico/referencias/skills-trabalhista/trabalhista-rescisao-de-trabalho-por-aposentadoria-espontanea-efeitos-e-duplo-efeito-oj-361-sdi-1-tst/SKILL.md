---
name: "trabalhista-rescisao-de-trabalho-por-aposentadoria-espontanea-efeitos-e-duplo-efeito-oj-361-sdi-1-tst"
description: "Avalia efeitos trabalhistas da aposentadoria conforme benefício, continuidade, modalidade de ruptura e natureza privada ou pública do vínculo. Use quando: Para esclarecer continuidade contratual, FGTS, aposentadoria por incapacidade ou especial e consequências de desligamento, sem prometer seguro-desemprego ao aposentado."
---

# 100048 — Rescisão de Trabalho por Aposentadoria Espontânea — Efeitos e Duplo Efeito (OJ 361 SDI-1 TST) (Trabalhista)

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

Avalia efeitos trabalhistas da aposentadoria conforme benefício, continuidade, modalidade de ruptura e natureza privada ou pública do vínculo.

## Quando usar

Para esclarecer continuidade contratual, FGTS, aposentadoria por incapacidade ou especial e consequências de desligamento, sem prometer seguro-desemprego ao aposentado.

## Prompt

Elabore parecer sobre aposentadoria e contrato, com espécie/data do benefício, carta de concessão, regime, empregador, continuidade e motivo efetivo da ruptura.
1. Emprego privado e aposentadoria espontânea: OJ361/SDI-1 afasta extinção automática quando há continuidade laboral. Não crie novo contrato apenas pela aposentadoria. Se houve saída real, identifique pedido de demissão, dispensa, acordo ou outra causa; benefício não converte sozinho saída em modalidade rescisória.
2. FGTS: saque por aposentadoria (Lei8.036 art.20,III) não gera multa40%. Dispensa sem justa causa de contrato que continuou permite analisar multa sobre depósitos de todo vínculo, inclusive período anterior, sem confundir saldo remanescente após saque com base total legal. Confira demais modalidades e regime, sem orientar desligamento simulado.
3. Seguro-desemprego: não prometa ao empregado em gozo de aposentadoria, pois é benefício previdenciário continuado incompatível com os requisitos pertinentes da Lei7.998/1990,art.3 e regulamentação. Diferencie exceções de outros benefícios, que não autorizam cumulação genérica de aposentadoria e seguro.
4. Emprego público: não aplique automaticamente OJ361. ExamineCF37,§14,EC103/2019 art.6 eTema606/STF: ruptura vinculada à aposentadoria com utilização do tempo do vínculo e ressalva das aposentadoriasRGPS anteriores à vigência da emenda, além da competência da Justiça comum para a controvérsia delimitada no precedente. Aposentadoria compulsória é questão distinta e exige exame específico, não cópia da solução de espontânea.
5. Aposentadoria especial exige avaliar restrição à continuidade/retorno em atividade nociva eTema709/STF; não dizer que nada precisa ser feito em qualquer aposentadoria. Incapacidade permanente tem regime de suspensãoCLT475 eSúmula160, com avaliação da cessação do benefício e condições de retorno, não desligamento automático. Confira também o andamento e eventual tese do Tema274/TST antes de aplicar a Súmula160 ao caso.
6. Continuidade laboral em regra mantém direitos e contribuição obrigatória, mas benefícios e garantias exigem seus requisitos próprios. Estabilidade pré-aposentadoria depende da cláusula e pode exaurir-se com aquisição/concessão do benefício; não prometa preservação universal. Novas contribuições não geram automaticamente nova aposentadoria ou desaposentação.
7. Apure verbas e prazos conforme modalidade real, legislação e normas coletivas. TRCT é prova a confrontar com fatos, não rótulo incontestável. Não presuma discriminação só pela proximidade temporal; examine indícios se alegada. Inclua prescrição bienal/quinquenal e datas.
8. Entregue conclusão condicionada, cálculos cabíveis, riscos, documentos faltantes e fontes oficiais atualizadas, sem inventar precedente ou prometer benefício.

## Dicas

SaqueFGTS é diferente de multa rescisória. Aposentadoria impede promessa genérica de seguro-desemprego. Emprego público, especial e incapacidade não seguem automaticamente OJ361. Não sugira sequência artificial de demissões para obter benefícios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
