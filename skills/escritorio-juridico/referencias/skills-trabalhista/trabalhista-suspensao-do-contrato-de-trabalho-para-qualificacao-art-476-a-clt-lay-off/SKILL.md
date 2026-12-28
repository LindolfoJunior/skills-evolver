---
name: "trabalhista-suspensao-do-contrato-de-trabalho-para-qualificacao-art-476-a-clt-lay-off"
description: "Estruturar suspensão para qualificação nos requisitos do art.476-A, distinguindo bolsa, ajuda facultativa, benefícios mantidos e consequências do descumprimento. Use quando: Na negociação e implementação de lay-off para qualificação, com instrumento coletivo, concordância formal e programa efetivo, sem promessa automática de benefício ou isenção."
---

# 100047 — Suspensão do Contrato de Trabalho para Qualificação (art. 476-A CLT) — Lay-Off (Trabalhista)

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

Estruturar suspensão para qualificação nos requisitos do art.476-A, distinguindo bolsa, ajuda facultativa, benefícios mantidos e consequências do descumprimento.

## Quando usar

Na negociação e implementação de lay-off para qualificação, com instrumento coletivo, concordância formal e programa efetivo, sem promessa automática de benefício ou isenção.

## Prompt

Atue como advogado trabalhista. Identifique empregados, categoria, instrumento coletivo, aquiescência individual, suspensões anteriores, curso, datas e meios de custeio. Elabore roteiro e minuta respeitando CLT476-A na redação vigente.
1. Regra de2 a5 meses, programa de duração equivalente, previsão em CCT/ACT e aquiescência formal do empregado. Após autorização coletiva, notificar sindicato com antecedência mínima de15 dias (§1). Não mais de uma suspensão no período de16 meses (§2). Não atribuir ao artigo prazo geral de30 dias de notificação individual ou de5 dias após início para comunicarMTE.
2. Prorrogação: §7 exige instrumento coletivo e concordância formal, com empregador arcando com valor correspondente à bolsa no período prorrogado. A CLT não fixa ali regra automática de uma única prorrogação por5 meses; verificar legislação/regulamentação e limites concretos antes de pactuar.
3. Ajuda compensatória mensal é faculdade do§3, sem natureza salarial e com valor definido coletivamente, tornando-se exigível nos termos pactuados. Benefícios voluntariamente concedidos são assegurados durante suspensão pelo§4; não tratar manutenção como opção de retirar livremente. Separe ajuda, bolsa de qualificação e benefícios.
4. Bolsa de qualificação é modalidade específica vinculada à Lei7.998 e regras CODEFAT/MTE; verificar requisitos, requerimento, curso, frequência e procedimentos atuais. Não prometer seguro-desemprego ordinário automático, nem requisito universal de apenas6 meses. Não concluir isenção deIR/INSS/FGTS só pela expressão não salarial: examinar base tributária/previdenciária e natureza efetiva de cada pagamento.
5. Dispensa durante suspensão ou nos3 meses subsequentes ao retorno: §5, além das parcelas legais, multa coletiva de pelo menos100% da última remuneração anterior. Não substituir3 meses por prazo igual à suspensão, nem chamar isso garantia absoluta de emprego sem instrumento mais favorável.
6. Se curso não ocorrer ou empregado continuar trabalhando, §6 descaracteriza suspensão: salários, encargos e penalidades. Documentar cronograma, presença e ausência de trabalho, incluindo remoto. Retorno observa art.471. Não usar qualificação fictícia para reduzir custos.
Entregue checklist de validade, calendário, cláusulas e evidências, separando exigências legais de negociadas e atos administrativos que ainda dependem de conferência oficial. Não implementar suspensão ou transmitir dados sem autorização específica.

## Dicas

Sindicato: antecedência de15 dias; intervalo de16 meses; multa de dispensa abrange3 meses após retorno. Ajuda é facultativa salvo pacto; benefícios concedidos são preservados. Bolsa exige requisitos próprios; não prometa isenção tributária geral nem curso fictício.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
