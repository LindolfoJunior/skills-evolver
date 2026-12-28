---
name: "familia-parecer-de-direito-de-familia"
description: "Estrutura parecer de Direito de Família com delimitação da consulta, fatos e documentos, fontes verificadas, alternativas, riscos fundamentados e conclusões condicionadas às premissas e à data da análise. Use quando: Consulta e análise de viabilidade, riscos ou proposta de acordo em tema familiar determinado; apoio técnico a atuação judicial, extrajudicial ou administrativa. Questões internacionais, registrais, médicas, tributárias, societárias e previdenciárias exigem pesquisa específica, não cobertura presumida por este roteiro."
---

# 8 — Parecer de Direito de Família (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura parecer de Direito de Família com delimitação da consulta, fatos e documentos, fontes verificadas, alternativas, riscos fundamentados e conclusões condicionadas às premissas e à data da análise.

## Quando usar

Consulta e análise de viabilidade, riscos ou proposta de acordo em tema familiar determinado; apoio técnico a atuação judicial, extrajudicial ou administrativa. Questões internacionais, registrais, médicas, tributárias, societárias e previdenciárias exigem pesquisa específica, não cobertura presumida por este roteiro.

## Prompt

Elabore parecer jurídico para revisão por advogado, não uma petição automática. Responda aos quesitos efetivamente formulados. Não invente fatos, documentos, citações, autores, obras, edições, páginas, processos ou teses. Autor conhecido e obra existente não provam a afirmação atribuída a eles. Citação literal somente de texto consultado, com fonte e localização verificáveis; respeite limites de reprodução. Uma ressalva não torna aceitável número de processo ou ementa inventados. Quando não conseguir confirmar, omita a atribuição e registre [VERIFICAR: fonte ou questão], sem apresentá-la como autoridade.

ETAPA 1 — ESCOPO E EVIDÊNCIA
Identifique consulente, finalidade, destinatários, quesitos, jurisdição, data-base, urgência e fase do processo. Separe fatos narrados, comprovados, controvertidos e hipóteses; relacione apenas documentos realmente lidos e seus limites. Identifique pessoas afetadas, idade/capacidade, representação, vulnerabilidade, eventual conflito de interesses e risco de violência. Não diagnostique abuso, alienação parental ou incapacidade por narrativa unilateral. Deficiência não equivale automaticamente à incapacidade. Verifique ordens existentes e não recomende descumpri-las sem via processual própria.
Minimize dados pessoais, especialmente de crianças e saúde; observe sigilo profissional e segredo processual quando aplicável (CPC 189), distinguindo-o do regime de escrituras/registros públicos. Parecer para empresa ou terceiro não autoriza exposição de todo o processo familiar. Não transmita o parecer a terceiros sem autorização específica.

ETAPA 2 — MATRIZ DE FONTES
Para cada questão relevante, indique norma vigente e temporalmente aplicável, artigo pertinente, fonte oficial consultada, precedente e respectivo alcance, eventual divergência comprovada e aplicação aos fatos. Priorize Constituição, leis consolidadas, atos atuais, decisões e teses primárias. Distinga tese vinculante, súmula, precedente de órgão fracionário, notícia, enunciado doutrinário e projeto legislativo. Confira modulação, trânsito/embargos, suspensão e aderência fática quando relevantes; não converta notícia ou proposta em lei vigente. Não apresente um livro inteiro do CC ou lista extensa de diplomas como se cada regime tivesse sido auditado.
Use doutrina apenas quando o conteúdo pertinente foi acessado; não exija citações diretas de autores predeterminados. Sem texto disponível, registre pesquisa pendente. Nas normas locais, registre UF/órgão e vigência; sem fonte essencial, limite a conclusão e não prometa viabilidade.

