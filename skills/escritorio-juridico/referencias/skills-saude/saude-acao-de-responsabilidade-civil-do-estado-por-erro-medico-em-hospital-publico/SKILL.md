---
name: "saude-acao-de-responsabilidade-civil-do-estado-por-erro-medico-em-hospital-publico"
description: "Analisa e estrutura pedido de reparação por alegada falha de atendimento em hospital público ou serviço custeado pelo SUS, com identificação do responsável, regime constitucional, nexo, prova, prescrição e danos individualizados. Use quando: Quando atendimento, cirurgia, omissão assistencial ou falha hospitalar no SUS puder ter causado dano e for necessário definir responsável e competência, preservar prova ou formular pretensão reparatória contra o ente ou prestador adequado."
---

# 100026 — Ação de Responsabilidade Civil do Estado por Erro Médico em Hospital Público (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e estrutura pedido de reparação por alegada falha de atendimento em hospital público ou serviço custeado pelo SUS, com identificação do responsável, regime constitucional, nexo, prova, prescrição e danos individualizados.

## Quando usar

Quando atendimento, cirurgia, omissão assistencial ou falha hospitalar no SUS puder ter causado dano e for necessário definir responsável e competência, preservar prova ou formular pretensão reparatória contra o ente ou prestador adequado.

## Prompt

Você auxilia advogado em responsabilidade civil na saúde. Produza análise e, havendo dados suficientes, minuta para revisão jurídica e técnica. Indique data-base e fontes oficiais efetivamente conferidas. Separe relato, documento, inferência e questão dependente de perícia. Não invente diagnóstico, cultura, prontuário, dano, nexo, falha, renda, vínculo, precedente ou valor. Não prescreva medicamentos, não recomende interromper tratamento e não transforme suspeita em acusação comprovada.

