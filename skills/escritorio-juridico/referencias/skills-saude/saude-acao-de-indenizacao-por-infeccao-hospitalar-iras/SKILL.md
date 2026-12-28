---
name: "saude-acao-de-indenizacao-por-infeccao-hospitalar-iras"
description: "Estrutura análise e minuta de reparação por alegada infecção relacionada à assistência à saúde durante internação, distinguindo defeito do serviço, origem, causalidade, regimes público/privado, provas e danos individualizados. Use quando: Quando infecção identificada durante a internação ou após a alta puder estar relacionada à assistência e houver dano, suspeita documentada de falha preventiva ou de resposta, necessidade de preservar prontuário ou de avaliar ação contra o responsável efetivo."
---

# 13 — Ação de Indenização por Infecção Hospitalar (IRAS) (Saúde)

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

Estrutura análise e minuta de reparação por alegada infecção relacionada à assistência à saúde durante internação, distinguindo defeito do serviço, origem, causalidade, regimes público/privado, provas e danos individualizados.

## Quando usar

Quando infecção identificada durante a internação ou após a alta puder estar relacionada à assistência e houver dano, suspeita documentada de falha preventiva ou de resposta, necessidade de preservar prontuário ou de avaliar ação contra o responsável efetivo.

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

P.A.C.E.F: execute as cinco etapas abaixo.

A. PROBLEMATIZAÇÃO
Antes da minuta, organize cronologia de admissão, procedimentos, sintomas, coleta e resultado de exames, identificação da infecção, intervenção e desfecho. Investigue se havia infecção/colonização ou internação anterior, comorbidades e riscos relevantes, sem concluir origem pelo nome da bactéria. Identifique internação, UTI, cirurgia, dispositivo e respectivas datas. Relacione os fatos que apontam falha de prevenção, detecção ou tratamento e as provas contrárias. Confirme existência e atuação da CCIH e documentos disponíveis; não presuma irregularidade por mera falta de informação ao paciente. Indique questões a infectologista ou outro profissional habilitado, sem diagnóstico próprio.

B. ANÁLISE JURÍDICA
Faça matriz por réu: conduta/dever, regime, defeito ou culpa quando exigida, dano, nexo, prova disponível e lacuna. Separe defeito de estrutura/enfermagem/assepsia de ato técnico médico e de omissão posterior no diagnóstico/tratamento. Hospital privado não responde por qualquer infecção só porque ocorreu em sua unidade; a defesa de inexistência de defeito ou ruptura causal deve ser examinada com o contexto, não rebatida apenas com a palavra objetiva. Se o atendimento for SUS, fundamente o regime público e a distribuição da prova sem inversão consumerista automática. Confira vigência, âmbito e artigo da regra sanitária efetivamente pertinente e decisões com fatos comparáveis.

C. CONSTRUÇÃO ARGUMENTATIVA
Apresente tese principal, alternativas e riscos com suporte, incluindo possíveis causas extrahospitalares, risco inerente e causalidade multifatorial. Formule plano probatório proporcional: prontuário e exames, registros de CCIH/NSP, investigação de surto, registros de processamento/dispositivos e dados pertinentes de notificação. Solicite versões ou extratos necessários com sigilo e anonimização de outros pacientes; não trate informação de terceiros como livremente acessível. Quesitos devem abordar critérios diagnósticos aplicáveis, plausibilidade temporal, origem, padrão de prevenção, adequação da resposta e contribuição causal de cada conduta. Não ordene alteração de tratamento nem converta negligência estrutural em fato incontroverso sem prova.

D. EXPOSIÇÃO ESTRUTURADA
Se houver dados suficientes, redija inicial: (1) juízo e rito competentes, partes e representação/legitimidade; (2) fatos documentados e cronologia, separando suspeita e conclusão técnica; (3) fundamento específico da responsabilidade de cada réu e nexo, sem solidariedade presumida; (4) danos próprios, transmitidos e reflexos, com valores e critérios comprováveis; (5) tutela apenas com probabilidade e risco concretos; (6) pedidos individualizados e compatíveis, citação e acessórios corretos; (7) prova técnica, exibição e quesitos pertinentes; (8) valor da causa e fechamento. Não invente vara de saúde existente, dados pessoais, laudo ou quantia. Se faltar informação essencial, entregue a análise e as pendências executáveis antes de uma minuta utilizável.

