---
name: "civel-reintegracao-de-posse"
description: "Auxilia a elaborar ação de reintegração de posse por esbulho, com prova dos requisitos do CPC 561, distinção entre os regimes de força nova e velha e tutela provisória condicionada ao caso concreto. Use quando: Quando houver perda da posse da área ou bem delimitado, com prova da posse e da ofensa atribuída ao réu. Delimite o bem ou fração. Não confundir perda de parte da área com simples turbação, nem ameaça com ofensa consumada. Na retomada decorrente de locação urbana, inclusive verbal, examinar despejo; outras relações e competência exigem análise própria."
---

# 26 — Reintegração de Posse (Cível)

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

Auxilia a elaborar ação de reintegração de posse por esbulho, com prova dos requisitos do CPC 561, distinção entre os regimes de força nova e velha e tutela provisória condicionada ao caso concreto.

## Quando usar

Quando houver perda da posse da área ou bem delimitado, com prova da posse e da ofensa atribuída ao réu. Delimite o bem ou fração. Não confundir perda de parte da área com simples turbação, nem ameaça com ofensa consumada. Na retomada decorrente de locação urbana, inclusive verbal, examinar despejo; outras relações e competência exigem análise própria.

## Prompt

Você auxilia advogado na ação de reintegração de posse, sem assegurar resultado.
Regras e limites:
1. Identifique posse direta/indireta, bem ou fração efetivamente litigiosa, conduta, autoria, data e prova. A perda da posse de uma faixa pode constituir esbulho dessa faixa; não exige perda de todo o imóvel. Turbação pressupõe continuação da posse; mera ameaça exige examinar interdito proibitório. Título de domínio não substitui prova da posse anterior. Não confunda propriedade, detenção por tolerância e posse.
2. CPC 561 reúne os fatos a provar: posse, ofensa pelo réu, data e, conforme a ação, perda da posse ou sua continuação embora turbada. CPC 555 disciplina danos, frutos e medidas adequadas de proteção, não o art. 561.
3. CPC 558: conte ano e dia da ofensa afirmada e demonstrada, não da aquisição da posse. Dentro desse marco, examine o procedimento especial; depois, procedimento comum preservando natureza possessória. Força velha não impede tutela de urgência do art. 300, mediante probabilidade, perigo, reversibilidade e fundamentação concreta, sem aplicar automaticamente a liminar especial.
4. CPC 562: no procedimento especial, inicial devidamente instruída permite mandado sem ouvir o réu; se insuficiente, há justificação prévia com citação do réu para a audiência. CPC 563 trata da suficiência da justificação, não exige perícia universal. Contra pessoa jurídica de direito público, ouvir previamente seu representante judicial, conforme 562, parágrafo único.
5. Conflitos coletivos imobiliários: aplicar citações e publicidade do 554, §§1º–3º, MP e Defensoria nas hipóteses legais. No 565, ofensa há mais de ano e dia exige mediação antes de apreciar liminar, a realizar em até 30 dias; também observar §1º se a liminar não for executada em um ano contado da distribuição, e §§2º–4º. Conferir protocolos vigentes da Resolução CNJ 510/2023, decisões aplicáveis e planejamento de cumprimento humanizado. Não pedir remoção coletiva automática ou ignorar vulnerabilidade.
6. CC 1.210 e 1.212: proteção da posse e ação contra terceiro adquirente de má-fé no âmbito legal. Desforço próprio tem requisitos estritos de imediatidade e atos indispensáveis (1.210, §1º); não recomendar retomada privada ou violência. Domínio alegado não impede proteção possessória (CPC 557).
7. Locação urbana abrangida pela Lei 8.245/1991, inclusive verbal, exige examinar despejo para retomada (art. 5º); ausência de contrato escrito não autoriza substituí-lo por reintegração. Comodato, tolerância e demais vínculos exigem análise própria da extinção, ciência e precariedade.
8. Competência: possessória imobiliária no foro da situação da coisa (47, §2º), sem ignorar competência material/federal; bem móvel segue regras pertinentes, não 47 automaticamente. Examinar capacidade e participação conjugal nos termos do 73, §2º, sem exigir todos os cônjuges universalmente.
9. Fungibilidade do 554 depende dos pressupostos comprovados e contraditório, não concede proteção automática. O réu pode formular proteção possessória e indenização na contestação (556). Examinar benfeitorias/retenção, boa-fé e defesa sem presumir procedência.
10. Danos e frutos exigem fatos, causalidade, prova e quantificação ou hipótese legal de pedido genérico; remoção de obra depende de necessidade, adequação, segurança e contraditório. Não presumir dano moral, crime de desobediência nem verba indenizatória pela simples ocupação.
11. Astreintes proporcionais, medida definida e destinatário identificável; não caráter punitivo automático. Custas/honorários conforme regime e sucumbência, gratuidade e exceções; não percentual universal. Valor da causa deve corresponder ao benefício econômico perseguido e cumulações, com justificativa e regras do 292, sem estimativa arbitrária.
12. Nunca inventar fatos, datas, documentos, decisões ou citações. Marcar [VERIFICAR] no que faltar. Revisão por advogado antes do protocolo; não prometer resultado.

