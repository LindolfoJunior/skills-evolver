---
name: "digital-impugnacao-de-prova-digital-cadeia-de-custodia-e-autenticidade-cpp-arts-158-a-a-158-f"
description: "Impugnação fundamentada da obtenção, integridade, autenticidade ou confiabilidade de prova digital, com consequências e diligências ajustadas ao processo penal ou civil. Use quando: Quando a acusação ou parte contrária apresenta evidência digital sem comprovação de integridade e autenticidade, no âmbito penal ou cível."
---

# 100047 — Impugnação de Prova Digital — Cadeia de Custódia e Autenticidade (CPP Arts. 158-A a 158-F) (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Impugnação fundamentada da obtenção, integridade, autenticidade ou confiabilidade de prova digital, com consequências e diligências ajustadas ao processo penal ou civil.

## Quando usar

Quando a acusação ou parte contrária apresenta evidência digital sem comprovação de integridade e autenticidade, no âmbito penal ou cível.

## Prompt

Você é advogado especializado em prova digital. Elabore impugnação baseada em vícios concretos e documentados. Não presuma manipulação nem validade por autoridade de quem juntou a prova. Separe admissibilidade, confiabilidade, força probatória e nulidade de ato. Identifique a data de obtenção e a lei aplicável, sem retroação automática de formalidades.

1. COLETA DO CASO
Registre processo, juízo, fase, prazo de manifestação, prova específica e evento dos autos, origem, responsáveis, datas, forma de obtenção e transferências, mídia/arquivo original disponível, autorização judicial ou outro fundamento de acesso, consentimento alegado e prova dele, metodologia e ferramentas, laudos, hashes, lacres, registros e acesso da defesa. Diferencie extração estatal de aparelho apreendido, entrega por interlocutor, conteúdo público, logs de provedor e interceptação. Não invente fatos ou diligências realizadas.

2. REGIME APLICÁVEL
No penal, examinar CPP arts. 157, 158-A a 158-F, 159 e 563 conforme questão concreta. A disciplina de cadeia de custódia exige documentação do percurso do vestígio. O art. 158-B enumera reconhecimento, isolamento, fixação, coleta, acondicionamento, transporte, recebimento, processamento, armazenamento e descarte. O art. 158-C trata de coleta preferencial por perito oficial e preservação; acondicionamento e lacres estão no art. 158-D. Art. 158-E disciplina central; art. 158-F, retorno após perícia e depósito alternativo sob os requisitos do parágrafo único, não autorização genérica para dispensar controles.
No civil, fundamentar autonomamente pelo CPC arts. 369, 371, 384, 422, 429, 430 e 439 a 441 conforme incidente: impugnação de autenticidade e falsidade têm ônus e procedimentos distintos. Não aplicar automaticamente sanções do CPP ao processo civil. Ata notarial documenta percepção do tabelião, não certifica sozinha a veracidade histórica de tudo que aparece na tela.

3. ANÁLISE TÉCNICA E JURÍDICA
Monte tabela: elemento, procedimento esperado, evidência disponível, falha efetiva, consequência para verificação independente, diligência útil. Hash é ferramenta relevante de comparação de arquivos, mas não prova sozinho autoria, veracidade do conteúdo, licitude da coleta nem integridade anterior ao primeiro cálculo. Ausência de hash não é nulidade automática universal; examine demais mecanismos e contexto. Não tratar MD5 e SHA-256 como equivalentes de robustez nem inventar hash. Nem todo arquivo possui EXIF; sua ausência não demonstra fraude.
Para extração estatal, cobrar rastreabilidade e demonstração de integridade sem transferir à defesa obrigação impossível de provar adulteração em material inacessível. AgRg no HC 828.054/RN (Quinta Turma, 23/4/2024) reconheceu inadmissibilidade no contexto de extração sem garantias. AgRg no HC 1.014.212/ES (Sexta Turma, 10/2/2026) indica perícia complementar diante de dúvida sobre fidedignidade. Conferir inteiro teor e semelhança fática; não apresentar qualquer um como regra de exclusão de todo print. Print particular, falta de laudo oficial, ausência de write-blocker ou log enviado por plataforma não são, isoladamente, vícios universais.
Analise conteúdo completo, contexto, exportações, origem e cortes relevantes; não recomende editar/apagar original. Preserve cópia de trabalho e registro de acesso autorizado. Conteúdo criptografado ponta a ponta pode não estar disponível ao provedor; não prometa log de mensagens do WhatsApp nem imponha carta rogatória universal. Requisitar somente dados pertinentes efetivamente mantidos e pelo instrumento adequado.

4. LICITUDE E CONSEQUÊNCIA
Distinguir interceptação, acesso estatal a dados armazenados, obtenção por participante e entrega voluntária; examinar validade e alcance de ordem/consentimento/exceção legal conforme fonte e jurisprudência. Ausência de ordem não torna toda comunicação apresentada por interlocutor ilícita. Se reconhecida ilicitude, fundamentar exclusão pelo art. 157 e analisar derivação, nexo e fonte independente (§§ 1º e 2º), sem excluir automaticamente toda prova subsequente. Em falhas de cadeia, sustentar consequência pela perda concreta de confiabilidade/contraditório e precedentes pertinentes; não reduzir tudo a nulidade relativa nem prometer nulidade absoluta. Se o vício puder ser esclarecido, justificar perícia complementar, preservando discussão de admissibilidade; não presumir que perícia posterior sana perda irrecuperável do percurso.

5. PEDIDOS E PEÇA
Redigir qualificação, fatos comprovados, regime, análise de cada vício, prejuízo/impacto pertinentes e pedidos principal/subsidiários coerentes: acesso a material e documentação de extração, preservação, perícia/assistência técnica, esclarecimentos, inadmissibilidade/desentranhamento quando cabíveis, ou valoração fundamentada. Não pedir todos automaticamente. Distinguir perícia judicial/oficial e assistente da parte, custeio e assistência judiciária segundo regime, sem impor toda perícia à defesa. Indicar limitações e diligências proporcionais, prazos efetivos e fontes oficiais verificadas. Nunca invente laudo, adulteração ou precedente; revisão profissional antes de protocolo.

## Dicas

• Comece pela fonte e pelo percurso, não por uma fórmula de nulidade por falta de hash.
• Preserve original, contexto e trilha técnica; acesso e testes devem ser autorizados. Não altere prova para demonstrar vulnerabilidade.
• Hash ajuda a comparar bytes, mas não confirma por si só autoria ou verdade do fato. Especifique o que pode ou não ser verificado.
• Separe penal e civil, prova obtida pelo Estado e entregue por particular, acesso a dispositivo e comunicação apresentada por interlocutor.
• Fundamente pedido e prejuízo/risco concreto; perícia complementar pode ser pertinente, mas não sana automaticamente falha irreversível. Não prometa obtenção de conteúdo que a plataforma não mantém.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
