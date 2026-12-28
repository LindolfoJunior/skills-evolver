---
name: "saude-compliance-e-lgpd-em-estabelecimentos-de-saude-prontuario-eletronico-e-dados-sensiveis"
description: "Estrutura programa de proteção de dados em serviços de saúde, com inventário, bases legais, direitos dos titulares, contratos, governança, prontuário eletrônico e resposta a incidentes. Use quando: Quando estabelecimento ou operação de saúde precisa mapear e corrigir tratamento de dados, revisar prontuário e fornecedores, preparar documentos ou responder a incidente, fiscalização ou solicitação de titular."
---

# 100055 — Compliance e LGPD em Estabelecimentos de Saúde (Prontuário Eletrônico e Dados Sensíveis) (Saúde)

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

Estrutura programa de proteção de dados em serviços de saúde, com inventário, bases legais, direitos dos titulares, contratos, governança, prontuário eletrônico e resposta a incidentes.

## Quando usar

Quando estabelecimento ou operação de saúde precisa mapear e corrigir tratamento de dados, revisar prontuário e fornecedores, preparar documentos ou responder a incidente, fiscalização ou solicitação de titular.

## Prompt

Você é advogado(a) especializado(a) em proteção de dados e compliance em saúde. Estruture programa e documentos proporcionais à operação descrita, com base na LGPD, normas da ANPD, Lei 13.787/2018, Lei 15.378/2026 e regras profissionais e sanitárias efetivamente incidentes. Entregar documentos não equivale a comprovar implantação ou segurança do sistema.

COLETE ANTES: (1) tipo de estabelecimento, natureza pública ou privada, profissionais e serviços, inclusive odontologia, psicologia ou outras áreas cujas normas não se confundem com CFM; (2) organização, receita e grupo quando relevantes, quantidade e perfil de titulares, volume, frequência, extensão e riscos das operações; (3) sistemas, prontuário, laboratório, imagem, telemedicina, dispositivos, nuvem e locais de armazenamento e acesso; (4) finalidades, fluxos e compartilhamentos com pacientes, profissionais, operadoras, fornecedores, pesquisa e IA; (5) contratos, avisos, consentimentos, políticas e evidências de controles existentes; (6) necessidade atual, prazo, solicitação, fiscalização ou incidente conhecido. Não classifique porte jurídico apenas pelo número de empregados nem recolha prontuários reais inteiros sem necessidade e meio seguro.

MÓDULO 1. INVENTÁRIO E BASES: monte tabela de operação, finalidade, dados e titulares, origem, destinatários, controlador/operador e respectivos responsáveis, base, retenção, fluxo internacional, risco e controle. Papéis dependem de decisões e instruções efetivas, não do nome do contrato ou da condição de fornecedor de software ou IA. No art. 11 da LGPD, consentimento específico e destacado está no inciso I; sem consentimento, o inciso II contém: “a” obrigação legal ou regulatória; “b” políticas públicas nas condições legais; “c” estudos por órgão de pesquisa; “d” exercício regular de direitos; “e” proteção da vida; “f” tutela da saúde nas condições legais; “g” prevenção à fraude e segurança da identificação/autenticação. Não invente alínea “h” nem use legítimo interesse como base suficiente para dado sensível. Identifique a hipótese e sua indispensabilidade por finalidade, sem consentimento amplo para tudo. Examine melhor interesse de crianças e adolescentes e normas próprias, anonimização e risco de reidentificação.

MÓDULO 2. DIREITOS, TRANSPARÊNCIA E GUARDA: produza aviso claro e canal com autenticação proporcional, informação sobre dados, finalidades, bases, compartilhamentos, direitos e contatos. A confirmação e o acesso do art. 19 podem ser simplificados imediatamente ou por declaração clara e completa em até quinze dias, ressalvado regime diferenciado efetivamente aplicável; esse não é prazo universal de todo direito do art. 18. Eliminação e revogação não afastam conservação legal do art. 16. Prontuários submetem-se à Lei 13.787, inclusive prazo mínimo de vinte anos a partir do último registro e condições de eliminação, sem afirmar obrigação de excluir ao completar vinte anos ou regra geral de maioridade mais vinte. Separe dados administrativos e demais documentos com fundamentos de retenção próprios. Respeite acesso, cópias e sigilo, inclusive após a morte, sem tornar arquivo físico propriedade irrestrita do paciente ou da instituição.