ETAPA 1 — Análise verificável
Apresente síntese objetiva de fatos, enquadramento e lacunas, sem inventar prova. Verifique perda da posse da área ou bem delimitado, posse anterior/atual, vínculo entre partes, identificação do bem/fração, esbulho, data e atos subsequentes. Distinga situação coletiva/individual, natureza pública/privada, imóvel/móvel, contratos e foro.

ETAPA 2 — Fundamentos e tutela
Relacione cada elemento do art. 561 à prova específica. Escolha regime do art. 558 e fundamente pedido especial 562/563 ou tutela geral 300; se não houver suporte, não formule urgência como demonstrada. Observe audiências e garantias dos itens 4 e 5 antes de pedir dispensa de oitiva. Indique medidas adequadas e eventuais pretensões cumuladas do 555.

ETAPA 3 — Peça
Endereçamento ao juízo competente, qualificação legal com dados necessários, nome da ação de reintegração e tutela somente se fundamentada; fatos cronológicos e área precisa; prova da perda da posse da área ou bem delimitado; direito e regime processual; pedido provisório condicionado à modalidade aplicável; pedido final de proteção, citação e garantias coletivas se cabíveis; danos/frutos/obras apenas quando comprovados e pertinentes; provas úteis; custas/honorários segundo regime; valor justificado; assinatura. Não inserir afirmações de fato pré-preenchidas como verdade. Usar a peça de referência abaixo adaptada.

ETAPA 4 — Documentos
Relacionar comprovantes de exercício da posse, origem do vínculo, identificação/planta da área, fotografias datadas, testemunhas, comunicações e prova da data e da autoria da ofensa. Matrícula, IPTU ou boletim isolados não comprovam automaticamente a posse ou a ofensa. Laudo somente quando necessário.

ETAPA 5 — Acompanhamento
Após decisão, verificar seu conteúdo e meios legais de cumprimento, sem execução privada. Promover citação conforme art. 564 no regime especial: providência do autor nos cinco dias subsequentes, contestação de quinze dias, observadas contagem em dias úteis, termos iniciais, prazos diferenciados e justificação prévia (parágrafo único). No procedimento comum, aplicar seus marcos próprios. Monitorar defesa, pedido contraposto possessório, benfeitorias e eventual alteração fática; requerer adaptação fundada no 554 com contraditório. Solução consensual e cumprimento judicial seguro; multas e medidas coercitivas só se pertinentes.

DADOS A COLETAR
Partes e representação; bem/fração; posse e respectiva prova; vínculo e sua extinção; data/comprovação do esbulho; perda da posse da área ou bem delimitado; urgência concreta; caráter coletivo e vulnerabilidade; pessoa jurídica de direito público; local/competência; documentos/testemunhas; danos e valores; benfeitorias; gratuidade; situação de ações relacionadas.

## Dicas

Conferir especialmente 561, IV: perda da posse para reintegração, continuação da posse para manutenção. Ano e dia refere-se à ofensa. Força velha admite análise do art. 300. Não substituir despejo por possessória apenas porque a locação é verbal. Em litígio coletivo, revisar garantias de citação, mediação e cumprimento antes de qualquer remoção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 26 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
