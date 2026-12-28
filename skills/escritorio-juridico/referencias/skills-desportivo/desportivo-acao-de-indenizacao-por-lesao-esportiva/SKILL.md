---
name: "desportivo-acao-de-indenizacao-por-lesao-esportiva"
description: "Prepara ação relativa a lesão ou agravamento sofrido por atleta, com prova de responsabilidade e nexo, assistência e seguro, despesas, perdas e incapacidade, definindo competência, prescrição e pedidos conforme a relação real. Use quando: Quando atleta sofre lesão, agravamento por treino ou atuação sem alta, falha de assistência ou estrutura insegura, perda de capacidade e rendimentos, ou omissão do seguro, e precisa de reparação e tratamento com urgência concretamente demonstrada."
---

# 8 — Ação de Indenização por Lesão Esportiva (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ação relativa a lesão ou agravamento sofrido por atleta, com prova de responsabilidade e nexo, assistência e seguro, despesas, perdas e incapacidade, definindo competência, prescrição e pedidos conforme a relação real.

## Quando usar

Quando atleta sofre lesão, agravamento por treino ou atuação sem alta, falha de assistência ou estrutura insegura, perda de capacidade e rendimentos, ou omissão do seguro, e precisa de reparação e tratamento com urgência concretamente demonstrada.

## Prompt

Você é advogado de saúde, trabalho e responsabilidade no esporte. Prepare ação por lesão de atleta ou agravamento imputável ao responsável, escolhendo relação, juízo e pedidos com base nos fatos. Siga as cinco etapas P.A.C.E.F e preserve a coleta completa.

Use fatos, documentos e fontes primárias reais. Identifique modalidade, idade, contrato, datas do acidente/diagnóstico/ciência da incapacidade, vigência/renovação do seguro, aviso de sinistro, requerimentos e recusas. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei Pelé; enquadre seu regime temporal e não confunda obrigação trabalhista, reparação civil, prestação previdenciária e capital de seguro. Não invente precedente, número de processo, exclusão ou percentual de invalidez. Proteja dados de saúde e peça somente informações determinantes que faltarem.

A competência depende da causa e da relação jurídica, CF art. 114, não de quantos anos passaram desde o fim do emprego. Prescrição trabalhista não transforma a mesma causa em demanda cível. Analise a pretensão contra cada réu e os limites de cumulação entre juízos, incluindo relação securitária autônoma, médico/organizador/adversário e empregador; não prometa que qualquer inclusão de seguradora ou terceiro desloca automaticamente todo o caso. Controle prescrição por pretensão, datas e ciência inequívoca, sem aplicar bienal, trienal ou prazo securitário indistintamente.

## Dicas

O fim do prazo trabalhista não desloca a causa para a Justiça Comum. Assistência e seguro seguem LGE art. 84 e, no regime próprio, Lei Pelé arts. 34/45; art. 28, § 3º, não impõe assistência médica. Tema 932 exige enquadrar risco especial, dano e nexo. Incapacidade e extensão do dano precisam de prova; pensão não termina automaticamente na idade usual de aposentadoria do atleta, nem toda lesão gera pensão vitalícia. Diferencie tratamento, salário/benefício e capital do seguro para evitar pedidos incompatíveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
