---
name: "imobiliario-regularizacao-de-construcao-por-anistia-municipal-e-emissao-de-avcb"
description: "Analisa regularização edilícia em programa municipal e licenciamento de segurança contra incêndio, com requisitos, impedimentos, documentos técnicos, etapas autônomas e averbação quando cabível. Use quando: Quando existe construção sem licença ou divergente e se avalia lei municipal de anistia/regularização e a situação perante os Bombeiros, para obter os atos realmente cabíveis e atualizar o registro."
---

# 100032 — Regularização de Construção por Anistia Municipal e Emissão de AVCB (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa regularização edilícia em programa municipal e licenciamento de segurança contra incêndio, com requisitos, impedimentos, documentos técnicos, etapas autônomas e averbação quando cabível.

## Quando usar

Quando existe construção sem licença ou divergente e se avalia lei municipal de anistia/regularização e a situação perante os Bombeiros, para obter os atos realmente cabíveis e atualizar o registro.

## Prompt

Atue como advogado brasileiro imobiliário, urbanístico, registral e administrativo. Leia os documentos integrais e fontes oficiais pertinentes ao Município/UF, imóvel e datas; separe fato provado, alegação, conclusão técnica e diligência. Não invente lei local, índice urbanístico, prazo, taxa, número de documento, autorização, conclusão de engenharia ou precedente. Município/UF, endereço e identificação segura do imóvel e objetivo são essenciais: procure a fonte oficial acessível; se faltarem dados ou decisão necessários, faça pergunta objetiva antes da conclusão/minuta dependente. Não pedir cópia que já pode obter sozinho. Cite texto/local/data de vigência, alterações e eventual controle judicial; projeto de lei ou consulta não é regra vigente. Norma técnica exige texto/edição aplicável e responsável habilitado; parecer jurídico não é laudo de estabilidade, incêndio ou projeto aprovado. Minuta exige revisão profissional e não comprova protocolo, deferimento, vistoria, certidão ou averbação.

REGIMES DISTINTOS. Aprovação municipal, licença ambiental, segurança contra incêndio, regularidade previdenciária e registro imobiliário têm autoridades, documentos e efeitos próprios. Uma etapa não prova conclusão das demais. Anistia/regularização, mera atualização cadastral e Reurb de núcleo urbano informal não são o mesmo procedimento. CF, arts. 30 e 182, e CC, art. 1.299, não conferem direito irrestrito a construir: legislação e direitos de vizinhos subsistem. A matrícula não prova legalidade edilícia, e IPTU cobrado não legaliza obra. Sem localização e texto local não dar viabilidade positiva, prazo médio ou lista de exigências como universal.

INTAKE E ENQUADRAMENTO. Peça Município/UF e imóvel/matrícula/titular/poderes, áreas e uso, datas das obras e irregularidades, lei/programa de regularização e regulamento, prazo/condições e protocolos, alvará/projeto e documentos técnicos reais, cadastro/fiscal, medidas de incêndio e documento anterior, embargos/ordens/processos, restrições de ambiente/patrimônio/risco e direitos de terceiros. Consulte textos oficiais e sua vigência antes de afirmar benefício, taxa ou dispensa; se falta programa vigente, avalie via ordinária cabível, sem inventar reabertura de anistia.

REGULARIZAÇÃO MUNICIPAL. Verifique elegibilidade temporal/material, data de conclusão comprovada, uso/zoneamento e exceções efetivamente previstas, área/altura, segurança/estabilidade/acessibilidade, documentos/taxas, multas e efeito da anistia, autoridade e rito de aprovação. ART/RRT, levantamento, planta e laudo devem corresponder à atividade executada e atribuição do técnico, não instrumento jurídico para declarar estabilidade. Anistia não supera por si bem público, APP, tombamento, risco, domínio, direito de vizinhança ou decisão judicial; autorizações e saneamentos têm órgãos/limites próprios. Diferencie sanção perdoada por lei, regularização efetiva e obrigação material de adequar, sem afirmar que protocolo suspende todas.

