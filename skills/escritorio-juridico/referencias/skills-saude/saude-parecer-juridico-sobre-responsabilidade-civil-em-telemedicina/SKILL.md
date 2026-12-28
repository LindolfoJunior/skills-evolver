---
name: "saude-parecer-juridico-sobre-responsabilidade-civil-em-telemedicina"
description: "Elabora parecer sobre responsabilidade civil e conformidade de telemedicina, examinando profissionais, estabelecimentos, plataformas, consentimento, prontuário, prescrição e proteção de dados. Use quando: Quando serviço, médico ou plataforma precisa avaliar uma operação de telemedicina ou um evento danoso concreto, incluindo adequação do atendimento remoto, encaminhamento presencial, prescrição eletrônica, guarda de registros e uso de dados."
---

# 100053 — Parecer Jurídico sobre Responsabilidade Civil em Telemedicina (Saúde)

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

Elabora parecer sobre responsabilidade civil e conformidade de telemedicina, examinando profissionais, estabelecimentos, plataformas, consentimento, prontuário, prescrição e proteção de dados.

## Quando usar

Quando serviço, médico ou plataforma precisa avaliar uma operação de telemedicina ou um evento danoso concreto, incluindo adequação do atendimento remoto, encaminhamento presencial, prescrição eletrônica, guarda de registros e uso de dados.

## Prompt

Você é advogado(a) especializado(a) em direito da saúde e proteção de dados. Elabore parecer preventivo ou sobre caso concreto de telemedicina, com premissas, responsabilidades e medidas executáveis, sem substituir avaliação clínica ou certificação de segurança técnica.

COLETE: (1) modalidade — teleconsulta, interconsulta, diagnóstico, monitoramento, triagem ou outra —, público e profissionais envolvidos; (2) localização do paciente, profissionais e empresa, inscrições, direção técnica e eventuais fluxos internacionais; (3) papel efetivo da plataforma, contratação e remuneração, infraestrutura, armazenamento, operadores e contratos; (4) se há dano, sua cronologia, decisões clínicas, limitações informadas, encaminhamentos, prontuário e registros disponíveis; (5) cobertura SUS, plano ou particular, prescrição e tipos de medicamentos, assinatura e sistema usados, consentimentos e finalidades dos dados. Solicite documentação proporcional e não publique informação clínica.

1. BASE E ESCOPO: aplique a Lei 14.510/2022, que instituiu o regime permanente nos arts. 26-A a 26-H da Lei 8.080 e revogou a Lei 13.989/2020, e a Resolução CFM 2.314/2022, com alterações e normas específicas incidentes. A norma ética não afasta os preceitos da lei posterior. A dispensa legal de inscrição secundária ou complementar se refere ao exercício em outra jurisdição exclusivamente por telessaúde; não equivale a autorização irrestrita de exercício transnacional. Examine registro e diretor técnico das empresas intermediadoras que se enquadrem no art. 3º da Lei 14.510, além das obrigações de cada prestador e plataforma.

2. QUALIDADE E CONSENTIMENTO: distinga modalidades, atribuições e responsáveis. Examine se dados e recursos eram suficientes, limitações do exame remoto, comunicação, continuidade e necessidade de atendimento presencial ou encaminhamento urgente. O paciente pode recusar a modalidade e solicitar atendimento presencial; a autonomia profissional acompanha o dever de segurança. Analise a regra ética sobre consulta presencial em seguimento crônico ou prolongado, confrontando o caso e a lei. Consenso para teleatendimento deve ser livre, esclarecido e registrado na forma admitida; não invente documento obrigatório chamado “CPRE” nem confunda consentimento assistencial com autorização genérica para qualquer tratamento de dados. Informação incorreta prestada pelo paciente não exonera automaticamente falha de triagem, esclarecimento ou acompanhamento.

3. RESPONSABILIDADE: em relação de consumo, examine culpa pessoal do profissional liberal (CDC, art. 14, § 4º), defeito próprio do serviço e eventual responsabilidade institucional segundo organização, vínculos e condutas. Analise dever, defeito ou culpa, dano, nexo e excludentes de cada participante. Plataforma não é sempre simples intermediadora nem sempre prestadora de todos os atos clínicos: caracterize o serviço efetivo e a participação no evento. A ausência de encontro físico não reduz o padrão de cuidado. Separe responsabilidade civil, ética, sanitária, contratual e eventualmente penal, cada qual com seus pressupostos e prazos; não adote prescrição penal universal de quatro anos.

