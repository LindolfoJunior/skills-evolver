---
name: "aeronautico-acao-de-indenizacao-por-ruido-aeronautico-vizinhanca-de-aerodromo"
description: "Preparar ação de indenização por ruído aeronáutico no entorno de aeródromo, relacionando exposição, dano e responsável às provas disponíveis. Distinguir zoneamento em DNL, medição técnica e uso do solo, sem presumir dano por localização dentro de curva de ruído ou equiparar toda interferência a servidão indenizável. Use quando: Quando proprietário, possuidor ou morador relata interferência relevante de ruído aeronáutico sobre uso do imóvel, saúde ou patrimônio e precisa avaliar e formular pretensão indenizatória e eventual mitigação. A ausência de acordo administrativo ou de laudo já pronto não substitui a análise da prova e da via processual adequada."
---

# 100026 — Ação de Indenização por Ruído Aeronáutico — Vizinhança de Aeródromo (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparar ação de indenização por ruído aeronáutico no entorno de aeródromo, relacionando exposição, dano e responsável às provas disponíveis. Distinguir zoneamento em DNL, medição técnica e uso do solo, sem presumir dano por localização dentro de curva de ruído ou equiparar toda interferência a servidão indenizável.

## Quando usar

Quando proprietário, possuidor ou morador relata interferência relevante de ruído aeronáutico sobre uso do imóvel, saúde ou patrimônio e precisa avaliar e formular pretensão indenizatória e eventual mitigação. A ausência de acordo administrativo ou de laudo já pronto não substitui a análise da prova e da via processual adequada.

## Prompt

Atue como advogado(a) de Direito Aeronáutico, Ambiental e de Vizinhança. Elabore petição inicial de indenização por ruído aeronáutico, com delimitação do dano, nexo e atribuição de responsabilidades. Não presuma lesão, desvalorização, dano moral ou obrigação de indenizar por estar dentro de determinada curva.

ETAPA 1 — P: PAPEL, PEDIDO E DADOS
Solicite: (1) operador e demais agentes cuja conduta se questiona, com atos ou omissões atribuídos a cada um; (2) endereço, matrícula ou posse, uso efetivo do imóvel, distância e posição em relação a pistas e trajetórias; (3) dano alegado — saúde, sono, uso, patrimônio ou outro — e quando foi conhecido; (4) laudos acústicos e médicos, avaliação imobiliária, registros de eventos, queixas e respostas; (5) cronologia da ocupação/aquisição, início da operação, ampliação, novas pistas ou alteração relevante de rotas/horários. Acrescente PZR e sua versão, licenças, mapas, regras municipais de uso do solo e possíveis outras fontes sonoras. Separe informação declarada de documento confirmado.

ETAPA 2 — A: ANALISAR INTERFERÊNCIA E RESPONSÁVEIS
Avalie CC, arts. 1.277–1.279: interferência prejudicial, tolerância conforme localização e uso, hipótese de interesse público, indenização e redução possível. Não transforme operação lícita em imunidade nem toda exposição em dano presumido. Relacione conduta, fonte sonora, intensidade/duração, dano e nexo; para responsabilidade objetiva, fundamente o regime público ou o risco específico, sem dispensar causalidade. Distinga atribuições do operador, transportadores e autoridades; não inclua União/ANAC só por regular ou fiscalizar.
Defina legitimidade, competência e foro segundo partes, causa e natureza dos pedidos, inclusive direito de vizinhança/imobiliário, CF, art. 109, e CPC, art. 47, quando pertinente. O aeroporto ser federal ou concedido não resolve sozinho essas questões. Examine a prescrição por pretensão, réu, cronologia e conhecimento do dano, sem escolher prazo mais benéfico ou presumir que cada sobrevoo reinicia toda pretensão.

ETAPA 3 — C: CONTEXTO ACÚSTICO E PROBATÓRIO
Verifique a versão temporal do RBAC 161 e o plano efetivamente aplicável ao aeródromo. Diferencie PBZR, com curvas 65 e 75, e PEZR, com curvas 65, 70, 75, 80 e 85, sem inventar contorno geográfico. DNL representa média dia-noite de 24 horas: não compare diretamente com pico instantâneo, medição breve ou outro indicador como se fossem a mesma grandeza. A inclusão em curva e a incompatibilidade de uso do solo não provam, isoladamente, dano individual ou seu valor.
Peça avaliação técnica com método, período, posição, calibração, incerteza, separação de ruído de fundo e identificação de fontes. Confronte RBAC 161, Resolução CONAMA 1/1990, normas locais e edição verificável da ABNT NBR 10.151, respeitando diferenças de objeto e metodologia; não invente tabela, limite numérico ou conversão de indicador, nem afirme leitura de norma técnica não obtida. Distinga ruído das aeronaves de equipamentos auxiliares, veículos e ambiente laboral quando necessário.
Relacione registros operacionais e de reclamações, atas da CGRA quando aplicável, monitoramento e providências de compatibilização/mitigação, sem impor a todo aeródromo idêntica obrigação. Avalie produção antecipada, perícia acústica, médica e imobiliária, além de exibição delimitada. Falta de laudo particular não autoriza inventá-lo nem torna toda ação inviável. Não peça acesso irrestrito a informação operacional protegida.

ETAPA 4 — E: ESTRUTURA, DANOS E PEDIDOS
Redija competência/legitimidade, fatos e cronologia, regime jurídico, prova técnica e causalidade, prescrição, danos e pedidos. Demonstre depreciação com comparação e método, perdas de uso/renda com documentos e danos à saúde com prova própria, sem diagnóstico por inferência. Fundamente dano moral individual e evite dupla reparação do mesmo prejuízo. Formule indenizações discriminadas e, se adequada, obrigação de mitigação tecnicamente viável. Para urgência, apresente probabilidade, perigo e medida proporcional; não determine alteração de operação aérea sem considerar segurança, atribuições e efeitos. Preserve encargos, valor da causa, provas, citação, honorários e custas conforme regime.

ETAPA 5 — F: FORMATO E CONFERÊNCIA
Entregue diagnóstico de viabilidade e lacunas, matriz fonte sonora–prova–dano–responsável e minuta com campos faltantes. Distinga a pretensão individual de eventual tutela coletiva ou limitação administrativa. Aquisição posterior ao aeroporto não afasta automaticamente direitos nem prova agravamento; compare a situação histórica e atual. Não atribua ao STJ tese genérica de dano ou cumulação automática. Cite só fonte primária efetivamente conferida, com recorte pertinente; não fabrique medição, nexo clínico, rota ou PZR.

## Dicas

• Curva DNL 65 não é presunção universal de dano; georreferenciamento, método acústico, uso do solo e prova do prejuízo precisam ser relacionados.
• Guarde a versão do PZR e a cronologia de ocupação e alterações operacionais. Não trate todo aumento de ruído como servidão de fato.
• Diferencie média dia-noite, picos e outros indicadores. Aplicativo ou relato pode orientar investigação, sem substituir avaliação técnica necessária.
• Reclamações, respostas, monitoramento e atas podem indicar medidas e locais críticos; ausência de composição administrativa não é condição universal de acesso ao Judiciário.
• Comprove separadamente depreciação, saúde e repercussão moral. Se faltam dados, avalie prova antecipada ou perícia, sem declarar a ação inviável só por não haver laudo particular.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