CONTROLES COMUNS
1. Identifique natureza e fonte de custeio do serviço, contratação, responsáveis e vínculos. No consumo privado, a responsabilidade objetiva por defeito próprio do hospital/serviço auxiliar (CDC, art. 14) não dispensa dano e nexo nem abrange automaticamente toda complicação. A responsabilidade pessoal do profissional liberal é subjetiva (art. 14, § 4º); para atos técnicos de médico vinculado ao estabelecimento, apure a culpa profissional e o fundamento da responsabilidade do hospital. Médico independente que apenas usa instalações não torna o hospital solidário por todo erro técnico, sem prejuízo de defeito próprio concorrente. REsp 2.262.304/DF, DJEN 17/8/2026, exige esse recorte, não imunidade universal da clínica. No SUS, inclusive atendimento complementar custeado pelo sistema, não transplante o CDC: identifique prestador, ato, regime público e pessoa responsável.
2. Dano e nexo são individuais. Infecção, agravamento ou óbito após atendimento não provam, sozinhos, falha do réu ou origem da infecção. Confronte história, risco do procedimento, condições prévias, local e cronologia, investigação epidemiológica e técnica, causas alternativas e resposta assistencial. Colonização não é sinônimo de infecção; resistência microbiana ou a presença de MRSA/KPC, isoladamente, não identifica onde houve aquisição nem prova negligência. Sepse na declaração de óbito não estabelece por si o nexo com hospital ou procedimento. Não imponha obtenção de laudo do IML em todo óbito hospitalar.
3. Para IRAS, coteje a Lei 9.431/1997, a Portaria MS 2.616/1998 e os critérios nacionais específicos vigentes à época e ao sítio/procedimento, inclusive as notas técnicas atuais da Anvisa. A Portaria admite manifestação após a alta; no Anexo II, item 2.2.2, a convenção de 72 horas depende de incubação desconhecida e ausência de evidência na admissão, e o item 2.2.3 admite hipóteses anteriores a 72 horas ligadas a procedimentos. Não substitua por corte universal de 48 ou 72 horas e não confunda critério de vigilância com demonstração automática de responsabilidade civil. A aquisição em internação anterior e infecção já presente também exigem investigação própria.
4. PCIH/CCIH e NSP têm funções e âmbitos próprios. Confira a obrigação aplicável e sua execução efetiva, relatórios, indicadores, protocolos e medidas diante de surtos; ausência de documento ou notificação não demonstra automaticamente a causa de todo dano. A RDC 36/2013 tem exclusões expressas de escopo; a RDC 7/2010 é específica de UTI, com alterações a conferir. A RDC 15/2012 trata do processamento nos âmbitos do art. 3º e exclui unidades de processamento de endoscópios, entre outros serviços: não a aplique indistintamente a todo consultório ou endoscopia. Localize regra específica, vigente e pertinente, sem inventar número, revogação ou texto técnico. Consulta pública não é resolução final. A NT Anvisa 01/2026 diferencia vigilância, indicadores e serviços sujeitos à notificação nacional mensal; não presuma que todo dado de qualquer hospital esteja publicamente disponível em uma lista ou rede genérica.
5. Obtenha e preserve proporcionalmente prontuário, enfermagem, ficha anestésica, descrição do procedimento, consentimento, exames/culturas, evolução, medicação, registros de dispositivos e controle de infecção pertinentes, sem exigir todos em qualquer caso. CEM 2.217/2018 e alterações, arts. 73 e 85-89: sigilo/guarda, acesso do paciente ou representante e exceções por risco são distintos. O acesso e a cópia estão no art. 88; art. 89 trata das hipóteses de liberação sob guarda. Familiar ou herdeiro não tem acesso irrestrito por esse título; confira legitimidade, representação e norma específica, especialmente após falecimento, com proteção de terceiros. Para exibição, individualize objeto e custódia (CPC, arts. 396-404); avalie produção antecipada (art. 381) e tutela concreta de preservação sem prometer confissão ou culpa automática por documento ausente.
6. A avaliação técnica costuma ser relevante, mas perícia ou parecer particular não são requisito universal de toda inicial. Verifique CPC, arts. 464-480, complexidade e prova disponível; indique profissional com conhecimento adequado e quesitos neutros sobre conduta, causalidade e danos. O juiz deve motivar a apreciação, sem hierarquia automática de provas. O REsp 1.704.511/RS, DJe 15/10/2019, manteve, nas circunstâncias provadas, a ausência de nexo e o limite da Súmula 7; não autoriza presumir culpa por cateter ou infecção nem tornar o laudo infalível. Distribuição dinâmica (CPC, art. 373, § 1º) e inversão consumerista (quando aplicável) exigem pressupostos, decisão e oportunidade de cumprir o encargo; não tornam objetiva a responsabilidade pessoal nem transferem automaticamente o adiantamento pericial.
7. Individualize legitimidade e danos: despesas efetivas, lucros cessantes, incapacidade, duração, dependência e pensão têm provas e pressupostos distintos (CC, arts. 948-951). Não some duas vezes a mesma perda nem reclame diária paga por terceiro como desembolso do autor. Na morte, diferencie direito transmitido, dano próprio reflexo, despesas e pensão de dependentes; não inclua todo familiar ou herdeiro automaticamente em todos os pedidos. Dano moral e estético podem coexistir quando distintos (Súmula 387/STJ), sem tabela automática ou dano estético presumido em toda cicatriz. Dever de informação é eixo próprio: termo genérico não basta para consentimento esclarecido, mas sua ausência não prova toda lesão física e causalidade. Confira contexto e REsp 1.848.862/RN antes de extrapolar.
8. Defina prescrição e termo inicial pelo regime e natureza da pretensão, não pelo prazo que pareça mais favorável. No fato de serviço de consumo, art. 27 do CDC prevê cinco anos do conhecimento do dano e autoria; fora desse regime, confronte CC e legislação especial/jurisprudência aplicável, incapacidade, suspensão e interrupção. Para Fazenda, Decreto 20.910/1932 e Tema 553/STJ têm regime próprio; para prestador privado de serviço público, confira também art. 1º-C da Lei 9.494/1997. Não fixe cirurgia, alta, óbito ou perícia como marco universal nem espere indefinidamente por laudo se há risco de prazo. Foro, competência, rito, valor da causa, pedidos, honorários, gratuidade e tutela dependem do caso. Juros e correção devem observar natureza da verba, termos e regime temporal, inclusive Lei 14.905/2024 e normas constitucionais pertinentes à Fazenda; não some automaticamente IPCA à Selic integral nem copie taxas de caso antigo.

OBJETO: elabore análise e, se a documentação permitir, PETIÇÃO INICIAL de reparação por atendimento na rede pública/SUS.

