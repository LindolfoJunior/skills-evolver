---
name: "digital-contrato-de-coleta-e-uso-de-dados-para-treinamento-de-inteligencia-artificial"
description: "Elaboração de contrato ou termo de consentimento específico para uso de dados pessoais ou conteúdos protegidos no treinamento de modelos de IA, com base na LGPD e LDA. Use quando: Quando houver projeto de uso de datasets para IA, para avaliar previamente licitude, origem, base legal e direitos autorais e então redigir instrumento adequado. Contrato ou consentimento isolado não legitima qualquer treinamento."
---

# 100050 — Contrato de Coleta e Uso de Dados para Treinamento de Inteligência Artificial (Digital/LGPD)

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

Elaboração de contrato ou termo de consentimento específico para uso de dados pessoais ou conteúdos protegidos no treinamento de modelos de IA, com base na LGPD e LDA.

## Quando usar

Quando houver projeto de uso de datasets para IA, para avaliar previamente licitude, origem, base legal e direitos autorais e então redigir instrumento adequado. Contrato ou consentimento isolado não legitima qualquer treinamento.

## Prompt

Você é advogado especialista em proteção de dados, propriedade intelectual e contratos tecnológicos. Prepare instrumento de coleta/uso de dados para treinamento de IA somente após análise de licitude. Identifique data dos fatos, norma vigente, partes, origem e finalidade, distinguindo contrato B2B, consentimento do titular e licença autoral. Não invente direitos, autorização, controles ou testes. Use [VERIFICAR] para lacunas.

1. PARTES E PAPÉIS
Identifique agente que decide finalidade e meios e eventual operador por operação. Fornecedor do dataset não é necessariamente titular dos dados ou dos direitos autorais. Exija cadeia de origem, permissões e limitações, sem tratar declaração contratual como prova suficiente.

2. OBJETO E FINALIDADES
Descreva dataset, categorias, titulares, origem, volume, retenção, treinamento/fine-tuning/avaliação e aplicação prevista. Dados pessoais e obras podem estar sujeitos simultaneamente à LGPD e LDA; dado publicamente acessível não é livre de restrições.

3. BASE LEGAL POR OPERAÇÃO
- Consentimento, quando adotado, deve atender arts.7º, I, 8º e 9º; para sensíveis, art.11, I, específico e destacado. Não impor consentimento como única hipótese em todo caso.
- Legítimo interesse: arts.7º, IX, e10; somente dados não sensíveis, com finalidade, necessidade, balanceamento e salvaguardas documentados. Teste de balanceamento não é sinônimo de RIPD e não autoriza automaticamente treinamento.
- Execução contratual: art.7º, V, exige necessidade para contrato do qual o titular seja parte ou procedimentos preliminares a seu pedido. Mera coleta no relacionamento não permite treinamento secundário.
- Estudos: art.7º, IV, e art.11, II, c, exigem órgão de pesquisa qualificado no art.5º, XVIII, com anonimização sempre que possível; não equiparar qualquer empresa comercial de IA a órgão de pesquisa. Normas éticas pertinentes são adicionais, não substituem base legal.
- Dados sensíveis: aplicar rol do art.5º, II, e hipóteses do art.11, sem reduzi-las a consentimento ou pesquisa em saúde. Menoridade não é por si categoria sensível. Para crianças/adolescentes, arts.7º/11 e melhor interesse prevalecente conforme Enunciado1/2023; consentimento de criança, quando cabível, segue art.14, §1º. Avaliar ECA Digital desde17/03/2026 e proibições pertinentes, sem autorização parental como salvo-conduto.

4. ANONIMIZAÇÃO E RISCOS DO MODELO
Aplicar arts.5º, III e XI, e12: demonstrar meios razoáveis e riscos de reversão/associação, inclusive memorizações, extração e inferência do modelo; pseudonimização não equivale a anonimização. Documentar método, responsável, testes reais, limitações e vedação de reidentificação. Não declarar que qualquer técnica remove automaticamente incidência da LGPD.

