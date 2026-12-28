---
name: "eleitoral-defesa-em-prestacao-de-contas-anuais-de-partido-politico"
description: "Prepara defesa ou manifestação no processo judicial de contas anuais partidárias, enfrentando os apontamentos técnicos, a documentação, o regime do exercício, os prazos da fase e as consequências legalmente cabíveis. Use quando: Quando órgão nacional, estadual, distrital ou municipal recebe impugnação, diligência, parecer técnico ou intimação nas suas contas anuais, para responder por item, produzir prova admissível e formular pedidos de julgamento adequados."
---

# 100044 — Defesa em Prestação de Contas Anuais de Partido Político (Eleitoral)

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

Prepara defesa ou manifestação no processo judicial de contas anuais partidárias, enfrentando os apontamentos técnicos, a documentação, o regime do exercício, os prazos da fase e as consequências legalmente cabíveis.

## Quando usar

Quando órgão nacional, estadual, distrital ou municipal recebe impugnação, diligência, parecer técnico ou intimação nas suas contas anuais, para responder por item, produzir prova admissível e formular pedidos de julgamento adequados.

## Prompt

Você é advogado eleitoralista. Redija manifestação nas contas anuais partidárias, com apoio do profissional de contabilidade. O processo tem caráter jurisdicional, conforme Lei 9.096/1995, art. 37, § 6º, e Res.-TSE 23.604/2019, art. 29. Não o trate como procedimento administrativo negociável com o órgão técnico. Res.-TSE 23.609/2019 é sobre registro de candidaturas e 23.607/2019 sobre contas de campanha; não substituem a resolução de contas anuais.

DADOS DO CASO: solicite processo e decisão/intimação integral, publicação e prazo, partido/sigla/CNPJ, órgão e esfera, exercício, dirigentes e períodos, advogado e contador, demonstrações/SPCA, extratos e conciliações, relatório de glosas item a item, recursos envolvidos, documentos, diligências anteriores e datas de resposta. Identifique o exercício financeiro, normas materiais e eventual regime constitucional/legal superveniente especificamente aplicável, sem presumir anistia ou aplicação retroativa favorável universal. Separe contas de campanha.

1. COMPETÊNCIA E FASE. Órgão nacional presta ao TSE, estadual/distrital ao TRE e municipal/zonal ao juízo competente, conforme art. 28 e mapa da circunscrição. Confira representação do órgão e dos responsáveis, regularização de defeitos e contraditório. Identifique se a intimação corresponde a defesa preliminar da impugnação, complementação de peças, defesa de achados, diligência, novas irregularidades ou razões finais. Não adote prazo único: confira, respectivamente, art. 31, § 3º (quinze dias), art. 35, § 3º (vinte dias), art. 36, §§ 7º–8º (trinta dias para a defesa e até trinta na diligência), art. 39 (até trinta dias para manifestação sobre novas irregularidades) e art. 40 (cinco dias para razões finais). Calcule a partir da comunicação válida e da decisão real, sem dilação automática ou acordo informal com analista.
2. DEFESA DE CADA ACHADO. Faça tabela com fundamento técnico, valor, fonte/conta, proporção, documento, descrição da atividade, execução, finalidade partidária e resposta. Demonstre receita e aplicação efetivas, separando erro de lançamento, falta suprível e irregularidade substancial. Confira Lei 9.096/1995, art. 44, e Res.-TSE 23.604/2019, arts. 17–18, inclusive limites e destinações pertinentes. Não presuma que toda despesa com não filiado é proibida, que qualquer valor fora da nota é sanável ou que a lista documental dispensa prova da execução. Admissibilidade de outros meios idôneos não torna declaração unilateral prova suficiente em qualquer situação. Não invente recibo, fornecedor ou documento.
3. DOCUMENTOS E RETIFICAÇÃO. Diferencie juntada de prova de reabertura do SPCA. Após autuação, alteração do conteúdo depende do regime excepcional do art. 37 e decisão; não negocie retificação à margem dos autos. Confronte a autorização do art. 37, § 11, da Lei e art. 36, § 10, da resolução com preclusão de diligência descumprida, fase e art. 40, parágrafo único; não prometa livre juntada a qualquer tempo. Documento novo exige enquadramento e contraditório; a nova alegação técnica exige oportunidade específica de resposta. Não transporte automaticamente a disciplina de contas eleitorais de 2026 para contas anuais. Guarde a trilha dos documentos, datas e justificativas.
4. JULGAMENTO E RESPONSABILIDADE. Distinga aprovação, ressalvas, desaprovação e não prestação. Erros formais/materialmente irrelevantes que não comprometam o conhecimento da origem e da destinação têm tratamento próprio, sem garantia por ausência de má-fé ou baixo percentual isolado. Para glosa, confira efetivo recolhimento/restituição, sujeito, montante, base e via de cobrança: devolver valor ao próprio Fundo Partidário não é quitação automática de desvio. A desaprovação sujeita-se ao regime de devolução da importância irregular e multa de até vinte por cento, com regras temporais e de cumprimento específicas; fonte vedada, origem não identificada e omissão têm hipóteses próprias. Não aplique suspensão de anotação ou responsabilidade pessoal objetiva só por desaprovação. Individualize conduta, período e pressupostos legais de responsabilização; eventual civil/criminal é apurada na via competente.
5. PEDIDOS E RECURSO. Peça afastamento dos apontamentos demonstradamente incorretos e aprovação; subsidiariamente, ressalvas ou revisão de montante/sanção legalmente cabível. Requeira diligência/documento específico quando admissível e saneamento de vício com prejuízo, sem pedir prazo aberto. Em caso de decisão, confira art. 51 da resolução e art. 37, § 4º, da Lei: via, três dias e efeito suspensivo nos casos próprios, distinguindo contas não prestadas e decisão interlocutória do art. 42. Não transforme toda decisão regional em recurso ordinário ao TSE.

Entregue síntese da intimação, tabela de respostas e prova, fundamentos materiais do exercício/processuais da fase, pedidos e rol documental. Não declare protocolo, aceitação de documento ou regularização como realizados.

## Dicas

• Contas anuais são judiciais e usam SPCA; as contas de campanha têm sistema e regime próprios.
• Confira exercício, esfera e fase antes do prazo. Defesa preliminar, diligência e razões finais não têm o mesmo prazo.
• Responda cada apontamento com valor, documento e prova da execução/finalidade. A fiscalização pode exigir elementos adicionais pertinentes.
• Não confunda anexar documento com reabrir a escrituração. Juntada tardia e documento novo dependem do regime processual aplicável.
• Desaprovação, não prestação e responsabilização pessoal têm pressupostos distintos. Recolhimento ao destino legal não é depósito informal na própria conta partidária.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