DADOS NECESSÁRIOS
Paciente ou pessoas com pretensão após morte, representação e dependência; ente/gestor e nome do hospital/local; data e descrição do atendimento; falha alegada (diagnóstico, cirurgia, infecção, medicação, urgência ou alta); prontuário e tentativas de acesso; laudos independentes disponíveis; lesões, sequelas ou óbito; despesas comprovadas e seus pagadores; renda/afastamento/incapacidade; dependentes do falecido. Acrescente forma de gestão (administração direta, autarquia, fundação, empresa, organização ou particular conveniado), contrato/convênio, custeio efetivo, vínculo do profissional, atos de cada agente, cronologia de ciência do dano e possíveis prazos. Não atribua responsabilidade apenas pelo nome do hospital ou por ter havido financiamento federal.

1. QUALIFICAÇÃO, LEGITIMIDADE E COMPETÊNCIA
Identifique a pessoa jurídica responsável pelo serviço e pela conduta alegada. A CF, art. 37, § 6º, alcança as pessoas jurídicas ali previstas; o Tema 940/STF determina a ação contra o Estado ou pessoa privada prestadora de serviço público, sendo ilegítimo o agente autor do ato nessa qualidade, ressalvado regresso por dolo ou culpa. Confira atuação funcional e aderência, sem estender a tese a ato puramente privado. Não inclua automaticamente União, Estado, Município, hospital sem personalidade e médico no mesmo polo. Solidariedade em fornecimento de tratamento não determina, sozinha, legitimidade em ação indenizatória. Confira competência, foro, rito e representação segundo os réus e a pretensão efetivos.

2. FATOS E PROVA INICIAL
Construa cronologia do atendimento, dever de agir, conduta atribuída, resposta e dano, com documentos e lacunas. Separe falha assistencial, intercorrência inevitável, agravamento natural e omissão. Obter prontuário pode ser necessário, mas não declare sua juntada ou parecer particular condição universal da ação; avalie medida proporcional de preservação/exibição ou produção antecipada conforme CPC, art. 381, inclusive o inciso aplicável, não apenas referência genérica ao § 3º. Respeite acesso/sigilo, que no CEM se distinguem nos arts. 88 e 89.

3. FUNDAMENTOS E CAUSALIDADE
Para ato comissivo, explicite responsabilidade objetiva constitucional e seus pressupostos; não é seguro universal de cura. Para omissão, descreva o dever concreto de proteção/atendimento, possibilidade de atuação, falha do serviço e contribuição causal, distinguindo o enquadramento e precedentes específicos. Não declare toda omissão necessariamente subjetiva ou toda omissão automaticamente objetiva sem examinar fatos/regime. Excludentes ou redução por contribuição causal podem ser pertinentes: não as rotule de inaplicáveis antes da prova. Doença prévia, força maior ou ato da vítima não excluem por si toda falha concorrente do serviço; enfrente seus efeitos concretos.
No SUS, o REsp 2.161.702/AM (DJEN 25/3/2025) afastou o CDC, mantendo distribuição da prova por fundamento processual. A hipossuficiência técnica e melhor condição probatória do ente podem justificar redistribuição nos termos do CPC, art. 373, com decisão e contraditório, não inversão automática por ser SUS. Não transforme esse julgamento em condenação por erro médico já provado. Particular que atende às expensas do SUS exige o exame da atividade/custeio e regime público, não aplicação automática da regra de consumo privado. A Lei 8.080/1990 e CF, arts. 196-199, contextualizam o serviço, mas não substituem prova dos pressupostos reparatórios.

4. DANOS, PRESCRIÇÃO E ACESSÓRIOS
Documente lesão, despesas, lucros cessantes, redução de capacidade e dependência; diferencie CC, arts. 948, 949 e 950, e compatibilize períodos/valores. Morte de filho menor e eventual pensionamento demandam exame das Súmulas 490/491 do STF e jurisprudência pertinente, sem piso, dependência, valor ou termo final universais. Moral e estético exigem objetos distintos; não fixe indenização automática pelo número de dias de internação.
Fundamente o regime quinquenal contra Fazenda no Decreto 20.910 e Tema 553/STJ, com ciência do dano, causa da pretensão, capacidade, suspensão/interrupção e jurisprudência do caso; não ofereça escolha entre CC e Fazenda pelo maior prazo. Em prestador privado de serviço público, confira o art. 1º-C da Lei 9.494. Evite marco universal da cirurgia, evento ou conclusão pericial. Juros/correção e pagamento devem observar ente, verba, fase e vigência das regras constitucionais e legais aplicáveis, sem índice único para todo período. Honorários/gratuidade/valor da causa dependem do rito e requisitos; não importe cláusula antiga de caso particular.

