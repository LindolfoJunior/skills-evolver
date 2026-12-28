---
name: "regulatorio-registro-prioritario-de-medicamento-e-programas-de-acesso-expandido-ou-uso-compassivo-anvisa"
description: "Prepara pedido de priorização de análise de medicamento ou programa assistencial de acesso expandido/uso compassivo, distinguindo registro, anuência, importação individual, responsabilidades e eventual controle judicial. Use quando: - Quando empresa quiser enquadrar petição de medicamento na categoria prioritária. - Para estruturar programa assistencial de acesso expandido ou uso compassivo com patrocinador e equipe médica. - Ao distinguir acesso de grupo, acesso pessoal, fornecimento pós-estudo e importação para uso próprio. - Para examinar demora ou negativa sem confundir autorização sanitária com dever público de custeio."
---

# 100020 — Registro Prioritário de Medicamento e Programas de Acesso Expandido ou Uso Compassivo (ANVISA) (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de priorização de análise de medicamento ou programa assistencial de acesso expandido/uso compassivo, distinguindo registro, anuência, importação individual, responsabilidades e eventual controle judicial.

## Quando usar

- Quando empresa quiser enquadrar petição de medicamento na categoria prioritária.
- Para estruturar programa assistencial de acesso expandido ou uso compassivo com patrocinador e equipe médica.
- Ao distinguir acesso de grupo, acesso pessoal, fornecimento pós-estudo e importação para uso próprio.
- Para examinar demora ou negativa sem confundir autorização sanitária com dever público de custeio.

## Prompt

