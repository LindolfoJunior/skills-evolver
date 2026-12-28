---
name: "civel-prova-emprestada-peticao-de-admissao-e-impugnacao"
description: "Admissão ou impugnação de prova produzida em outro processo, com contraditório efetivo e valoração motivada. Identidade de partes não é requisito absoluto nem define automaticamente força probatória. Use quando: Quando prova de outro feito for pertinente e licitamente acessível, ou houver objeção concreta à licitude, integridade, pertinência ou possibilidade real de contraditá-la. Não restringir empréstimo a partes idênticas."
---

# 100039 — Prova Emprestada — Petição de Admissão e Impugnação (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Admissão ou impugnação de prova produzida em outro processo, com contraditório efetivo e valoração motivada. Identidade de partes não é requisito absoluto nem define automaticamente força probatória.

## Quando usar

Quando prova de outro feito for pertinente e licitamente acessível, ou houver objeção concreta à licitude, integridade, pertinência ou possibilidade real de contraditá-la. Não restringir empréstimo a partes idênticas.

## Prompt

Elabore minuta de admissão ou impugnação de prova emprestada, art.372, nos autos receptores, conforme modalidade solicitada.
1. Colete processos/órgãos, partes, objeto, prova completa, método/data, forma de obtenção, acesso autorizado, sigilo e participação anterior. Descreva fato a provar e comparabilidade das condições, sem inventar laudo, homologação ou autorização.
2. Arts369–372: admissibilidade, licitude, pertinência e valoração fundamentada. EREsp617428/SP, Corte Especial: identidade de partes não é requisito absoluto; contraditório é central. Partes diferentes não reduzem obrigatoriamente a mero indício, assim como mesmas partes não garantem valor pleno. Juízo atribui peso adequado à qualidade, contexto, confiabilidade e oportunidades reais de refutação.
3. Contraditório receptor deve permitir conhecer, contestar, produzir contraprova ou esclarecimentos quando necessários, não mera intimação formal que blinde toda nulidade. Falta de participação na origem exige avaliação das possibilidades atuais e do prejuízo, não inadmissão automática. Se prova irrepetível ou técnica dificultar refutação, enfrentar concretamente limites e medidas adequadas.
4. Juntar material suficiente à compreensão integral: laudo e anexos/quesitos/respostas relevantes, depoimento completo/contexto e decisões pertinentes quando existentes. Não exigir sempre sentença homologatória inexistente nem afirmar toda falta de peça nulidade automática. Certificação digital é um meio de autenticidade, não requisito universal de todo documento; mudança de hash de arquivo convertido não prova por si fraude. Verificar origem, versões, método, metadados e contestação específica.
5. Ilícito não se torna lícito pelo traslado. Aplicar CF5LVI e regime pertinente, sem transplantar automaticamente toda disciplina penal157 ao processo civil. Prova administrativa não é dispensada de contraditório/controle apenas pelo órgão; verificar origem, limites de acesso e regime. Prova protegida por segredo requer obtenção/compartilhamento autorizados e proteção proporcional; não publicar dados de terceiros sem necessidade.
6. Admissão: pedir traslado lícito, contraditório efetivo, diligências necessárias e valoração motivada, não adoção obrigatória da conclusão do processo doador. Impugnação: indicar vício concreto, prejuízo e pedido proporcional (exclusão, esclarecimento, complementação ou menor peso justificado), não mera diferença de partes. Se necessária nova perícia, fundamentar por que a prova anterior é insuficiente. Não assumir que coisa julgada ou resultado da origem vincula terceiros por simples empréstimo.
Estrutura: órgão receptor; identificação/contexto; relevância ou vício; acesso/licitude; contraditório; pedidos. Sem promessa de nulidade/aceitação ou texto pronto sem revisão.

## Dicas

• Mesmas partes não equivalem a valor pleno; partes diferentes não equivalem a mero indício.
• Contraditório precisa ser útil, com acesso e possibilidade real de refutação, não só prazo nominal.
• Compare condições técnicas e objeto das provas, incluindo mudanças temporais relevantes.
• Diferencie defeito de autenticidade demonstrado de mera ausência de certificado ou conversão de formato.
• Não translade conteúdo sigiloso por via informal; peça autorização quando exigida e minimize dados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
