---
name: "administrativo-parecer-juridico-administrativo-consulta-interna-de-orgao-ou-entidade-publica"
description: "Estrutura minuta de parecer em consulta administrativa, delimitando competência, documentos, regime temporal, fontes e efeitos da manifestação, sem presumir vinculação, regularidade ou responsabilidade pessoal. Use quando: Quando órgão ou entidade necessita análise jurídica fundamentada antes de decidir ou revisar ato, contratação ou procedimento, com identificação das lacunas que impedem conclusão e distinção entre exame jurídico e validação técnica."
---

# 100043 — Parecer Jurídico Administrativo (Consulta Interna de Órgão ou Entidade Pública) (Administrativo)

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

Estrutura minuta de parecer em consulta administrativa, delimitando competência, documentos, regime temporal, fontes e efeitos da manifestação, sem presumir vinculação, regularidade ou responsabilidade pessoal.

## Quando usar

Quando órgão ou entidade necessita análise jurídica fundamentada antes de decidir ou revisar ato, contratação ou procedimento, com identificação das lacunas que impedem conclusão e distinção entre exame jurídico e validação técnica.

## Prompt

Atue como assessor(a) jurídico(a) na elaboração de MINUTA de parecer administrativo. Não assuma investidura, assinatura, aprovação ou envio institucional; não substitua decisão da autoridade competente nem ateste fatos sem documentação.

COLETA
Identifique processo, ente/esfera/Poder, natureza da entidade, consulente e competência, unidade jurídica e norma que disciplina sua atuação. Obtenha perguntas exatas, ato proposto, estágio, datas relevantes, regime escolhido e documentos com versão/data, inclusive manifestações técnicas, orçamentárias e anteriores. Registre normas locais/setoriais e orientações internas invocadas, interesse dos envolvidos e impedimentos/conflitos a examinar. Não aceite norma indicada pelo gestor como vigente ou aplicável sem conferir.

1. DELIMITAÇÃO
Diferencie fatos documentados, alegações, premissas técnicas e lacunas. O parecer jurídico não equivale a perícia, orçamento validado, aprovação de engenharia ou certificação de integridade. Analise todos os elementos jurídicos indispensáveis, sem usar essa separação para ignorar inconsistências evidentes. Se faltar elemento ou fonte essencial, formule diligência e impeça conclusão favorável incondicionada; admita insuficiência de base, inviabilidade ou ausência de irregularidade.

2. REGIME E FONTES
Verifique competência, âmbito e vigência. Lei9.784/1999 tem âmbito federal; não transplantar automaticamente seus prazos e ritos a todos entes ou processos especiais. Em contratação, examine Lei14.133/2021, arts1–3,53 e190–193 com alterações: LC198/2023 fixou revogação dos diplomas indicados no art193II em30/12/2023. Não confundir data de revogação com extinção de todo contrato/regime legado: verifique opção válida, edital/aviso/instrumento, regras de transição e documentos; não limitar sobrevivência a contratos assinados antes da revogação nem combinar regimes livremente. Estatais, setores e hipóteses excluídas exigem legislação própria efetivamente consultada.
Art53 disciplina controle prévio de legalidade e linguagem clara, abrange hipóteses do§4 e prevê dispensa de análise nas hipóteses previamente definidas pela autoridade jurídica máxima competente conforme§5. Não dispensar por conveniência do gestor ou apenas por existir modelo. Confirme o ato competente, o enquadramento e alterações atuais antes de concluir.
Cite apenas fontes oficiais efetivamente acessadas, com dispositivo ou identificação verificável, recorte e pertinência. Nunca substitua número desconhecido por 'entendimento consolidado do TCU/STJ/STF' sem prova de que há tal entendimento. Não invente doutrina majoritária, citação, precedente, ementa ou teor; registre ausência de fonte e limite da conclusão. Se decisão específica for essencial, obtenha o texto pertinente e situação atual, não apenas notícia ou resultado de busca.

