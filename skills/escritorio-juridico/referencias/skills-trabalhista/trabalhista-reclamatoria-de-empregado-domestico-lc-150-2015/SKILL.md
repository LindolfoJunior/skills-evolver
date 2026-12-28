---
name: "trabalhista-reclamatoria-de-empregado-domestico-lc-150-2015"
description: "Reclamação doméstica com enquadramento factual, regime especial da LC 150/2015 e marcos temporais, sem equiparação automática a emprego urbano. Use quando: Para trabalho residencial não lucrativo, pessoal, oneroso, subordinado e contínuo por mais de dois dias por semana ou controvérsia sobre esses requisitos. Não exigir mais de três dias nem reconhecer vínculo só pela frequência."
---

# 100036 — Reclamatória de Empregado Doméstico (LC 150/2015) (Trabalhista)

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

Reclamação doméstica com enquadramento factual, regime especial da LC 150/2015 e marcos temporais, sem equiparação automática a emprego urbano.

## Quando usar

Para trabalho residencial não lucrativo, pessoal, oneroso, subordinado e contínuo por mais de dois dias por semana ou controvérsia sobre esses requisitos. Não exigir mais de três dias nem reconhecer vínculo só pela frequência.

## Prompt

Elabore reclamação de empregado doméstico com fatos e documentos fornecidos, sem inventar vínculo, jornada, prova, valores ou precedentes. Identifique lacunas e consulte fontes oficiais vigentes para cada período.
1. Apure tarefas, frequência, pessoalidade, remuneração, subordinação, finalidade não lucrativa e âmbito residencial da pessoa ou família, requisitos cumulativos do art. 1º da LC 150/2015. Exige-se mais de dois dias por semana; três dias não dispensam os demais elementos. Distinga diarista e atividade econômica. Trabalho doméstico é vedado a menores de dezoito anos.
2. Reconstrua admissão, término e pagamentos com CTPS, eSocial, recibos e demais provas. Separe regimes anteriores e posteriores à EC 72/2013 e LC 150/2015. FGTS obrigatório desde 1º de outubro de 2015 (Resolução CCFGTS 780/2015), não desde 2 de junho de 2015; examine opção e depósitos anteriores.
3. Apure jornada, intervalos e repousos. Art. 12 exige ponto idôneo independentemente do número de empregados. Morar no local não torna todo tempo à disposição. Aplique jornada, divisor, adicionais e compensação especiais da LC 150. Banco escrito exige examinar primeiras quarenta horas mensais, abatimentos legais e saldo compensável em até um ano; não importar automaticamente regime urbano. Verifique regras próprias de tempo parcial, 12x36 e viagens antes dos cálculos.
4. Apure salário, férias com terço, décimo terceiro, repousos, vale-transporte e contribuições conforme prova. Alimentação, vestuário, higiene e moradia do art. 18, § 3º não têm natureza salarial; não afirmar salário-utilidade por inexistir desconto. Examine hipóteses e limites de descontos, inclusive moradia em local distinto mediante acordo expresso, sem tratar despesas de viagem como salário automaticamente.
5. Identifique modalidade de ruptura e verbas. Use art. 27 para justa causa e culpa patronal, não apenas lista urbana da CLT. Confira aviso prévio. O recolhimento mensal de 3,2% do art. 22 segue regime especial: não cumular automaticamente multa de quarenta por cento do FGTS. Diferencie movimentação pelo empregado, devolução ao empregador e culpa recíproca.
6. Seguro-desemprego depende de dispensa sem justa causa, pelo menos quinze meses de emprego doméstico nos últimos vinte e quatro meses, requisitos de renda/benefícios e requerimento entre sete e noventa dias. Benefício de um salário mínimo por até três meses. Não exigir quinze competências de FGTS como condição atual. Eventual indenização substitutiva exige pressupostos e prejuízo demonstrados.
7. Examine estabilidade pertinente, prescrição, competência, gratuidade e honorários. Não retroagir normas de eficácia futura, especialmente alterações de proteção parental. Multas dos arts. 467/477 da CLT dependem de incidência subsidiária e pressupostos, não decorrem simplesmente de falta de registro.
8. Entregue fatos, fundamentos aderentes, pedidos individualizados com estimativas e cálculos transparentes, provas e pendências. Não duplicar reflexos ou indenizações. Registre fontes oficiais, consulta e recortes temporais; não prometa procedência.

## Dicas

Verificar todos os requisitos além de mais de dois dias; ponto obrigatório pelo art. 12. FGTS obrigatório em 1º/10/2015. Seguro: quinze meses de trabalho em vinte e quatro, não quinze depósitos de FGTS. Utilidades do art. 18, § 3º não integram salário. Distinguir 3,2% da multa urbana e modalidade rescisória; validar temporalidade e cálculos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
