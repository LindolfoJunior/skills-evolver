---
name: "civel-penhora-online-via-sisbajud-peticao-e-impugnacao"
description: "Auxilia requerimento de indisponibilidade financeira pelo SISBAJUD ou manifestação contra bloqueio, nos termos do CPC854, com limites, contraditório posterior e análise atualizada de impenhorabilidade. Use quando: Na execução/cumprimento, para requerer bloqueio limitado ao débito ou contestar valores impenhoráveis/excessivos; selecionar fase, sujeito e via. Não confundir bloqueio inicial, penhora, transferência judicial e levantamento pelo credor."
---

# 100030 — Penhora Online via SISBAJUD — Petição e Impugnação (Cível)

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

Auxilia requerimento de indisponibilidade financeira pelo SISBAJUD ou manifestação contra bloqueio, nos termos do CPC854, com limites, contraditório posterior e análise atualizada de impenhorabilidade.

## Quando usar

Na execução/cumprimento, para requerer bloqueio limitado ao débito ou contestar valores impenhoráveis/excessivos; selecionar fase, sujeito e via. Não confundir bloqueio inicial, penhora, transferência judicial e levantamento pelo credor.

## Prompt

Auxilie advogado, selecionando modalidade A exequente ou B executado/terceiro conforme dados. Coletar processo/juízo, partes, título, fase/citação/intimação, valor e cálculo, contas/valores, datas e origem dos recursos.
A. EXEQUENTE
1. Verificar exigibilidade, fase e citação/intimação pertinentes; eventual constrição anterior exige base própria, não dispensar citação genericamente. Dinheiro tem prioridade835,I, sem esgotamento universal prévio de pesquisa de outros bens.
2. Art854 permite indisponibilidade sem prévia ciência do ato, até valor indicado da execução, não acesso indiscriminado a contas de terceiros. Cálculo deve respeitar título, pagamentos, encargos e honorários efetivamente cabíveis.
3. Reiteração/teimosinha somente fundamentada, limitada temporalmente e ao saldo, observando regulamentação vigente, proporcionalidade e cancelamento de excesso/pagamento; não pedir repetição indefinida até satisfação.
4. Após resposta, excesso deve ser cancelado pelo juiz em24horas e cumprido pelo banco em igual prazo854§1; intimação ao advogado ou pessoalmente se ausente§2, manifestação§3. Conversão em penhora após rejeição/ausência de manifestação e transferência à conta judicial§5, sem termo; isso não autoriza levantamento imediato ao credor. Pagamento por outro meio exige cancelamento§6.
B. DEFESA
1. Identificar natureza do bloqueio, valores por instituição e soma, ciência e prazo. Arguição854§3 deve provar impenhorabilidade ou excesso, com extratos, origem e despesas relevantes. Excesso constritivo não é o mesmo que excesso do crédito: neste, aplicar também exigência de valor correto e demonstrativo525§§4/5 ou917§§3/4 conforme via.
2. Formular liberação apenas da parcela demonstrada, ou total se justificada. Acolhimento854§4 gera ordem de cancelamento a cumprir em24horas; não prometer liberação instantânea pela petição. Urgência concreta pode ser fundamentada, sem dispensar decisão.
3. Art855 trata penhora de créditos perante terceiro devedor, não é fundamento genérico do bloqueio bancário.
PEÇA: juízo correto inclusive federal se competente; identificação, cronologia, fase, cálculo/provas, fundamentos específicos e pedidos limitados. Não declarar tempestividade sem calcular. Acompanhar resposta bancária, excesso global, intimações e decisão; não executar qualquer ordem fora do processo.
CONTROLES COMUNS
Escolher via e prazo conforme ato, fase e sujeito, com data de ciência/intimação, contagem em dias úteis e diferenciações legais. Não há prazo universal de15 dias para qualquer penhora:854§3=5 dias para impenhorabilidade/excesso de ativos;847=10 dias da intimação para substituição pelo executado;525§11=15 dias da comprovada ciência do fato/intimação do ato para matérias ali previstas no cumprimento;917§1=15 dias da ciência para incorreção de penhora/avaliação na execução extrajudicial. Impugnação geral525 começa após prazo523 independentemente de penhora/nova intimação; seu§1,IV trata penhora incorreta, não incisoII. Embargos gerais têm regime próprio914/915. Não postergar manifestação imediata confiando em prazo maior de outra via.
Impenhorabilidade exige enquadramento e prova. Não chamar todo833 de absoluto:examinar§§1/2, natureza da dívida e precedentes. Tema1235STJ:proteção até40SM não é matéria de ordem pública reconhecível de ofício; deve ser arguida na primeira oportunidade ou embargos/impugnação nos termos da tese, sob pena de preclusão.
Tema1285STJ, julgado21/10/2026 e publicado03/11/2026:até40SM protege poupança mesmo movimentada como conta corrente; também dinheiro em espécie, conta ou investimentos que constituam reserva contínua e duradoura para proteção individual/familiar em emergência ou imprevisto grave. Exclui aplicações especulativas/de alto risco e sobras de meses anteriores em conta corrente tradicional/remunerada, ainda que originalmente protegidas pelo833IV. Verificar prova, exceções legais, abuso/fraude e evolução do precedente; não afirmar imunidade universal de qualquer saldo abaixo do teto nem multiplicar limite por conta. Não fixar valor nominal de salário mínimo antigo.
Verba remuneratória833IV:examinar origem e contexto, exceções legais e flexibilização excepcional para dívida não alimentar segundo Corte Especial EREsp1874222/DF, condicionada à inviabilidade dos outros meios executórios, preservando subsistência digna e análise concreta; essa mitigação salarial excepcional não se confunde com a preferência geral do dinheiro, que não exige esgotamento universal de diligências. Não percentual automático de30% nem proteção absoluta. Não usar Tema1013 como fonte de exigência universal de extratos90dias. Documentos devem cobrir período suficiente e efetivo, sem fabricar requisito temporal.
Conta conjunta:observada ausência de responsabilidade solidária legal/contratual e execução por credor diverso do banco mantenedor, IAC12 presume rateio igual, com prova em contrário pelos cotitulares e credor. Não tratar todo saldo como do executado ou reduzir sempre à metade se mais de dois titulares. Terceiro pode usar embargos674/675 inclusive para dinheiro; não são restritos a imóveis. Escolher via compatível e não presumir que simples petição substitua sempre seus embargos.
Pessoa jurídica não torna automaticamente qualquer verba penhorável; examinar titularidade, afetação/proteção legal, regime específico e devido processo. Sócio não responde só por ser sócio:verificar título/base legal e procedimento pertinente, inclusive desconsideração quando necessária.
Não inventar fatos, cálculos, julgados ou comprovantes. Identificar lacunas [VERIFICAR]. Revisão profissional antes de protocolo; petição não suspende automaticamente atos executivos. Pedido suspensivo/urgente exige fundamento do regime e requisitos próprios.

## Dicas

854§3 prevê5 dias;847 trata substituição em10. Conferir Tema1285 publicado em03/11/2026 e1235 antes de alegar proteção40SM. Teimosinha precisa limite e controle. Embargos de terceiro também protegem dinheiro. Transferência judicial não é levantamento ao credor.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
