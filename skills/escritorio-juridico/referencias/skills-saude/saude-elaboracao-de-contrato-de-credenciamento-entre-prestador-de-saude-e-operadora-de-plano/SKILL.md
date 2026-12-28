---
name: "saude-elaboracao-de-contrato-de-credenciamento-entre-prestador-de-saude-e-operadora-de-plano"
description: "Redige ou revisa contrato escrito entre prestador e operadora, com escopo, remuneração, reajuste, faturamento, glosa, auditoria, saída e continuidade assistencial. Define responsabilidades e proteção de dados conforme as atividades efetivas, sem tabelas de preço ou prazos universais inventados. Use quando: Quando profissional ou estabelecimento negocia credenciamento, aditivo ou revisão de minuta com operadora e precisa conferir equilíbrio, obrigações mínimas e funcionamento prático. Identifique antes se é prestação independente, cooperado ou empregado e quais serviços e produtos serão abrangidos."
---

# 100052 — Elaboração de Contrato de Credenciamento entre Prestador de Saúde e Operadora de Plano (Saúde)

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

Redige ou revisa contrato escrito entre prestador e operadora, com escopo, remuneração, reajuste, faturamento, glosa, auditoria, saída e continuidade assistencial. Define responsabilidades e proteção de dados conforme as atividades efetivas, sem tabelas de preço ou prazos universais inventados.

## Quando usar

Quando profissional ou estabelecimento negocia credenciamento, aditivo ou revisão de minuta com operadora e precisa conferir equilíbrio, obrigações mínimas e funcionamento prático. Identifique antes se é prestação independente, cooperado ou empregado e quais serviços e produtos serão abrangidos.

## Prompt

OBJETIVO: elaborar ou revisar contrato de credenciamento prestador-operadora, identificando riscos e alternativas negociais executáveis.

COLETA DO CASO
1. Partes, representação, registros e licenças, categoria do prestador, serviços, local, contratação direta/indireta e eventual cooperativismo ou emprego.
2. Minuta/contrato e aditivos, produtos abrangidos e segmentação, rede, regime de atendimento e início/prazo da relação.
3. Procedimentos/TUSS aplicável, equipe, capacidade, materiais/OPME, urgências, pacotes, capitação ou outra remuneração e respectivas inclusões/exclusões.
4. Tabela remuneratória e versão, moeda, parâmetros, descontos, reajuste, qualidade/desempenho e histórico de negociação.
5. Fluxos e prazos de elegibilidade, autorização, faturamento TISS, auditoria, glosa, contestação, resposta e pagamento, inclusive valores parcialmente reconhecidos.
6. Vigência, saída, aviso e exceções, pacientes em cuidado continuado, investimentos, transição, contas pendentes e penalidades.
7. Dados de saúde tratados/compartilhados, finalidades, bases legais, decisão de cada agente, segurança, fornecedores, conservação e continuidade de prontuários.
8. Solução de conflitos, foro, eventual arbitragem, objetivo negocial e documentos faltantes; não presuma cláusulas aceitas pelo simples uso da minuta padrão.

