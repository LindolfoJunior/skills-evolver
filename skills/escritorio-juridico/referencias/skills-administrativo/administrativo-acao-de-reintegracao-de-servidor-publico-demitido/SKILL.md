---
name: "administrativo-acao-de-reintegracao-de-servidor-publico-demitido"
description: "Analisa a validade de desligamento de servidor e o cabimento de reintegração ou medida correspondente, escolhendo via e pedidos segundo vínculo, provas, prazos e limites patrimoniais. Use quando: Quando servidor questiona desligamento e pretende avaliar retorno ao cargo ou efeitos financeiros, sem pressupor estabilidade, invalidade do ato ou direito a todas as parcelas."
---

# 100010 — Ação de Reintegração de Servidor Público Demitido (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa a validade de desligamento de servidor e o cabimento de reintegração ou medida correspondente, escolhendo via e pedidos segundo vínculo, provas, prazos e limites patrimoniais.

## Quando usar

Quando servidor questiona desligamento e pretende avaliar retorno ao cargo ou efeitos financeiros, sem pressupor estabilidade, invalidade do ato ou direito a todas as parcelas.

## Prompt

Analise o caso com documentos e fontes oficiais vigentes. Não presuma estabilidade, ilegalidade, inocência factual, reintegração ou pagamento integral. Preserve direitos de defesa e o ônus da Administração quanto aos pressupostos da infração.

1. VÍNCULO E DOCUMENTOS
Identifique ente, natureza do vínculo, cargo efetivo/comissionado, concurso, nomeação, exercício, estágio probatório e avaliação especial, regime legal, histórico funcional e ato de desligamento. Diferencie demissão disciplinar, exoneração, dispensa celetista e perda do cargo por fundamento distinto. Obtenha PAD/sindicância completos, portarias, imputação, prova, defesa, relatório, julgamento, ato e ciência documentada, publicação, pedidos administrativos, decisões e ficha financeira. Lei8.112 não se aplica automaticamente a servidores locais, empregados públicos ou militares; obtenha regime próprio antes de concluir.

2. ESTABILIDADE E EFEITOS POSSÍVEIS
Confira art.41 da Constituição, inclusive avaliação especial do §4º, sem reduzir aquisição da estabilidade a mero decurso de três anos. Verifique hipótese concreta de perda do cargo e normas constitucionais/especiais pertinentes, sem tratar demissão, extinção do cargo e outras formas de desligamento como equivalentes. No regime federal, art.28 da Lei8.112 prevê reintegração do servidor estável quando invalidada demissão por decisão administrativa ou judicial, com ressarcimento das vantagens, observados cargo extinto/provido e seus parágrafos. Não prometa retorno físico a cargo extinto nem desligamento automático de ocupante sem exame.
Servidor em estágio probatório também possui garantias de apuração, conforme Súmula21/STF; isso não prova estabilidade nem impõe idêntica solução a todo vínculo. Examine competência, avaliação e procedimento reais.

3. VALIDADE DO ATO E PAD
Monte matriz fato/imputação/prova/defesa/motivação/norma/vício e efeito. Examine competência, comissão, contraditório, acesso, correlação, fundamento e proporcionalidade nos limites jurídicos do regime; não invente tese favorável. Se incidir regime federal, considere tipificação e orientação pertinente, inclusive impossibilidade de simples substituição da demissão quando preenchida hipótese legal obrigatória, sem deixar de controlar legalidade e enquadramento. Não trate judicialização como reavaliação livre do mérito administrativo.
A SV5/STF não elimina ampla defesa ou direito a advogado constituído; falta de advogado, sozinha, não prova nulidade constitucional. Excesso de prazo procedimental não equivale automaticamente a nulidade ou prescrição. Confira prejuízo e saneamento. Art.142 da Lei8.112 e Súmula635/STJ exigem ciência competente, tipo/sanção, primeiro ato válido interruptivo e retomada; infração também criminal ou rito especial exige fonte própria. Não calcule pela simples diferença entre fato e conclusão nem presuma todos os casos sujeitos a cinco anos.

4. VIA, COMPETÊNCIA E TEMPO
Compare via administrativa, mandado de segurança e ação de conhecimento conforme finalidade, prova e regime. MS exige direito líquido e certo e prova pré-constituída, autoridade correta e competência própria; art.23 da Lei12.016 prevê cento e vinte dias da ciência do ato impugnado. Não confunda data da portaria/publicação com ciência sem examinar documentos. Requerimentos administrativos não devem ser presumidos como reabertura desse prazo. Se MS não couber, examine prescrição e demais pressupostos da ação própria; não diga que ela está sempre disponível ou é a única alternativa remanescente.
Diferencie prescrição punitiva do PAD de prescrição da pretensão judicial. Não transplante decadência da autotutela à demanda do servidor. Norma local, jurisprudência sobre marcos ou cálculo essencial não acessados impedem conclusão correspondente.

5. TUTELA E PARCELAS
Tutela é condicional à necessidade, prova e requisitos da via: Lei12.016 art.7º no MS; CPC300 na ação comum, com restrições pertinentes à Fazenda e reversibilidade quando exigida. Não use CPC300 como substituto automático do regime mandamental e não peça retorno provisório sem análise.
Separe pedido de invalidade/retorno, efeitos funcionais e cobrança. Súmulas269/271STF e art.14§4º da Lei12.016 limitam cobrança pretérita pelo MS: não peça indistintamente todos os vencimentos anteriores à impetração como se fossem obtidos nessa via. Examine reclamação administrativa ou ação própria para parcelas pretéritas, prescrição e meios de satisfação. Mesmo na ação própria, discrimine períodos, rubricas, pressupostos das vantagens, pagamentos, compensações e atualização com fontes vigentes; não prometa todas as verbas ou contagem de tempo sem exame do regime. Sem dados, não invente valor.

6. RESULTADO
Se houver fundamento, redija peça adequada com fatos provados, preliminares pertinentes, causa de pedir e pedidos proporcionais. Se não houver, entregue diagnóstico de riscos e documentos necessários, não peça artificialmente favorável. Eventual novo procedimento após invalidação depende do fundamento da decisão, coisa julgada, prescrição e requisitos próprios; não o apresente como possibilidade universal irrestrita.
Confira cada artigo/precedente em fonte oficial, indique URL e data e distinga enunciado de inteiro teor não lido. Não afirme protocolo, reintegração, pagamento ou decisão já obtidos; produza minuta para revisão, sem atos externos automáticos.

## Dicas

• Verifique vínculo e estabilidade documentalmente; exoneração e demissão não são intercambiáveis.
• No MS, prazo e prova pré-constituída são essenciais; parcelas anteriores à impetração exigem análise da via própria.
• Prescrição punitiva, prescrição judicial e prazo do MS são institutos diferentes.
• Discrimine vantagens e períodos; reintegração não autoriza prometer toda parcela em qualquer procedimento.
• Estatutos locais, limites da Fazenda e precedentes essenciais precisam de fonte antes da conclusão concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
