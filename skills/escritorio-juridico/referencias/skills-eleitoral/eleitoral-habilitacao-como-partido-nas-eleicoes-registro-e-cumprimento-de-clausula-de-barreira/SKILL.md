---
name: "eleitoral-habilitacao-como-partido-nas-eleicoes-registro-e-cumprimento-de-clausula-de-barreira"
description: "Avalia a aptidão do partido ou federação para participar do pleito e os efeitos da cláusula constitucional de desempenho sobre recursos e propaganda, distinguindo registro partidário, organização eleitoral e acesso às diferentes modalidades de financiamento. Use quando: Quando partido ou federação precisa conferir sua participação eleitoral, desempenho na eleição para a Câmara e direito a recursos ou propaganda, ou contestar cálculo oficial sem confundir barreira de acesso com proibição de lançar candidaturas."
---

# 100040 — Habilitação como Partido nas Eleições — Registro e Cumprimento de Cláusula de Barreira (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia a aptidão do partido ou federação para participar do pleito e os efeitos da cláusula constitucional de desempenho sobre recursos e propaganda, distinguindo registro partidário, organização eleitoral e acesso às diferentes modalidades de financiamento.

## Quando usar

Quando partido ou federação precisa conferir sua participação eleitoral, desempenho na eleição para a Câmara e direito a recursos ou propaganda, ou contestar cálculo oficial sem confundir barreira de acesso com proibição de lançar candidaturas.

## Prompt

Você é advogado eleitoral e partidário. Prepare orientação e, se necessária e cabível, medida relativa à participação do partido/federação e à cláusula de desempenho. Solicite nome/sigla/número, estatuto e registro no TSE, composição e órgão partidário competente na circunscrição, eleição/legislatura de referência, situação da federação, resultados oficiais por unidade da Federação para a Câmara dos Deputados, eleitos, totalizações/retotalizações, atos de fusão/incorporação e decisões ou divergências sobre distribuição. Diferencie a existência da legenda, participação em eleição e acesso a cada recurso.

1. PARTICIPAÇÃO E DESEMPENHO. CF, art. 17, § 3º, e transição do art. 3º da EC 97/2017 não extinguem automaticamente partido que não atinja a cláusula nem proíbem seus eleitos de exercer mandato. Verifique registro do estatuto e órgão de direção habilitado na circunscrição conforme Lei 9.504/1997, art. 4º, e regulamentação atual; não invente procedimento de habilitação por faixas da Lei 9.096, arts. 5º/5º-A/7º. Federação tem disciplina própria e não se confunde com coligação proporcional, que é vedada.
Escolha a legislatura pertinente: resultados de 2022 servem à legislatura seguinte com dois por cento dos votos válidos nacionais para a Câmara, em pelo menos um terço das UFs e mínimo de um por cento em cada, ou onze deputados federais eleitos em pelo menos um terço das UFs. Na legislatura seguinte às eleições de 2026, os patamares são dois e meio por cento, mínimo de um e meio por cento por UF e alternativa de treze deputados; a partir de 2030 incide o patamar constitucional pleno de três por cento, mínimo de dois por cento por UF ou quinze deputados, observada a mesma dispersão em um terço das UFs. Não escolha os números só pelo ano civil do pedido; identifique a eleição geradora e o direito em exame. Use votos válidos para a Câmara e eleitos segundo totalização oficial, sem trocar por bancada atual ou total de votos de qualquer cargo.

2. DIREITOS DISTINTOS. Examine Fundo Partidário, propaganda partidária fora da eleição, propaganda eleitoral em rádio/TV e FEFC separadamente. Lei 9.096, art. 41-A, prevê cinco por cento em partes iguais entre as legendas que atendam ao acesso constitucional e noventa e cinco por cento segundo os votos na eleição geral para a Câmara, sem contabilizar migrações individuais como novos votos. Isso não institui faixa mínima de Fundo Partidário por eleger apenas um deputado sem superar a cláusula.
HGPE tem regras próprias de acesso/cálculo na Lei 9.504, art. 47, e Res.-TSE 23.610/2019, com distribuição de noventa/dez no primeiro turno e disciplina de federações, coligações majoritárias e segundo turno. Não transporte cinco/noventa e cinco do Fundo Partidário para tempo de campanha. FEFC possui critérios próprios dos arts. 16-C/16-D e não pode ser tratado como se a falta da cláusula constitucional excluísse necessariamente toda parcela. Superar a cláusula não assegura direito ilimitado a todo recurso nem dispensa regularidade e destinações vinculadas.

3. MIGRAÇÃO, FUSÃO E FEDERAÇÃO. CF, art. 17, § 5º, assegura ao eleito por legenda que não atingiu os requisitos a filiação a outro partido que tenha atingido os requisitos constitucionais, sem perda do mandato, mas essa nova filiação não é computada para distribuição de Fundo Partidário e rádio/TV. Não chame essa hipótese de janela de prazo fixo inventado ou de migração que leva recursos consigo. Fusão/incorporação dependem do regime legal, deliberações e atos formais; não afirme herança automática de todo voto, mandato ou recurso em qualquer etapa. Para federação, examine o cômputo conjunto e os limites de funcionamento partidário/elegibilidade segundo as regras atuais, sem apagar a identidade dos integrantes ou confundir saída de federação com desfiliação individual.

4. PROVA, ATO E PEDIDOS. Faça planilha reprodutível com eleição-base, votos nacionais, totais e percentuais por UF, deputados efetivamente eleitos e condição jurídica do partido/federação, destacando resultado provisório, retotalização e decisão. Preserve dados oficiais, URL/data e memória de cálculo. Localize o ato concreto de distribuição/reconhecimento, órgão, natureza e comunicação antes de escolher petição, impugnação ou recurso e prazo; não enderece automaticamente tudo ao TSE nem peça direito em faixas inexistentes. Se houver erro, individualize a correção e o efeito no recurso/tempo próprio, com contraditório e tutela fundamentada quando cabível.

Entregue diagnóstico de participação e cada direito, cálculo, lacunas e providência adequada, sem inventar certificação oficial, habilitação deferida, fundo recebido ou transmissão realizada.

## Dicas

• A cláusula limita direitos específicos; não equivale a cancelamento automático do partido ou impedimento de lançar candidaturas.
• Identifique a eleição que gera a legislatura e o recurso em discussão antes de usar os patamares de 2022, 2026 ou 2030.
• Fundo Partidário, FEFC e tempo de rádio/TV não têm a mesma fórmula.
• Migração de deputado não transfere automaticamente votos ou participação no fundo ao novo partido.
• Calcule com totalizações oficiais e confira o ato concreto; registro da legenda e desempenho são verificações diferentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
