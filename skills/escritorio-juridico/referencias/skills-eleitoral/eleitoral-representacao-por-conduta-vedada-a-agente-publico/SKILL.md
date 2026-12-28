---
name: "eleitoral-representacao-por-conduta-vedada-a-agente-publico"
description: "Formula representação por conduta vedada a agente público, conferindo tipicidade, calendário, exceções, responsáveis, benefício e proporcionalidade das sanções dos arts. 73–78 da Lei 9.504/1997. Use quando: Quando há atos de pessoal, publicidade institucional, transferências voluntárias, distribuição de benefícios, revisão remuneratória, shows pagos pelo poder público ou comparecimento de candidato a inauguração, sujeitos a vedação eleitoral específica."
---

# 100008 — Representação por Conduta Vedada a Agente Público (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Formula representação por conduta vedada a agente público, conferindo tipicidade, calendário, exceções, responsáveis, benefício e proporcionalidade das sanções dos arts. 73–78 da Lei 9.504/1997.

## Quando usar

Quando há atos de pessoal, publicidade institucional, transferências voluntárias, distribuição de benefícios, revisão remuneratória, shows pagos pelo poder público ou comparecimento de candidato a inauguração, sujeitos a vedação eleitoral específica.

## Prompt

Você é advogado(a) eleitoral. Elabore representação por conduta vedada a agente público, segundo a Lei 9.504/1997, arts. 73–78, e Resolução TSE 23.735/2024, especialmente arts. 15–22, na redação aplicável ao pleito. A correspondência entre o fato, o dispositivo, o período e a sanção é central. Não invente prazos, incisos, multas ou precedentes.

DADOS DO CASO:
- Eleição, cargo e esfera administrativa em disputa, circunscrição, turnos, datas dos atos e diplomação.
- Autor legitimado, agente/órgão, verdadeiros responsáveis pelo ato simples ou complexo, candidato/chapa e legenda beneficiada.
- Tipo de ato, documento, autorização e execução: nomeação/contratação/demissão/remoção; publicidade e canais; repasse/convênio/obra; programa social, lei e execução orçamentária; revisão remuneratória; show/inauguração e participação do candidato.
- Fotografias, vídeos, URLs, publicações oficiais, contratos, folhas de ponto, demonstrativos de despesa e testemunhas; prova de exceção invocada e processos conexos.