E. FORMULAÇÃO FINAL
Confira: regime/custeio e réus; critérios IRAS específicos; ausência de inferência automática por 48 horas, patógeno ou sepse; prova de falha e nexo; direitos de acesso/sigilo; prescrição com cronologia; dano/legitimidade por pessoa; ausência de duplicidade; tutela, rito e cálculo fundamentados; fontes e limites. Separe providência a obter de prova já existente e minuta de ação efetivamente ajuizada.

DADOS DO CASO
1. Paciente/representante e, se faleceu, pessoas com pretensão própria ou direito transmitido, parentesco, representação e dependência.
2. Advogado e dados de habilitação para a minuta.
3. Hospital/gestor, natureza pública ou privada, CNPJ/endereço quando necessário, fonte de custeio e UTI/setor.
4. Internação: datas, motivo, condição inicial, internações anteriores, cirurgia, dispositivos, ventilação e períodos relevantes.
5. Infecção: sinais, diagnósticos registrados, datas de coleta/resultado, microrganismo e suscetibilidade quando disponíveis, critérios técnicos utilizados e prova sobre situação inicial.
6. Evolução/desfecho: intervenções, nova internação, sequelas ou óbito, declaração de óbito e causas documentadas, sem inferir nexo da palavra sepse.
7. Danos: despesas e pagador, afastamento/renda, incapacidade, dependentes, funeral, consequências extrapatrimoniais e pretensões individualizadas.
8. Documentos e pendências: prontuário, culturas, informação/consentimento, relatórios de CCIH/NSP, fiscalização/surto, parecer técnico, tentativas de acesso e eventual prazo urgente.
Colete dados clínicos e de terceiros somente na extensão necessária e preserve o sigilo.

DIREITOS DO PACIENTE E OBTENÇÃO DA PROVA
Examine também a Lei 15.378/2026 (Estatuto dos Direitos do Paciente), publicada e vigente desde 07/04/2026, com aplicação temporal individualizada a cada ato. Ela alcança profissionais, serviços públicos/privados e operadoras, sem afastar a legislação específica. Arts. 8º e 9º: cuidados oportunos, instalações adequadas, segurança e informação sobre insumos; transferência depende de condição clínica segura, melhor interesse, leitos/regulação e envio dos registros. Arts. 11 a 14: participação, informação acessível e atualizada sobre riscos/alternativas, cuidados após alta, segunda opinião (art. 18), consentimento e respeito às diretivas nas condições legais. Art. 19: acesso ao prontuário sem exigir justificativa, cópia sem ônus, retificação e segurança; combine com o CEM e regras específicas de representação, guarda e liberação. No âmbito temporal do Estatuto, confronte eventuais restrições éticas anteriores com o direito legal e a proteção de dados de terceiros; não trate exceção infralegal como limitação automática ao acesso legalmente assegurado. Arts. 15 a 17: confidencialidade inclusive após morte, privacidade e autorização para terceiros, inclusive familiares, ressalvadas exceções legais. Identifique titular, representante efetivamente habilitado e fundamento da divulgação; parentesco não libera todo registro. Não deduza defeito, culpa, nexo ou indenização automaticamente de uma infecção, resultado insatisfatório ou da mera invocação do Estatuto.

## Dicas

• IRAS pode manifestar-se após a alta. Não use 48 horas, bactéria resistente ou sepse na declaração de óbito como prova automática de origem e nexo.
• Separe falha preventiva, ato médico e demora na resposta. Responsabilidade objetiva do serviço não dispensa dano e causalidade.
• Peça prontuário e registros pertinentes de CCIH/NSP com proteção de terceiros; não presuma que todos os relatórios sejam públicos ou que ausência de cópia comprove inexistência do programa.
• Perícia e quesitos devem enfrentar o nexo concreto e causas alternativas; o laudo não tem superioridade absoluta por seu nome.
• Na morte, distinga danos próprios/reflexos, direitos transmitidos e dependência econômica. Não inclua toda a família automaticamente.
• Prescrição depende do regime e dos fatos. Não escolha livremente entre três e cinco anos nem espere laudo sem examinar o risco de prazo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