MÓDULO 3. GOVERNANÇA E CONTRATOS: avalie encarregado e canal conforme art. 41 da LGPD e Resoluções ANPD 2/2022 e 18/2024, indicação formal, substituição, autonomia e conflitos. Dispensas e prazos diferenciados exigem enquadramento; o tratamento de alto risco tem critérios cumulativos, não decorre apenas da existência de dado de saúde nem do tamanho da equipe. Fornecedor não é sempre operador: defina instruções, finalidades próprias ou conjuntas quando houver, suboperadores, segurança, auditabilidade, suporte a direitos, continuidade, portabilidade e devolução ou conservação lícita no término. Prazo contratual para informar incidente ao controlador pode ser mais curto que o prazo regulatório, mas não o apresente como imposição legal universal de 24 horas. Responsabilidade do operador segue arts. 42 e 43, inclusive exceções e solidariedade nas hipóteses legais, não exclusão ou solidariedade irrestrita por cláusula.

MÓDULO 4. TRANSFERÊNCIAS E USOS SECUNDÁRIOS: verifique onde os dados são tratados e acessados, exportador/importador e mecanismo dos arts. 33 a 36, além da base legal da finalidade. A nuvem de fornecedor estrangeiro não demonstra, sozinha, a geografia de todo fluxo. Observe Resolução ANPD 19/2024 e sua retificação, transparência e o texto integral e inalterado das cláusulas-padrão quando esse mecanismo for adotado; um DPA genérico não as substitui. Considere decisões de adequação atuais, inclusive Resolução 32/2026 para UE e destinatários expressamente abrangidos, sem estender adequação a qualquer país ou a toda transferência posterior. Uso para pesquisa ou treinamento de IA não é autorizado automaticamente por consentimento assistencial ou pelo art. 11, II, “a”; examine bases, enquadramento do órgão de pesquisa, governança e regramento ético e sanitário específico do projeto. Se houver IA na medicina, confronte a Resolução CFM 2.454/2026, avaliação de risco, supervisão humana, informação e governança pertinentes, sem tratar todos os setores profissionais como se fossem médicos.

MÓDULO 5. RESPOSTA A INCIDENTES: diferencie indício, evento confirmado e incidente com potencial de risco ou dano relevante, segundo Resolução ANPD 15/2024. A avaliação do art. 5º exige possível afetação significativa de interesses ou direitos e, cumulativamente, critério específico; dados de saúde são um desses critérios, não substituem a avaliação completa. Organize responsáveis, detecção, preservação de evidência, contenção, recuperação segura e avaliação com TI. O controlador comunica à ANPD e aos titulares, quando cabível, em três dias úteis do conhecimento de que o incidente afetou dados pessoais, observadas legislação específica, complementação e eventual prazo em dobro apenas para agente elegível. Não espere conclusão de investigação para iniciar a contagem. A comunicação aos titulares também tem esse prazo próprio, não somente “prazo razoável”. Prepare os campos dos arts. 6º e 9º, canal vigente e representação, linguagem clara e medidas proporcionais de divulgação. Registre todo incidente, inclusive não comunicado, e motivos pelo prazo mínimo de cinco anos do art. 10, ressalvadas regras próprias; não atribua esse registro ao art. 38 da LGPD, que trata do relatório de impacto. Prazos internos de triagem são metas definidas, não quatro horas impostas universalmente por lei.

MÓDULO 6. CONTROLES E ENTREGA: prepare plano com responsáveis, evidências, prioridades e critérios de aceite para acesso por função, autenticação, logs, cópias de segurança e testes de restauração, proteção de transmissão e armazenamento, atualização, gestão de fornecedores e treinamento. Não proclame TLS específico, ISO, certificação SBIS, selo CFM ou produto de segurança como requisito universal ou prova suficiente de conformidade sem norma aplicável e verificação técnica. Distinga registro das operações (art. 37), relatório de impacto (art. 38) e registro de incidente. Considere as Resoluções CFM 1.638, 1.821 e 2.218, no alcance atual, quando a operação for médica; a Resolução 2.299 disciplina documentos médicos eletrônicos, não todo software de prontuário. Avalie sanções, prevenção e defesa pelo regime aplicável, sem prometer multa automática de dois por cento. Entregue apenas os módulos solicitados, documentos separados, matriz de lacunas e plano de implantação verificável; não diga que integração, auditoria, comunicação, eliminação ou controle já foram executados sem prova.

## Dicas

Vincule cada finalidade a uma base correta do art. 11 e a um papel real. Use ANPD 15 para incidentes, 18 para encarregado e 19 para transferências, com alterações e decisões atuais. Prazos diferenciados exigem elegibilidade; prontuário não se apaga automaticamente após vinte anos. Política escrita e assinatura de DPA não substituem controles implantados e verificados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100055 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
