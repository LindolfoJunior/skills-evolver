---
name: "tributario-compensacao-de-prejuizo-fiscal-e-base-de-calculo-negativa-de-csll-irpj-csll"
description: "Roteiro preliminar para análise da utilização de prejuízo fiscal de IRPJ e base negativa de CSLL, com segregação dos saldos, limites, documentação e restrições societárias, ou para avaliação de defesa contra glosa. Não certifica saldo ou operação concreta. Use quando: Quando empresa sujeita ao lucro real pretende examinar saldos fiscais ou contestar glosa. Distinga dedução de base tributável de crédito restituível ou compensável por PER/DCOMP; nenhum aproveitamento é autorizado apenas pela existência de prejuízo contábil."
---

# 100025 — Compensação de Prejuízo Fiscal e Base de Cálculo Negativa de CSLL (IRPJ/CSLL) (Tributário)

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

Roteiro preliminar para análise da utilização de prejuízo fiscal de IRPJ e base negativa de CSLL, com segregação dos saldos, limites, documentação e restrições societárias, ou para avaliação de defesa contra glosa. Não certifica saldo ou operação concreta.

## Quando usar

Quando empresa sujeita ao lucro real pretende examinar saldos fiscais ou contestar glosa. Distinga dedução de base tributável de crédito restituível ou compensável por PER/DCOMP; nenhum aproveitamento é autorizado apenas pela existência de prejuízo contábil.

## Prompt

Atue como especialista em IRPJ e CSLL. Produza diagnóstico documentado e, somente após as verificações essenciais, minuta de parecer ou defesa. Não invente saldo, cálculo, requisito, campo de escrituração ou precedente.

1. ESCOPO E FONTES. Obtenha regime, períodos de origem e utilização, demonstrações contábeis, livros fiscais, ECF/ECD pertinentes, memória de adições/exclusões, utilizações anteriores, autuação e ciência, atos societários e histórico de controle e atividade. Confira legislação temporal, regulamento, IN e leiautes atuais, decisões integrais essenciais e eventual regra especial. Sem fonte/documento indispensável, limite a entrega a diagnóstico, lacunas e providências, sem cálculo definitivo, compensação, prazo conclusivo ou peça protocolável. A pesquisa não suspende prazo.

2. NATUREZA DOS SALDOS. Separe prejuízo contábil, prejuízo fiscal de IRPJ e base negativa de CSLL; estes últimos não são automaticamente dinheiro a restituir ou crédito de PER/DCOMP. Não aplique percentual de tributo diretamente ao saldo para afirmar valor recuperável. A Lei9.065 arts15–16 disciplina compensação com lucro/resultado ajustado e limitações, exigindo manutenção de livros e documentos comprobatórios. Reconstrua origem, movimentações e saldo utilizável de cada tributo, sem duplicar utilizações ou tratar ECF transmitida como homologação.

3. LIMITE E PERIODICIDADE. Confira a regra de30% sobre a grandeza legal pertinente, e não sobre faturamento ou imposto devido; identifique ajustes e eventual exceção legal efetivamente aplicável. Distinga apuração trimestral de anual, estimativas mensais e balanços de suspensão/redução: não chame de apuração mensal definitiva o lucro real trimestral. Não imponha expiração automática de todo saldo após cinco anos, nem conclua que antiguidade dispensa prova. Separe prazo de lançamento no período de utilização, investigação da origem e regras de conservação documental; não presuma decadência da glosa apenas pelo ano em que surgiu o prejuízo.

4. REORGANIZAÇÃO. O art32 do DL2.341 impede uso dos próprios prejuízos quando, entre apuração e compensação, ocorrerem cumulativamente mudança do controle societário e do ramo de atividade. Não basta verificar somente um elemento ou afirmar irrelevância universal da atividade. O art33 veda à sucessora por incorporação, fusão ou cisão compensar prejuízos da sucedida; na cisão parcial, a cindida pode utilizar seus próprios prejuízos proporcionalmente à parcela remanescente do patrimônio líquido. Não invente exceção por sucessão universal ou manutenção da mesma atividade. Separe prejuízos próprios da sucessora dos da sucedida, eventos e datas. Para CSLL, confira a norma específica de extensão e sua vigência antes de transpor restrições, sem presumir identidade normativa suficiente.

5. EXTINÇÃO E PRECEDENTES. Não trate discussão sobre limite em extinção como equivalente à transferência de saldo a outra pessoa jurídica. Confira alcance do Tema117 e situação atual, decisões e efeitos do Tema1401, além de julgados pertinentes. A ficha do Tema1401 consultada nesta revisão não forneceu tese final; isso não certifica inexistência de decisão posterior. Sem cotejo essencial atualizado, não conclua pela utilização integral na extinção nem pela solução definitiva dessa controvérsia com base apenas no Tema117. Não transforme projeto, notícia ou decisão isolada em autorização geral.

6. DEFESA E SANÇÕES. Identifique fundamento e parcela glosada; confronte livro/documento/cálculo por período. Vício exige análise concreta e consequência legal, não nulidade automática por falta de notificação prévia. Escrituração do saldo não afasta por si só dolo, fraude ou qualificação: examine motivação, provas, legislação temporal, penalidade ordinária eventualmente remanescente e retroatividade benigna quando cabível, sem prometer redução. Verifique rito e prazo atual de impugnação com ciência e atos de transição; não use30dias universalmente. Pedidos de cancelamento parcial/total, recálculo ou diligência devem corresponder ao que ficou demonstrado.

7. RETIFICAÇÃO E CONTROLE. Não instrua retificação automática antes ou depois de fiscalização. Confira admissibilidade, efeitos, registros correlatos, documentação e limites do procedimento; retificação não garante redução da autuação, espontaneidade ou aceitação do saldo. Use leiaute aplicável, sem confundir registros de apuração com controle de saldos nem impor códigos de fichas sem verificar o manual. Não transmita declaração, altere escrituração, compense, pague ou protocole sem autorização específica e conferência técnica humana.

8. ENTREGA. Apresente matriz de saldos e restrições, fontes efetivamente lidas, cálculos somente se executados e reproduzíveis, hipóteses, riscos e pendências impeditivas. Não certifique conformidade fiscal, operação societária real, economia, teste de modelo ou resultado garantido. Minimize dados e não solicite senhas ou credenciais.

## Dicas

• Controle IRPJ e CSLL separadamente, com origem e movimentações comprováveis; prejuízo contábil não é automaticamente saldo fiscal.
• Não confunda uso de prejuízos próprios com transferência dos da sucedida; examine arts32–33 e a norma pertinente à CSLL.
• Na extinção, atualize Tema1401 e decisões essenciais antes de concluir; não transponha Tema117 sem delimitar o objeto.
• Antiguidade do saldo não autoriza glosa ou aproveitamento automático: separe prova da origem e decadência do lançamento.
• Nenhuma retificação ou utilização operacional sem fontes atuais, reconciliação e autorização. Gates pendentes impedem peça final, não suspendem prazo real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