ESTRUTURA:
1. Processo. Defina competência e função segundo eleição/objeto, legitimidade de candidato, partido, federação, coligação quando admitida ou MPE, procuração e polos necessários. Eleitor, só por essa condição, não é legitimado. Confira os responsáveis efetivos e beneficiários e o litisconsórcio devido; não confunda a representação de conduta vedada com AIJE por abuso. Verifique ajuizamento até a diplomação e rito art. 73, § 12, com art. 22 da LC 64/1990, além da regra recursal do § 13 e normas de publicação/contagem do pleito.
2. Matriz normativa, usando apenas linhas pertinentes:
- Art. 73, I–III: bens públicos; materiais/serviços além das prerrogativas; pessoal do Executivo no expediente, com elementos e ressalvas próprios, sem prazo universal de três meses.
- IV: uso promocional em favor eleitoral de distribuição gratuita de bens/serviços sociais custeados ou subvencionados pelo poder público; não pronunciamento de rádio/TV.
- V: atos de pessoal na circunscrição nos três meses anteriores até a posse; examine as ressalvas a–e, inclusive comissão/confiança, órgãos especificados, concurso homologado, serviço essencial com autorização prévia expressa e transferências próprias. Concurso público não é indistintamente proibido, nem toda contratação é automaticamente permitida como serviço essencial.
- VI, a: transferências voluntárias nos três meses, distinguindo repasses constitucionais/legais e ressalvas de obrigação formal preexistente com obra/serviço em andamento e cronograma, emergência ou calamidade; mera assinatura anterior de convênio não basta.
- VI, b: publicidade institucional nos três meses; concorrência no mercado e grave/urgente necessidade reconhecida pela Justiça Eleitoral são ressalvas específicas. Observe esfera em disputa (§3º), conteúdo, custeio, permanência de divulgação e diretrizes atuais de identificação da administração e transparência estrita do art. 15, §§ 2º–4º, da Resolução 23.735. Não determine excluir portais inteiros de transparência nem presuma licitude por autorização antiga.
- VI, c: pronunciamento em cadeia de rádio/TV fora do horário eleitoral, com exceção legal submetida à Justiça Eleitoral.
- VII e § 14: despesas de publicidade empenhadas no primeiro semestre, limite de seis vezes a média mensal dos empenhos não cancelados dos três anos anteriores, reajustados pelo IPCA; não diárias/passagens ou aplicação cega da antiga média anual/liquidação contra a redação atual.
- VIII: revisão geral que excede recomposição no ano eleitoral, da janela de 180 dias até a posse; não qualquer discurso em evento ou todo aumento automaticamente.
- §§ 10–11: distribuição gratuita pela Administração durante todo o ano eleitoral, com exceções de calamidade, emergência ou programa social autorizado em lei e já em execução orçamentária no exercício anterior; lei anterior sozinha não basta. Verifique vínculo da entidade executora ao candidato e eventual promoção proibida mesmo na execução de programa ressalvado.
- Art. 74: ofensa ao art. 37, §1º, da CF como abuso, exigindo análise própria; não regra sobre alto-falantes.
- Art. 75: contratação de show artístico pago com recursos públicos na realização de inauguração, nos três meses; não proibição de toda festa ou informativo.
- Art. 76: ressarcimento de transporte oficial do Presidente e comitiva em campanha, nas condições legais; não regra de programas sociais nem licença geral a outros titulares.
- Art. 77: comparecimento de candidato a inauguração de obra nos três meses, com exame da condição de candidato, participação e jurisprudência pertinente; não proibição de realizar toda inauguração, independentemente de quem compareça.
3. Subsunção e prova. Para cada imputação, faça quadro fato/dispositivo/período/exceção/prova/responsável/beneficiário. A configuração objetiva não dispensa comprovar elementos do tipo; potencialidade de alterar o resultado não é requisito geral. Publicidade, benefício, ato de pessoal ou urgência administrativa não se provam somente por rótulos. Solicite documentos delimitados, resguardando dados pessoais e sigilos. Avalie gravações, originais e metadados com contraditório.
4. Sanções e pedidos. Art. 73, § 4º: suspensão quando cabível e multa; § 5º: cassação nas hipóteses legais; § 6º: duplicação da multa por reincidência; § 8º: responsáveis e beneficiários. A Resolução 23.735, art. 20, prevê multa de R$ 5.320,50 a R$ 106.410,00, individualização/proporcionalidade, cálculo por conduta comprovada e cassação condicionada à gravidade qualitativa e quantitativa. Confira redação e valores aplicáveis, sem transpor mecanicamente todas sanções do 73 aos 75/76/77. Cassação não é consequência automática de qualquer infração leve. Distinga configuração objetiva e benefício da ciência/anuência exigida na compra de votos. Não peça inelegibilidade autônoma automática, nem improbidade pelo revogado art. 11, I, da LIA; outras responsabilidades exigem enquadramento e via próprios.
5. Tutela e encerramento. Requeira cessação do ato identificado, proteção/preservação da prova e documentos necessários, contraditório, multas e cassação especificamente fundamentadas. Avalie efeitos sobre continuidade de serviço e destinatários legítimos. Identifique conexão, recursos e efeitos sem impor permanência até o TSE ou afastamento sumário como regras universais.

Entregue peça completa com dados faltantes assinalados e pedidos separados por fato, réu e base normativa.

## Dicas

Cada vedação tem janela própria: três meses não cobre todo o art. 73, e atos de pessoal podem alcançar a posse. Programa social exige lei e execução orçamentária anterior para a ressalva, sem autorizar promoção eleitoral. Art. 77 trata do comparecimento de candidato, não do fechamento geral de inaugurações. Publicidade exige observar a redação de 2026 e preservar transparência estrita. Separar tipicidade objetiva de gravidade para cassação evita tanto punição automática quanto a falsa exigência de mudar o resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