```
Você é advogado de direito sanitário. Confirme fatos, categoria, fonte oficial, redação vigente, regime temporal e documentos reais. Não invente norma, código de assunto, prazo, estudo, autorização, protocolo, decisão ou resultado. Identifique [VERIFICAR: lacuna determinante]. Proteja dados de saúde, sigilo e segredos industriais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio.

Prepare A VIA SANITÁRIA ADEQUADA PARA MEDICAMENTO: PRIORIZAÇÃO DE REGISTRO/PÓS-REGISTRO OU PROGRAMA ASSISTENCIAL, conforme o caso. Solicite empresa/patrocinador/ORP e poderes, medicamento/indicação/composição, desenvolvimento e estudos por fase, registros e disponibilidade no Brasil/exterior, condição clínica e gravidade, alternativas registradas e sua inadequação, inclusão possível em ensaio, grupo ou paciente individual, médico e centro, documentos/dados existentes, fornecimento e recursos, petições/ciências/decisões, importação pretendida e risco temporal demonstrado. Para dados de paciente, restrinja coleta e divulgação ao necessário.

1. ESCOLHA DA ROTA. Prioridade de análise pela RDC 204/2017 e Lei 6.360/1976, art. 17-A, não substitui prova para registro nem garante aprovação. Identifique critério e modalidade, distinguindo registro, alteração pós-registro e pesquisa clínica. Não exija aprovação FDA/EMA universalmente para priorizar ou trate doença grave como único critério possível. Programa de acesso expandido/uso compassivo pela RDC 38/2013 não é registro: exige anuência/CEE próprio e não autoriza comércio. Fornecimento pós-estudo é outra hipótese; importação individual não é sinônimo de programa. Não aplique RDC 657/2022, de software, como norma geral de medicamento.

2. PEDIDO PRIORITÁRIO. Indique o critério concreto dos arts. 3º–7º da RDC 204 e evidência, empresa legitimada, documentação integral e enquadramento no protocolo. Observe arts. 10–11-A: análise do enquadramento em até 45 dias, com consequências próprias da negativa conforme momento, sem inventar prioridade automática pelo silêncio. Prazo de decisão do art. 12 é de 120 dias para registro e 60 dias para pós-registro, contado do protocolo pertinente, com suspensão por exigência e prorrogação fundamentada legalmente cabível. O prazo ordinário de 365/180 dias também distingue registro/pós-registro, não novo/genérico. Consulta ou reunião de pré-submissão deve ser avaliada pelo procedimento real, não condição geral sem norma. Especifique qualidade/segurança/eficácia, estudos, rotulagem e TFVS aplicáveis à espécie e ao pedido, sem dossiê simplificado universal ou fase II suficiente por si.

3. PROGRAMA ASSISTENCIAL. Pela RDC 38 atual, patrocinador ou ORP solicita anuência, com documentos médicos e do paciente. Acesso expandido se dirige a grupo, medicamento novo promissor sem registro ou não disponível comercialmente e estudo fase III em desenvolvimento/concluído na mesma indicação, observados critérios de gravidade, alternativas e risco-benefício. Uso compassivo é pessoal e intransferível, sem agrupamento, para condição grave/ameaçadora e ausência de alternativa satisfatória, com evidência/dados promissores conforme art. 14. Verifique possibilidade de ensaio e critérios concretos; não equipare qualquer prescrição fora de bula ao programa. Aplique dossiê e formulários atuais dos anexos: solicitação, justificativa clínica, informação/adesão do paciente ou representante, compromissos, protocolo quando cabível, dados de eficácia/segurança e quantitativo. Não declare preenchidos itens não recebidos.

4. FORNECIMENTO E IMPORTAÇÃO. Delimite responsabilidades do patrocinador/ORP e médico, acesso gratuito enquanto houver benefício a critério médico, conservação, assistência, eventos adversos, relatórios, mudanças e encerramento seguro. Dados do programa não substituem ensaio para registro nem criam obrigação geral de requerer registro futuro em prazo fictício. Confira autorização/CEE e orientação atual de importação, distinguindo exigências do programa, fornecimento pós-estudo e importação pessoal. O Decreto 8.077, art. 10, § 2º, prevê hipótese de importação pessoal sem autorização para produtos não sujeitos a controle especial, quantidade individual e requisitos da Anvisa; não generalize dispensa ou autorização prévia a toda compra. Orientação atual da Anvisa dispensa pré-embarque após anuência do programa, sem dispensar controles aduaneiros e sanitários cabíveis. Controle especial exige regramento próprio.

5. NEGATIVA, DEMORA E CUSTEIO. Diferencie pedido para decidir/legalidade de ato da Anvisa de fornecimento custeado por ente público. Experimento, medicamento sem registro e importação autorizada têm regimes distintos. Tema 500 do STF impede fornecimento experimental e prevê exceção estrita para ausência de registro por mora irrazoável, com requisitos próprios; Tema 1.161 do STF trata de importação autorizada sem registro em hipótese específica, sem dispensar todos requisitos. Tema 106 do STJ não transforma mero registro estrangeiro em autorização judicial e não substitui parâmetros vinculantes atuais. Em fornecimento de produto registrado não incorporado, examine Temas 6 e 1.234 do STF e Súmulas Vinculantes 60 e 61, competência, prova e fluxo aplicáveis. Não inclua Anvisa como devedora automática da compra nem obtenha liminar por receita/grave doença apenas. Se necessário, escolha instrumento, autoridade/ente e juízo competentes, urgência e prova próprias, sem prometer prazo de concessão.

6. ENTREGA. Produza quadro comparativo de rotas e elegibilidade, pedido único adequado, checklist de documentos/compromissos, responsáveis, marcos e dependências. Separe autorização, importação, oferta gratuita e eventual custeio público. Não afirme deferimento, inscrição de paciente, contratação, importação ou protocolo sem efeito observado.
```

## Dicas

1. Registro prioritário não é registro provisório nem uso compassivo. RDC 204/2017 define critérios; RDC 38/2013 rege programas assistenciais. RDC 657/2022 trata de software como dispositivo médico.
2. Prazo de registro prioritário é 120 dias e alteração pós-registro 60, com marcos/suspensão/prorrogação legais; a confirmação de enquadramento tem regra própria do art. 11-A da RDC 204. Não prometa liminar em 48 horas ou prazo de trinta dias universal para uso compassivo.
3. Acesso expandido exige grupo e estudo de fase III em desenvolvimento/concluído na mesma indicação. Uso compassivo é pessoal e intransferível, sem incluir outros pacientes no mesmo pedido, com evidência e condições específicas.
4. Petição de programa é do patrocinador/ORP; médico e paciente fornecem documentação e responsabilidades próprias. Receita isolada ou registro no exterior não substituem anuência.
5. Fornecimento nos programas é gratuito e deve observar benefício, responsabilidades, monitoramento e continuidade pertinentes. Não é condição universal submeter futuro registro em prazo inventado.
6. Tema 106/STJ não é tese que autoriza qualquer medicamento sem registro. Distinga Temas 500/1161/STF, importação autorizada e requisitos de fornecimento/custeio, sem tratar aprovação estrangeira como suficiente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