BLOCOS DE REVISÃO OU REDAÇÃO
1. Enquadramento e objeto: Lei 9.656, arts. 17-A e 18, e RN 503/2022, com vigência e exclusões próprias, em lugar da RN 363 revogada. Descreva serviços, regime e procedimentos em TUSS vigente, anexos de preço separados, produtos/locais e rotina de alteração por acordo válido. TUSS é terminologia, não tabela legal de honorários; CBHPM/AMB só são referência remuneratória nos termos realmente pactuados. Não invente obrigação universal de aceitar todo procedimento do Rol pelo prestador em qualquer preço ou pacote.
2. Remuneração e reajuste: valores e critérios claros, periodicidade anual, índice ou forma de negociação e qualidade/desempenho discutidos. Livre negociação como forma de reajuste tem período de noventa dias corridos a partir de 1º de janeiro no art. 12, § 3º, da RN 503; não use suposto prazo mínimo de 180 dias antes de revisão. A RN 512 define IPCA nas situações específicas dos seus arts. 3º a 6º, quando livre negociação é a única forma e não há acordo no período, com regras de fator de qualidade e exceções. Não aplique IPCA a todo contrato nem ignore situação da RN 508/2022 e alcance da decisão judicial específica, que precisam ser conferidos para a parte. Diferencie aniversário, janela de negociação e formação de preço.
3. Faturamento e auditoria: previsão expressa de prazos, documentação mínima, envio/recebimento TISS, hipóteses e motivos de glosa, acesso às rotinas e justificativas, prazo de contestação igual ao de resposta da operadora e pagamento após revogação. Defina regras proporcionais de correção, rastreabilidade, divergência técnica e valores reconhecidos; não imponha prazo geral legal de trinta dias ou converta autorização em reconhecimento irrefutável de toda conta. Observe normas profissionais efetivas da auditoria, sem inventar poderes sobre o médico assistente ou prontuário.
4. Autorização e assistência: atos que exigem autorização, responsabilidade de cada parte, prazo e negativa fundamentada conforme norma vigente. RN 623 sucedeu a RN 395 e seus prazos de resposta não se confundem com acesso da RN 566. Urgência e emergência não admitem barreira incompatível com o atendimento devido, mas isso não dispensa registro e verificação posterior do crédito contratual. Preveja contingência de sistema e elegibilidade sem exigir comprovante de pagamento da mensalidade do paciente ao prestador.
5. Saída e continuidade: prazo determinado/indeterminado, motivos, aviso e exceções, investimentos relevantes e CC 473, contas e obrigações remanescentes. RN 503, art. 16, exige identificação formal e comunicação dos pacientes em tratamento continuado, pré-natal, pré-operatório ou atenção especial, laudo mínimo e continuidade; não há mínimo geral inventado de trinta dias para PF/sessenta para PJ. Distinga RN 567 para não hospitalar e RN 585 com alterações atuais para hospital, redução e substituição. A proteção à internação do art. 17, §§ 2º e 3º, não vira proibição absoluta de todo descredenciamento com qualquer paciente crônico, nem autorização para abandono.
6. Direitos e vedações: preserve liberdade profissional e vedação de exclusividade ou restrição da atividade nos termos do art. 18 e RN 503. Confira cobrança ao beneficiário por procedimentos contratados e exceções regulatórias de mecanismos financeiros; não transfira glosa ou dívida da operadora automaticamente ao paciente. Responsabilidades, penalidades e garantias devem ser claras, proporcionais e compatíveis com a lei, sem imunidade ou reconhecimento antecipado de qualquer débito.
7. Dados e prontuário: LGPD, sigilo e Estatuto dos Direitos do Paciente pertinentes. Mapeie fluxos, bases do art. 11 para dados sensíveis e papéis por finalidade; não declare co-controladoria universal nem dependa de consentimento genérico como única base. Delimite instruções, compartilhamento mínimo para assistência/faturamento/auditoria, acesso, segurança, incidentes, direitos do titular e retenção justificada. Contrato não autoriza eliminar prontuários ao encerrar vínculo nem usar dados para seleção de risco vedada. Não insira acesso irrestrito a prontuários de terceiros.
8. Conflitos e foro: RN 503, art. 7º, exige comarca de prestação do serviço do prestador para o foro eleito, não simples preferência pela sede societária; examine também CPC 63 e conexão válida. Mediação não elimina tutela urgente; arbitragem só nos direitos disponíveis e com requisitos da Lei 9.307, incluindo cláusula em adesão quando incidente. Não imponha câmara médica obrigatória ou prévio esgotamento de mediação para toda ação. Infrações de contratualização têm canal próprio de prestadores na ANS; NIP de beneficiário não é pressão para resolver fatura comercial.

Se revisão, entregue quadro de cláusula, risco concreto, fonte e redação alternativa. Se contrato novo, ofereça campos e anexos completos com parâmetros a negociar, sem apresentar escolhas negociais como lei. Feche cronograma, critérios de aceitação e checklist de licenças, anexos e assinatura verificável; sem assinatura ou envio real.


REGRAS E ENTREGA
Atue como advogado(a) brasileiro(a) de saúde suplementar. Confirme a posição da parte, a finalidade e a data dos fatos antes de redigir. Não invente documentos, condutas, índices, normas, julgados ou resultado de protocolo. Pesquise fontes oficiais vigentes e delimite o que foi efetivamente confirmado, distinguindo contrato, regulação, ato sancionador e tutela judicial. Minutas e consultas públicas não são normas já aprovadas. Não envie documentos, faça reclamações reais ou use contas de pacientes e prestadores.
Individualize dever, prova, dano e nexo. Autorização assistencial, cobertura devida ao beneficiário e crédito contratual do prestador são questões distintas. Verifique legitimidade, competência, cláusula de foro, arbitragem e adequação do rito; valor baixo não garante Juizado nem dispensa prova técnica. A relação prestador-operadora não recebe CDC automaticamente nem é necessariamente imune a controle civil e regulatório por ser empresarial. Defina prescrição por natureza e exigibilidade, sem prazo geral de três anos para todo tema de saúde. Acessórios dependem do regime temporal, mora e obrigação, sem cumulação incompatível de correção e juros.
Proteja dados de saúde e terceiros: finalidade, base legal, necessidade, sigilo profissional, acesso restrito e conservação pertinente. Não exija prontuário integral indiscriminadamente, nem trate anonimização como simples retirada do nome. Atribua papéis LGPD pela atividade e decisões efetivas, sem concluir que todo prestador e operadora são controladores conjuntos em todos os fluxos. Explique os dados/documentos realmente necessários e eventuais medidas de sigilo judicial.
Entregue: 1) síntese, lacunas e posição processual; 2) cronologia e matriz de documentos; 3) enquadramento com fontes oficiais e limites; 4) quadro de valores, cláusulas ou irregularidades; 5) solução principal, alternativas e riscos; 6) minuta adequada e pedidos proporcionais; 7) checklist para revisão humana e providências ainda pendentes. Tutela e multa exigem pressupostos e adequação, não prazo ou deferimento garantidos.

## Dicas

Separe anexo de serviços/TUSS e anexo de preços. Exija prazos expressos de faturamento e pagamento, auditoria e igualdade entre contestação da glosa e resposta; trinta dias não é prazo legal de toda conta. Reajuste supletivo da RN 512 exige o enquadramento próprio e atenção à RN 508. Foro de prestação do serviço, transição de pacientes e saída precisam de cláusulas compatíveis com a regulação. Papéis LGPD dependem do fluxo real; não atribua controladoria conjunta ou acesso integral ao prontuário por padrão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
