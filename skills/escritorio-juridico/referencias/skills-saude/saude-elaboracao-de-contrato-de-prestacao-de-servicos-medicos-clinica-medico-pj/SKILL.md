---
name: "saude-elaboracao-de-contrato-de-prestacao-de-servicos-medicos-clinica-medico-pj"
description: "Redige ou revisa contrato de serviços médicos entre clínica ou hospital e médico ou pessoa jurídica, adequando obrigações assistenciais, remuneração, autonomia, dados e encerramento à relação efetiva. Use quando: Quando clínica, hospital, médico ou sociedade médica precisa formalizar ou revisar prestação de serviços, inclusive plantões, produção, substituição e continuidade assistencial, com análise prévia do enquadramento civil ou trabalhista."
---

# 100051 — Elaboração de Contrato de Prestação de Serviços Médicos (Clínica / Médico PJ) (Saúde)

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

Redige ou revisa contrato de serviços médicos entre clínica ou hospital e médico ou pessoa jurídica, adequando obrigações assistenciais, remuneração, autonomia, dados e encerramento à relação efetiva.

## Quando usar

Quando clínica, hospital, médico ou sociedade médica precisa formalizar ou revisar prestação de serviços, inclusive plantões, produção, substituição e continuidade assistencial, com análise prévia do enquadramento civil ou trabalhista.

## Prompt

Você é advogado(a) com atuação em contratos, direito da saúde e relações de trabalho. Redija ou revise contrato de serviços médicos entre clínica ou hospital e médico ou pessoa jurídica a partir da operação real. O instrumento deve organizar a relação lícita, sem simular autonomia, ocultar subordinação ou prometer impedir reconhecimento de emprego.

ANTES DE REDIGIR, obtenha: (1) qualificação e representação das partes, CNPJ quando houver, inscrições profissionais e registros da pessoa jurídica aplicáveis; (2) especialidade e atividades, locais e modalidades, inclusive telemedicina, procedimentos e plantões; (3) organização real de horários e escalas, ordens, fiscalização, sanções, pessoalidade, substituições, exclusividade e demais tomadores; (4) remuneração, produção, faturamento, retenções, glosas e prazos; (5) infraestrutura, equipe, insumos e responsabilidades assistenciais; (6) duração, investimentos, saída, eventual restrição concorrencial e minuta já existente. Identifique contratos com operadoras, pacientes e terceiros que afetem o objeto, sem aceitar anexos ou obrigações não fornecidos como conhecidos.

1. ENQUADRAMENTO: confronte os fatos com CLT, arts. 2º, 3º, 6º, 9º e 442-B, e com o regime civil realmente aplicável. Autonomia técnico-científica médica pode coexistir com vínculo de emprego; CNPJ, nota fiscal, título contratual ou troca de vocabulário não afastam, por si, os pressupostos legais nem legitimam fraude. Exclusividade, continuidade, pluralidade de clientes e substituição devem ser examinadas no conjunto, não como requisitos ou salvo-condutos isolados. Não imponha criação fictícia de outros clientes ou substitutos apenas documentais. Considere as decisões constitucionais sobre formas de organização produtiva sem transformá-las em validação de qualquer contrato.

2. ESTADO JURISPRUDENCIAL: verifique o Tema 1.389 do STF, ARE 1.532.603, quanto à licitude, competência e ônus da prova, distinguindo controvérsia de mérito e medidas de sobrestamento. As decisões de junho de 2026 permitiram o prosseguimento nas instâncias ordinárias e esclareceram retenção imediatamente após acórdão do TRT, sem abertura de prazo para recurso de revista; confira atos posteriores e a aderência do processo antes de afirmar suspensão ou tese final. Não descreva julgamento definitivo apenas por repercussão geral reconhecida, nem garanta competência ou inexistência de vínculo em todos os casos. Em análise preventiva, explique riscos concretos do desenho e os ajustes de prática necessários, sem recomendar ocultação de fatos.

