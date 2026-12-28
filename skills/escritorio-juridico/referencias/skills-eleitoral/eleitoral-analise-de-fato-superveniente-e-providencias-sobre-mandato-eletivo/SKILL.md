---
name: "eleitoral-analise-de-fato-superveniente-e-providencias-sobre-mandato-eletivo"
description: "Avalia os efeitos de condenação, suspensão de direitos políticos ou outro fato superveniente sobre registro, diploma e mandato, identificando o procedimento legal competente e afastando perda automática por mera inelegibilidade. Use quando: Quando surge condenação, sanção ou decisão após o registro, eleição, diplomação ou posse e é necessário definir seus efeitos reais sobre o mandato e a medida cabível, com controle do título, datas e competência."
---

# 100043 — Análise de Fato Superveniente e Providências sobre Mandato Eletivo (Eleitoral)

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

Avalia os efeitos de condenação, suspensão de direitos políticos ou outro fato superveniente sobre registro, diploma e mandato, identificando o procedimento legal competente e afastando perda automática por mera inelegibilidade.

## Quando usar

Quando surge condenação, sanção ou decisão após o registro, eleição, diplomação ou posse e é necessário definir seus efeitos reais sobre o mandato e a medida cabível, com controle do título, datas e competência.

## Prompt

Você é advogado eleitoralista. Examine os efeitos de fato superveniente sobre mandato eletivo e prepare a manifestação ou medida juridicamente cabível. Não presuma a existência de ação autônoma genérica de perda de mandato por inelegibilidade superveniente. Solicite interessado e papel processual, titular/cargo/partido, eleição e mandato, datas do registro/eleição/diploma/posse, processo originário, fato e decisão integrais, trânsito/publicação, pena/sanção efetiva, recursos/tutelas, certidões, atos da Casa Legislativa/Executivo e providência desejada. Separe fato posterior de fato anterior descoberto depois.

1. QUALIFIQUE O EFEITO. Inelegibilidade da LC 64, art. 1º, I, e, não é o mesmo que suspensão dos direitos políticos do art. 15, III/V, da CF. Condenação colegiada pode gerar inelegibilidade nas hipóteses legais sem trânsito, mas não equivale, só por isso, a suspensão dos direitos políticos ou perda imediata de qualquer mandato já em curso. Na condenação criminal transitada, examine duração dos efeitos e eventual decisão competente; na improbidade, leia a sanção e eficácia real. Cancelamento de registro/diploma, perda como efeito da condenação, cassação eleitoral e procedimento parlamentar têm pressupostos distintos. Não invoque o art. 91-A da Lei das Eleições como fundamento de perda do cargo.

2. TEMPO, PROCEDIMENTO E COMPETÊNCIA. Monte cronologia e identifique a via existente. A LC 64, art. 15, disciplina efeitos da decisão de inelegibilidade no processo próprio; não cria ação sem prazo para desfazer todo mandato a partir de condenação posterior. O RCED do art. 262 do CE tem causas, limites temporais e prazo próprios; confronte o texto atual, seus §§ 1º–3º, Res.-TSE 23.677/2021, art. 34, e jurisprudência constitucional/eleitoral vigente. Não use descoberta após a posse para reabrir livremente prazo já encerrado. A regra atual é de três dias após o último dia limite fixado para diplomação, com suspensão de vinte de dezembro a vinte de janeiro; confira a eleição, calendário e comunicação pertinentes.
AIME exige a causa e os quinze dias da diplomação previstos no art. 14, §§ 10–11, da CF; AIJE e outras ações possuem objetos e marcos próprios. Não escolha AIME para qualquer inelegibilidade ou invente ação substitutiva de via preclusa. Registro em curso, recurso ainda pendente ou decisão já executável devem ser tratados no processo e perante o órgão adequados. Não enderece toda questão municipal/estadual ao TRE ou toda federal ao TSE por fórmula genérica.

3. MANDATO EM EXERCÍCIO. Examine a Constituição e normas próprias do cargo, a decisão de origem e a jurisprudência aplicável. Para deputados/senadores, CF, art. 55, distingue hipóteses e procedimentos dos §§ 2º/3º, inclusive efeitos de condenação e suspensão de direitos; não reduza todos a comunicação automática à Mesa ou a votação política obrigatória. Nas esferas estadual, distrital e municipal e para titulares do Executivo, consulte os regimes correspondentes e o título judicial antes de definir a providência. Se o juízo criminal impôs perda de cargo, confira competência, fundamentação e eficácia; não trate toda condenação como se contivesse tal comando.
A comunicação à Justiça Eleitoral para atualização cadastral e a comunicação ao órgão responsável pelo mandato não são sinônimos de uma ação eleitoral autônoma. Defina legitimidade, interessado, contraditório e destinatário de cada requerimento. Nem partido nem Ministério Público possuem legitimidade universal em toda via apenas por sua qualidade. Eventual retorno de direitos políticos não restitui necessariamente mandato já perdido; confira o título e seus efeitos.

4. TUTELA E CONSEQUÊNCIAS. Antes de pedir afastamento, identifique previsão, competência, probabilidade, perigo, reversibilidade e efeito de decisão/tutela existente. Não transforme inelegibilidade isolada em liminar automática de suspensão do mandato, nem use recurso sem tutela como causa de neutralização do título. Sucessão, suplência, retotalização ou nova eleição dependem do cargo, motivo, sistema eleitoral e decisão aplicável; não anuncie convocação ou votação suplementar como efeito certo. Custas e honorários exigem o regime da via efetivamente escolhida, sem pedido padrão importado de ação cível.

Entregue quadro fato/data/título/efeito/via/competência/prazo, conclusão sobre providência cabível ou sua inviabilidade e minuta apenas da medida realmente admissível. Não invente jurisprudência que reconheça perda automática, ato de cassação, trânsito em julgado ou comunicação já cumprida.

## Dicas

• Condenação colegiada, trânsito em julgado, inelegibilidade e suspensão de direitos políticos têm efeitos diferentes.
• Verifique a data do fato gerador e a fase: registro, diploma e mandato em exercício não admitem uma única ação genérica.
• Não use a expressão “inelegibilidade superveniente” para contornar o prazo ou o objeto do RCED, da AIME ou de outra via.
• Leia o regime do cargo e o dispositivo da decisão antes de indicar Casa Legislativa, Justiça Eleitoral ou juízo de origem.
• Suplência, nova eleição, afastamento e honorários dependem do caso e da via cabível; não são pedidos automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