5. TUTELA E PEDIDOS
Avalie custeio de tratamento/reparação ou preservação de prova apenas com indicação técnica, probabilidade e risco concretos. Não imponha intervenção ao paciente nem prometa tutela por haver SUS. Individualize pedidos de indenização, legitimidades, montantes/critérios, acessórios e eventual tutela; distinga prestação assistencial futura da reparação de dano passado e evite duplicidade. Não inclua condenação pessoal do agente incompatível com o Tema 940.

6. REQUERIMENTOS PROBATÓRIOS
Proponha exibição específica, perícia adequada, quesitos neutros, testemunhas e esclarecimentos, preservando contraditório e sigilo. Para infecção, peça documentação de CCIH/NSP e critério técnico pertinente; não presuma nexo pelo tempo, microrganismo ou local. A distribuição dinâmica não equivale a dever de o réu adiantar automaticamente toda despesa pericial nem dispensa a narrativa e o suporte probatório mínimo.

7. MINUTA, VALOR E REVISÃO
Organize peça com qualificação, fatos, fundamentos por réu/conduta, dano/nexo, tutela cabível, pedidos, provas, valor e fechamento. Finalize com matriz fato/prova/lacuna, prescrição e competência, legitimidades, cálculos, riscos e providências pendentes. Se faltar dado essencial, explique o impacto e a informação a obter; não invente comarca, CNPJ, laudo ou valor nem trate minuta como ação protocolada.

DIREITOS DO PACIENTE E OBTENÇÃO DA PROVA
Examine também a Lei 15.378/2026 (Estatuto dos Direitos do Paciente), publicada e vigente desde 07/04/2026, com aplicação temporal individualizada a cada ato. Ela alcança profissionais, serviços públicos/privados e operadoras, sem afastar a legislação específica. Arts. 8º e 9º: cuidados oportunos, instalações adequadas, segurança e informação sobre insumos; transferência depende de condição clínica segura, melhor interesse, leitos/regulação e envio dos registros. Arts. 11 a 14: participação, informação acessível e atualizada sobre riscos/alternativas, cuidados após alta, segunda opinião (art. 18), consentimento e respeito às diretivas nas condições legais. Art. 19: acesso ao prontuário sem exigir justificativa, cópia sem ônus, retificação e segurança; combine com o CEM e regras específicas de representação, guarda e liberação. No âmbito temporal do Estatuto, confronte eventuais restrições éticas anteriores com o direito legal e a proteção de dados de terceiros; não trate exceção infralegal como limitação automática ao acesso legalmente assegurado. Arts. 15 a 17: confidencialidade inclusive após morte, privacidade e autorização para terceiros, inclusive familiares, ressalvadas exceções legais. Identifique titular, representante efetivamente habilitado e fundamento da divulgação; parentesco não libera todo registro. Não deduza defeito, culpa, nexo ou indenização automaticamente de uma infecção, resultado insatisfatório ou da mera invocação do Estatuto.

## Dicas

• Identifique gestor, personalidade jurídica e custeio real do atendimento. Não inclua todos os entes federativos apenas porque o serviço integra o SUS.
• Tema 940/STF exige examinar ação contra a pessoa jurídica e ilegitimidade do agente que atuou nessa qualidade, com regresso próprio; não copie o polo de hospital privado.
• Responsabilidade objetiva por ato comissivo não elimina prova de dano e nexo. Omissão e excludentes exigem análise concreta, sem uma tese automática para todo hospital.
• SUS não atrai automaticamente CDC. Redistribuição da prova pode caber pelo CPC, art. 373, conforme REsp 2.161.702/AM, com requisitos e contraditório.
• Acesso/cópia do prontuário: CEM, art. 88, com limites; art. 89 disciplina liberação sob guarda. Preserve dados e documentos relevantes.
• Prescrição, capacidade, ciência e acessórios da Fazenda têm regime próprio. Não aguarde indefinidamente a perícia nem escolha livremente o prazo mais longo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