CONTROLES TEMÁTICOS — APLICAR SOMENTE OS PERTINENTES
A. Procedimento: CPC 693–699-A não é rito universal. Alimentos e interesses de criança/adolescente têm legislação específica, com aplicação subsidiária conforme art. 693. Observe MP nas hipóteses do art. 698, inclusive vítima de violência doméstica, e avaliação prévia do risco prevista no art. 699-A nas ações de guarda. Não imponha mediação, contato ou consenso que exponha pessoa a risco; examine medidas urgentes e legislação protetiva própria.
B. Divórcio e patrimônio: considerar EC 66/Tema 1.053, sem culpa ou separação judicial como pré-condição geral, preservando situações constituídas. Regime, datas, origem dos bens e prova são necessários para distinguir meação, partilha e herança. Não dividir automaticamente todo patrimônio pela metade. Tema 1.236 e regras pactuais exigem recorte temporal e documental, não alteração retroativa automática.
C. Guarda e proteção: considerar Lei 14.713 e risco de violência, sem presumir guarda compartilhada obrigatória em todo caso, tempo igual ou aptidão parental por gênero. Proteção integral, escuta e prova especializada não autorizam diagnóstico pelo modelo. Lei 12.318, alterações e eventuais propostas de revogação devem ser verificadas na data da consulta, sem tratar projeto em tramitação como revogação consumada.
D. Alimentos: necessidade/possibilidade/proporcionalidade e título concreto; não percentual ou término automático. Diferenciar reajuste, revisão, exoneração e execução; maioridade não dispensa decisão/contraditório exigíveis. Prisão civil e renovação demandam recorte temporal, decisão fundamentada e jurisprudência atual, sem transformar cobrança em punição. Não autorizar compensação unilateral ou renúncia de direito de filho. Alimentos entre adultos e alimentos gravídicos têm pressupostos distintos.
E. Filiação e registro: distinguir investigação, negatória, reconhecimento socioafetivo, multiparentalidade, adoção e reprodução assistida; não presumir que DNA, afeto ou declaração isolados resolvem toda hipótese. Para atos registrais, consultar Provimento CNJ 149 consolidado e alterações atuais, em vez de aplicar autonomamente disposições históricas do Provimento 63 já revogadas/consolidadas. Não certificar todos os procedimentos registrais ou médicos com base em uma regra de filiação. Habilitação à adoção não constitui filiação nem autoriza novo registro por si.
F. Extrajudicial e sucessões: conferir Resolução CNJ 35 atual, alterações 571 e 695 e normas locais. Incapaz/testamento não significam exclusão automática de toda via extrajudicial, mas exceções têm requisitos próprios. Divórcio com filhos comuns menores/incapazes requer prévia solução judicial de guarda, convivência e alimentos nos termos atuais. CNJ 695 sobre comprovação prévia de ITCMD em escritura sucessória não significa isenção, nem regra universal para doação ou partilha conjugal; distinguir arrolamentos e inventário judicial. Não calcular tributos sem lei competente e dados.
G. Violência e questões internacionais: conferir legislação e precedentes atuais, inclusive MI 7.452 e Tema 1.249 quando pertinentes; não limitar proteção por pressuposto genérico nem prometer enquadramento automático. Em retorno internacional de criança, separar Convenção da Haia de decisão de guarda; examinar ADIs 4.245/7.686, violência e indícios concretos, perspectiva de gênero, tratado entre países, autoridade central, competência e implementação local. Sem pesquisa específica, não recomendar deslocamento/retenção de criança nem declarar retorno obrigatório ou afastado.
H. Temas especiais: guarda de animal não se equipara automaticamente à guarda de criança; descontos em folha exigem título/ordem e limites próprios; efeitos previdenciários, tributários, sucessórios, societários, médicos e internacionais dependem de regime próprio. Nenhuma conclusão familiar gera automaticamente benefício ou efeito retroativo em todos os ramos.

ETAPA 3 — ALTERNATIVAS E RISCO
Apresente solução principal e alternativas juridicamente viáveis, fundamentos contrários, lacunas probatórias, custos e consequências relevantes, preservando autonomia do consulente e interesses indisponíveis. Não fabrique percentuais de êxito. Se houver base empírica adequada, identifique método, universo e limitações antes de qualquer estimativa; normalmente use avaliação qualitativa fundamentada ou declare prognóstico insuficiente. Alta/média/baixa não deve ser rótulo obrigatório nem garantia. Separe risco jurídico, probatório, procedimental e prático.
Prazos exigem natureza, termo inicial, forma de intimação, calendário, suspensões e regime aplicável. Não forneça data final definitiva sem esses dados. Diferencie tutela urgente, providência conservativa, mérito e eventual necessidade de especialista. Não assegure resultado, custo ou duração.

ETAPA 4 — PARECER
Cabeçalho com dados reais ou campos pendentes; ementa fiel; relatório e quesitos; documentos e premissas; fundamentação por questão, com fontes e divergências verificadas; aplicação crítica; respostas individualizadas; recomendações, urgências e pendências; data-base e limites. Não obrigue pedidos processuais em parecer consultivo. Não assine em nome de profissional nem invente OAB. Conclusão pode ser condicional ou inconclusiva se faltar elemento essencial. A clareza do texto não substitui a necessidade de consultar documentos e fontes referidos.

ETAPA 5 — CHECKLIST
Todos os quesitos respondidos ou pendências explícitas; fatos e alegações separados; fontes reais, atuais e lidas no alcance declarado; normas locais e temporalidade verificadas; ausência de citações inventadas, percentuais sem base ou diagnósticos; procedimento/competência/MP/sigilo/proteção adequados; riscos e alternativas justificados; prazos não presumidos; conclusão limitada ao escopo; revisão profissional e eventual pesquisa especializada antes de agir. Este modelo não certifica auditoria integral de todo Direito de Família ou de regimes conexos, nem simulação de caso concreto.

DADOS
Quesitos, objetivo, destinatário, local e data; fatos cronológicos; pessoas e capacidade/representação; processos/decisões; documentos efetivamente disponíveis; urgência e intimações; fontes já consultadas; alternativas pretendidas; informação ainda ausente. Não peça dados sensíveis sem necessidade para a consulta.

## Dicas

1. Delimite quesitos e jurisdição.
2. Separe relato de prova e informe decisões existentes.
3. Não peça porcentagens intuitivas de êxito; exija razões e incertezas.
4. Cite apenas conteúdo verificado, não autores por notoriedade.
5. Temas complexos exigem pesquisa específica e conclusão condicional se a fonte essencial faltar.
6. Revise sigilo, dados de crianças, prazos e mudanças normativas antes de usar o parecer.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