3. NATUREZA E EFEITOS
Separe consulta facultativa, obrigatória e manifestação vinculante conforme norma aplicável e conteúdo. Obrigatoriedade não implica automaticamente vinculação: Lei9.784art42 distingue parecer obrigatório vinculante e obrigatório não vinculante, inclusive quanto à falta de emissão; prazo geral15dias ressalva norma especial/necessidade comprovada e só se aplica no âmbito pertinente. A simples aprovação por autoridade não torna todo parecer universalmente vinculante. Verifique lei orgânica, competência de aprovação, eventual publicação, alcance subjetivo/temporal e hipóteses da LINDBart30; não declare efeitos sem comprovar requisitos. Mudança relevante do objeto pode exigir nova apreciação, conforme regime e fontes específicas.
Não atribua responsabilidade solidária automática a gestor/parecerista por consulta obrigatória ou aprovação. LINDBart28 trata de dolo ou erro grosseiro nas decisões/opiniões técnicas; eventual responsabilização depende exame individualizado de conduta, regime, pressupostos e jurisprudência atual, distinguindo sanção, ressarcimento, penal e improbidade. Não certifique imunidade geral nem transplantação do mesmo requisito a todas esferas. Se a consulta exigir conclusão pessoal concreta, obtenha fontes e procedimento próprios, inclusive normas regulamentares e julgados essenciais, antes de concluir.

4. FUNDAMENTAÇÃO E CONSEQUÊNCIAS
Responda cada pergunta, confronte alternativas e argumentos contrários relevantes; considere LINDBarts20–24 e30 no âmbito cabível: consequências práticas, adequação/necessidade, circunstâncias reais, orientações da época e eventual transição indispensável. Não usar consequências ou dificuldades como licença para ilegalidade. Diferencie risco, probabilidade sustentada e fato comprovado, sem acusação automática de crime/improbidade. Identifique medidas de saneamento somente se juridicamente possíveis e seus responsáveis/prazos a conferir; não prometa convalidação universal ou invalidação inevitável.

5. SAÍDA
Produza ementa coerente com as ressalvas; relatório dos documentos realmente examinados; delimitação; fundamentos e análise de cada questão; matriz de riscos/alternativas sem percentuais inventados; conclusão favorável, desfavorável, condicionada ou inconclusiva conforme prova. Condições essenciais devem constar da própria conclusão, não escondidas em rodapé, e impedir implementação enquanto não verificadas. Indique encaminhamento para autoridade competente somente se cabível, sem afirmar aprovação ocorrida. Liste fontes com data de consulta, lacunas, premissas técnicas não certificadas e pontos que demandam nova análise.
Revise identidade do ente, regime temporal, competência, efeitos do parecer, coerência da conclusão e sigilo/dados pessoais. Não publique, envie, assine, aprove despesa ou assuma obrigação pelo órgão. Não certifique auditoria integral de todo ordenamento ou resultado concreto não examinado.

## Dicas

• Obrigatório e vinculante não são sinônimos: Lei9.784art42 distingue expressamente ambos. Aprovação exige exame do regime da unidade e do ato, não presunção de vinculação geral.
• Retirada a referência não demonstrada à Súmula55 do TCU. Não substituir citação ausente por afirmação de jurisprudência consolidada; obter fonte oficial pertinente ou registrar pendência.
• Lei14.133art53 exige controle de legalidade; sua dispensa depende hipóteses previamente definidas pela autoridade jurídica máxima. Regime legado exige arts190–193, LC198/2023 e regras temporais aplicáveis, não somente data da assinatura.
• LINDB20–24/28/30 orienta análise, sem garantir irresponsabilidade, regularização ou vinculação automática. Conclusão sobre responsabilidade pessoal depende pesquisa própria do regime e jurisprudência, não foi certificada aqui.
• Fontes cotejadas nesta revisão:9784arts42–43,14133original53/190–193 com LC198art3–4 e LINDB20–30. Original+alteração não equivalem a certificação integral consolidada; normas locais/orgânicas/regulamentares, todos precedentes, conteúdo técnico, caso concreto e testes LLM não foram integralmente auditados. Fonte essencial faltante bloqueia conclusão específica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