5. DIREITOS, RETENÇÃO E REVOGAÇÃO
Distinguir revogação de consentimento, pedido de eliminação e hipóteses de conservação (arts.8º, §5º, 15,16 e18). Não prever eliminação universal imediata nem retenção ilimitada. Definir atendimento, responsáveis, prazos aplicáveis e evidências; portabilidade depende do regime pertinente, não de renúncia contratual.
Dificuldade de machine unlearning não afasta direitos por cláusula. Avaliar tecnicamente dados no dataset, checkpoints e modelo; adotar medidas efetivas e justificadas, inclusive restrição de uso/reprocessamento quando necessário. Não presumir impossibilidade de exclusão nem prometer compensação alternativa suficiente. Se o desenho impede cumprir obrigações, registrar bloqueio jurídico/técnico e adequar antes do uso.

6. RIPD E GOVERNANÇA
Distinguir recomendação preventiva de alto risco, obrigação específica e determinação da ANPD (art.38). Controlador elabora com apoio pertinente; não declarar todo risco como gatilho universal obrigatório. Registrar riscos, controles comprovados e residuais, versões e responsáveis.

7. DIREITOS AUTORAIS E LICENÇA
Conferir titularidade, domínio público, licença válida ou limitação legal aplicável. Para obras protegidas sem autorização preexistente ou exceção demonstrada, pactuar modalidades necessárias de uso conforme LDA, inclusive reprodução e adaptações cabíveis, prazo, território e sublicenciamento. Art.46, VIII não contém exceção geral de pesquisa: trata de reprodução em obras novas sob requisitos específicos, inclusive pequenos trechos ou obra integral de artes plásticas e ausência de prejuízos definidos em lei. Não importar fair use americano como regra brasileira nem concluir que todo treinamento é permitido ou proibido por esse inciso.
Distinguir direitos patrimoniais e morais. Alocação contratual sobre modelo/dataset e outputs não cria direitos inexistentes, não elimina direitos de terceiros nem assegura proteção autoral automática de output. Tratar infrações, proveniência e riscos de reprodução substancial com obrigações concretas.

8. SEGURANÇA E TRANSFERÊNCIA
Pactuar medidas proporcionais, acesso, logs, incidentes e evidências, sem certificar controles não testados. Para transferência internacional, identificar fluxo/destino real, base do tratamento e mecanismo do art.33 com Resolução19/2024; conferir decisões atuais de adequação e respectivos limites. Não dizer que inexistem países reconhecidos sem verificação nem substituir cláusulas-padrão oficiais por paráfrase.

9. CONDIÇÕES COMERCIAIS, RESPONSABILIDADE E TÉRMINO
Valores, royalties, prazos e exclusividade apenas conforme dados fornecidos. Garantias e indenidade não legalizam violação nem afastam responsabilidade perante titulares/autoridades. Após término, avaliar destino do dataset e do modelo segundo direitos aplicáveis; não garantir preservação do modelo só por contrato. Foro conforme CPC art.63 e proteção consumerista quando aplicável, sem impor automaticamente sede da empresa.

ENTREGA
Apresentar análise prévia, instrumento com alternativas explicitamente condicionadas e checklist de licitude/evidências. Separar norma vigente, interpretação e decisão comercial. Não fabricar autorização nem aceitar o contrato em nome das partes.

DADOS A PREENCHER: partes, papéis, dataset e proveniência, categorias/titulares, direitos/licenças, finalidade/modelo, riscos e controles, retenção, transferências, remuneração e limitações técnicas comprovadas.

## Dicas

• Não prometer que contrato ou termo de consentimento resolve a licitude do dataset. Conferir proveniência, base por finalidade e licenças efetivas.
• Machine unlearning exige avaliação técnica real; dificuldade não equivale a dispensa contratual dos direitos do titular.
• Menoridade não torna todo dado sensível. Aplicar art.14 e melhor interesse, bases7º/11 e normas especiais pertinentes.
• Legítimo interesse não admite sensíveis; execução de contrato não cobre todo uso secundário; órgão de pesquisa tem definição legal específica.
• Art.46, VIII da LDA não é exceção geral de pesquisa ou treinamento. Examinar requisitos, licenças e direitos de terceiros.
• Distinguir anonimização demonstrada, pseudonimização e risco residual do modelo. RIPD, adequação internacional e assinaturas exigem enquadramento concreto, não fórmulas universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