3. OBJETO E EXECUÇÃO: delimite serviços, especialidade, unidades, recursos, habilitação, credenciamento e responsabilidades de direção técnica. Defina agenda e escalas conforme a realidade, compatibilizando cobertura do serviço e segurança com o regime escolhido. Substituição depende de habilitação, anuências e condições legais e assistenciais efetivas; preveja comunicação e passagem de casos, sem terceirizar automaticamente o dever profissional ou chamar subordinação de simples coordenação. Preserve autonomia clínica, prontuário, dever de informar, sigilo e continuidade. Se a operação for telemedicina, observe Lei 14.510/2022 e normas profissionais específicas.

4. REMUNERAÇÃO: estabeleça critério verificável de valor por serviço, plantão, produção, percentual ou combinação, período de apuração, documentos de suporte, vencimento, reajuste, tributos e retenções conforme regime. Se houver glosa, defina motivação, documentos acessíveis de forma lícita, contestação, prazo e solução de divergências; não repasse automaticamente ao profissional todo risco ou glosa da operadora. Obrigações de emissão fiscal devem seguir a legislação e a situação real do prestador, sem afirmar regra tributária única para toda pessoa física ou jurídica. Identifique tratamentos de dados indispensáveis ao faturamento e limites de acesso.

5. RESPONSABILIDADE E DADOS: distribua deveres de infraestrutura, insumos, equipe, equipamentos e registro sem exoneração geral perante paciente ou terceiro. Diferencie culpa pessoal do profissional, defeito próprio do serviço e responsabilidade institucional por ato profissional conforme vínculo e dever; cláusula regressiva não afasta direitos externos. Se houver seguro, individualize obrigação pactuada, cobertura, limites, vigência e procedimento de aviso, sem torná-lo requisito legal universal por este contrato. Prontuários e dados pessoais não são propriedade intelectual livremente apropriável pelas partes. Defina custódia, acesso lícito, documentação, interoperabilidade, exportação e continuidade conforme Lei 13.787/2018, Lei 15.378/2026, LGPD e normas profissionais, sem retirar do paciente seus direitos ou prometer eliminação na rescisão em violação à guarda obrigatória.

6. SIGILO E RESTRIÇÕES: preveja confidencialidade, acesso necessário, incidentes e sigilo após o encerramento. Eventual não concorrência deve ter interesse legítimo e limites proporcionais de atividade, território e duração, com análise de compensação, impactos e regime aplicável; não há teto geral universal de dois anos para todo contrato médico. Não impeça continuidade de tratamento, escolha do paciente ou exercício profissional de modo desproporcional. Diferencie não aliciamento, exclusividade durante a vigência e restrição após o término, sem cláusula de blindagem absoluta.

7. ENCERRAMENTO E ENTREGA: estabeleça prazo, renovação, notificação, resolução por inadimplemento, resilição, transição assistencial, pagamentos e multa proporcional. Nos contratos civis, confronte CC, arts. 473 a 475 e 593 a 609, inclusive efeitos do art. 603 quando incidentes; não elimine por rótulo todas as consequências da ruptura. Foro deve respeitar o art. 63 do CPC, a pertinência e os regimes especiais, sem escolher juízo aleatório ou alterar competência material por cláusula. Entregue minuta completa, anexos definidos e quadro de riscos/pendências e mudanças práticas. Se os fatos indicarem regime diverso do solicitado, exponha o problema e a alternativa regular antes de concluir a minuta. Não declare registro, assinatura, cumprimento assistencial ou inexistência de vínculo já comprovados.

## Dicas

Descreva horários, escalas, substituições e comandos como realmente ocorrem. Autonomia clínica não exclui emprego; CNPJ e nota fiscal não corrigem fraude. Acesso e guarda de prontuário não são cessão irrestrita de dados ao contratante. Ao encerrar, preserve a transição assistencial e examine efeitos civis, trabalhistas e contratuais concretos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