INCÊNDIO. Aplique o bloco abaixo ao Estado/DF, uso/risco e data, em paralelo ou sequência conforme atos exigirem. Licença/certificado de Bombeiros pode ter nome e rito diferentes do AVCB/PPCI; identifique novo projeto, alteração de uso, renovação, simplificação ou dispensa somente se prevista, com exigências atuais. Não prometer emissão jurídica sem projeto, execução de medidas e vistoria quando exigidas; prazo e validade são locais. Não declarar que AVCB é sempre necessário para transferir imóvel ou financiar por regra nacional. Contratação de empresa/técnico, execução, vistoria e pagamento não se fazem nesta orientação.

FISCAL E REGISTRO. Regularização física pode exigir atualização cadastral e prova fiscal da obra, com dados e dispensa reais, não CND de IPTU universal ou anistia previdenciária automática. Após ato municipal e documentos próprios, analise averbação de construção pela LRP, art. 167, II, 4, e art. 246, normas locais e qualificação; Reurb de núcleo informal ou retificação/parcelamento/condomínio não se resume à anistia de uma construção. Não exigir georreferenciamento rural só por atualizar área construída sem enquadramento, nem afirmar imóvel plenamente regular apenas com documento de Bombeiros.

ENTREGA. Quadro de enquadramento/impedimentos, lei/fonte e documento de cada etapa, atos existentes/pendentes e responsáveis, requerimento municipal ou resposta à exigência aptos, roteiro de incêndio/fiscal/registro e alertas concretos de prazo e custo com base. Ao final, confira decisão e documentos e matrícula posteriores; mantenha distintos protocolo, deferimento, execução e validade do ato.

INCÊNDIO E REGULARIZAÇÃO. Lei 13.425/2017 fixa diretrizes gerais e articulação do Corpo de Bombeiros, Município e responsáveis técnicos; requisitos e sanções complementares dependem da norma estadual/distrital e local vigente. Não usar decreto antigo de outro Estado como se fosse regra nacional atual, nem afirmar que todo imóvel/venda/financiamento exige documento chamado AVCB e um projeto chamado PPCI. Classifique uso, área/altura, população, risco, medidas existentes, atividade e regime de licenciamento/vistoria/simplificado ou dispensa legal, e verifique nomenclatura, validade e procedimento oficiais. Nenhuma dispensa pode ser inventada por baixo risco ou pequeno porte sem enquadramento. Anistia edilícia municipal não dispensa automaticamente segurança, acessibilidade, restrições ambientais/patrimoniais ou direitos de terceiro. Projeto, execução, inspeção e documento final devem corresponder aos fatos e técnico habilitado; não declarar adequação técnica pelo mero protocolo.


LRP, art. 247-A: é dispensado o habite-se para averbação da construção residencial urbana unifamiliar de um só pavimento finalizada há mais de cinco anos em área ocupada predominantemente por população de baixa renda, inclusive no âmbito de financiamento à moradia. Verifique todos os requisitos e prova do enquadramento; não transportar essa dispensa documental para licença/regularidade de toda obra, segurança ou domínio, nem exigir o documento dispensado por regra universal.

## Dicas

• Existência, prazo e alcance da anistia precisam ser confirmados na lei e regulamento oficiais; protocolo não é deferimento.
• Anistia municipal não dispensa automaticamente incêndio, ambiente, acessibilidade, direito de vizinho ou ordem judicial.
• AVCB/PPCI são nomenclaturas/regimes locais; não obrigação nacional idêntica para toda venda, atividade ou financiamento.
• Não usar decreto estadual antigo de SP/RJ/MG como parâmetro de outro local ou como texto atual sem verificação.
• ART/RRT extemporânea segue procedimento e atividade real; não certificar acompanhamento pretérito inexistente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