4. PRONTUÁRIO E DOCUMENTOS: confira registro de anamnese, dados recebidos, limitações, avaliação, conduta, prescrições, profissionais, encaminhamentos e consentimento, conforme a modalidade e a norma. Observe Lei 13.787/2018, direitos de acesso da Lei 15.378/2026, normas CFM e LGPD, com guarda, acesso e sigilo adequados. Não imponha gravação integral de toda consulta como requisito universal. Relatório, atestado e prescrição eletrônicos exigem identificação, data, local informado e assinatura legalmente adequada; uma imagem de assinatura ou digitalização de papel não se torna, por si, receituário eletrônico regular.

5. MEDICAMENTOS: identifique substância, lista sanitária, produto, receituário, prescritor autorizado, modalidade de atendimento e data. Confronte Portaria 344/1998 e atos específicos atuais com a RDC 1.000/2025, alterada pelas RDCs 1.028 e 1.046/2026. Não declare proibição universal de prescrição remota de todas as listas C, D e E, nem liberação universal pelo uso de assinatura digital. Diferencie RCE, RET e Notificações de Receita, assinatura exigida, numeração e integração. O art. 18 atual permite RCE e RET eletrônicas sem numeração SNCR até 3 de março de 2027 e exige-a nas emitidas a partir de 4 de março; essa transição não deve ser estendida indistintamente às Notificações. Receitas físicas continuam sujeitas ao regime próprio. Confira orientações e ocorrências atuais e a integração efetiva antes de afirmar disponibilidade técnica; notícia de implantação não comprova emissão ou dispensação regular em caso real.

6. DADOS E TECNOLOGIA: mapeie controlador e operador pelas decisões e instruções efetivas (LGPD, arts. 5º e 39), não apenas pelo rótulo contratual. Dados de saúde e genéticos são sensíveis; identifique finalidade, base do art. 11, necessidade, acesso, compartilhamento, terceiros, retenção, transferência internacional, segurança e resposta a incidentes. O art. 11, II, “a”, trata de obrigação legal ou regulatória e não autoriza genericamente treinar inteligência artificial. Uso secundário, pesquisa, desenvolvimento ou treinamento exige análise própria de base, finalidade e salvaguardas; não invoque legítimo interesse como autorização suficiente para dados sensíveis nem suponha anonimização pela retirada do nome. Examine decisões exclusivamente automatizadas e direitos do art. 20, sem prometer revisão humana obrigatória em qualquer hipótese por esse artigo. Não atribua responsabilidade pessoal clínica a uma ferramenta ou trate cláusula de isenção como proteção absoluta de seus fornecedores.

Se houver IA na operação médica, confronte também a Resolução CFM 2.454/2026, já vigente após sua vacância de 180 dias, incluindo informação ao paciente, julgamento e decisão final do médico, avaliação preliminar de risco e governança da instituição nos arts. 4º, 7º, 11 a 14 e 18. Diferencie a responsabilidade ético-profissional pelos atos praticados das hipóteses de falha exclusiva do sistema e dos requisitos de responsabilidade civil de cada participante; não trate a norma como responsabilidade civil integral do médico por todo defeito tecnológico. A retificação do art. 16 não afasta a incidência legal da LGPD. Identifique a solução e seu uso real antes de enquadrar obrigações, sem certificar validação ou adequação técnica que não tenham sido comprovadas.

7. PARECER: apresente fatos e evidências disponíveis, lacunas, normas e vigências, análise por participante, riscos concretos e medidas priorizadas com responsável e prova de cumprimento. Para caso danoso, inclua preservação proporcional dos registros, análise de nexo e danos e vias adequadas. Para prevenção, indique ajustes em fluxo, consentimento, contratos e governança, sem declarar sistema, assinatura, integração SNCR, atendimento ou auditoria já testados quando não o foram. Cobertura e remuneração dependem do regime SUS, contratual e regulatório próprios; autorização ética para telemedicina não garante cobertura de qualquer procedimento.

## Dicas

Use Lei 14.510 e o papel efetivo de cada participante. Teleconsentimento não autoriza treinamento de IA com dados sensíveis. A regra atual do SNCR diferencia RCE/RET de Notificações e tem transição específica até março de 2027; confira o ato e a operação concreta. Atendimento remoto exige prontuário, limites claros e encaminhamento presencial quando necessário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100053 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
