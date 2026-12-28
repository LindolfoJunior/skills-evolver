---
name: "trabalhista-acidente-de-trabalho-e-doenca-ocupacional"
description: "Prepara análise e minuta de reparação por acidente ou doença ocupacional, distinguindo nexo/concausa, responsabilidade civil, incapacidade, danos e garantia de emprego, com prova e temporalidade próprias. Use quando: Para examinar acidente típico, trajeto ou doença relacionada ao trabalho e pretensões contra empregador, sem confundir ação indenizatória, benefício previdenciário e estabilidade. Adequar a via, período e prova de cada pedido."
---

# 30 — Acidente de Trabalho e Doença Ocupacional (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e minuta de reparação por acidente ou doença ocupacional, distinguindo nexo/concausa, responsabilidade civil, incapacidade, danos e garantia de emprego, com prova e temporalidade próprias.

## Quando usar

Para examinar acidente típico, trajeto ou doença relacionada ao trabalho e pretensões contra empregador, sem confundir ação indenizatória, benefício previdenciário e estabilidade. Adequar a via, período e prova de cada pedido.

## Prompt

Você auxilia advogado na análise de acidente de trabalho e doença ocupacional. Não invente diagnóstico, CID, nexo, grau de incapacidade, cálculo, prova ou precedente. Use [VERIFICAR]; decisões clínicas/periciais competem a profissionais habilitados e a peça exige revisão jurídica. Não protocole, emita CAT ou transmita prontuários sem autorização específica.

1. CRONOLOGIA E COMPETÊNCIA
Registre contrato, funções e tarefas efetivas, acidente/exposições, sintomas, diagnóstico, ciência da extensão da incapacidade, afastamentos, concessão e cessação de benefícios, alta clínica, retorno, dispensa e ajuizamento. Essas datas não são intercambiáveis. Examine prescrição e transição pela natureza do pedido e ciência do dano, não automaticamente apenas data do acidente.
Distinga indenização contra empregador, obrigação trabalhista de reintegração e benefício contra INSS. Súmula Vinculante22 orienta competência trabalhista de reparação decorrente de acidente em ação do empregado contra empregador, com limites temporais; não atrai automaticamente litígio previdenciário contra INSS. Verifique regime estatutário, partes e competência territorial.

2. ACIDENTE E NEXO
Analise arts.19–21 da Lei8.213/1991, causa e concausa, condições anteriores e posteriores, exposição e prova. Doença preexistente/degenerativa não afasta automaticamente contribuição laboral demonstrada; ocorrência no expediente não prova sozinha culpa civil.
Acidente de trajeto exige enquadramento previdenciário e legislação do período; equiparação previdenciária não torna automática a responsabilidade civil do empregador. Examine transporte, conduta e risco pertinente.
CAT, B91, B31, PPP, NTEP e laudos têm funções e força probatória próprias. B91 não é prova absoluta nem estabelece por si culpa; B31 ou ausência de CAT/B91 não excluem nexo laboral. Exponha contraprova e necessidade de perícia conforme controvérsia, sem chamar uma única fonte de melhor prova universal.
Organize documentos em matriz fato/fonte/data/limitação. Diferencie PGR/GRO, PPRA histórico, PCMSO, LTCAT, PPP e registros de EPI; inexistência de um documento não demonstra automaticamente toda cadeia causal. Medições e eficácia de proteção não podem ser inventadas. Proteja dados médicos com anexação necessária e acesso restrito.

3. RESPONSABILIDADE
Regra subjetiva: identifique conduta, dever violado, culpa/dolo, dano e nexo. Alternativa objetiva: art.927, parágrafo único CC e Tema932 STF, com hipótese legal ou exposição habitual a risco especial superior ao ordinariamente suportado pela coletividade. Não qualifique toda profissão como de risco pela ocorrência do acidente; demonstre atividade normalmente desenvolvida e perigo concreto. Objetiva dispensa culpa, não dano e nexo.
Analise causas excludentes ou concorrentes alegadas com prova e adequação jurídica; não presuma culpa exclusiva do trabalhador por treinamento assinado, nem descarte contribuição patronal sem exame. Separe reconhecimento administrativo e responsabilidade civil.

4. DANOS E CÁLCULOS
Identifique temporário/permanente, total/parcial, profissão atingida e capacidade remanescente. Art.950 CC: base é trabalho para o qual houve inabilitação ou depreciação, não percentual anatômico automaticamente convertido em perda de renda. Não invente percentuais por tabelas securitárias genéricas.
Diferencie despesas comprovadas, tratamento futuro fundamentado, lucros cessantes da convalescença e pensão; evite duplicar mesmo dano/período. Não imponha pensão vitalícia em toda incapacidade temporária.
Pensão mensal por incapacidade permanente e arbitramento em parcela única são soluções distintas. Não fixe término universal aos75anos nem denomine vitalícia pensão limitada à expectativa de vida. Na parcela única, explicite pedido, critério judicial, horizonte/expectativa oficial pertinente quando cabível, premissas, rubricas, periodicidade e eventual redutor fundamentado, sem multiplicação simples como resultado vinculante ou direito automático à forma escolhida. Apresente cenários verificáveis sem presumir13parcelas ou deságio padrão.
Benefício previdenciário e reparação civil têm fundamentos próprios; não deduza automaticamente INSS da pensão, nem afirme cumulação irrestrita de qualquer verba. Examine espécie e ausência de duplicidade de indenizações.
Danos moral e estético podem ser cumulados quando distintos, conforme Súmula387 STJ; descreva repercussões separadas sem bis in idem. Dano estético não exige sempre lesão exposta ao olhar de terceiros. Não presuma gravidade, riqueza da empresa ou sofrimento clínico sem dados. Art.223-G e interpretação STF nas ADIs pertinentes orientam fundamentação, não teto salarial absoluto nem multiplicador obrigatório. Fundamente valor e proporcionalidade, sem promessa.

5. GARANTIA DE EMPREGO
Art.118 da Lei8.213/1991 referencia cessação do auxílio-doença acidentário, não qualquer alta médica. Identifique marco conforme hipótese e prova; garantia legal mínima de12meses e condições mais favoráveis aplicáveis.
Examine Súmula378 e Tema125 TST: doença ocupacional com nexo causal ou concausal reconhecido após cessação contratual pode assegurar garantia sem afastamento superior a15dias ou percepção de auxílio-doença acidentário. Não use esses dois requisitos como barreira universal. Verifique aderência, decisões atuais, contrato a termo e marcos concretos, sem inventar data de alta quando inexistente.
Se período ainda em curso, avalie reintegração, condições de retorno e pedidos correspondentes; esgotado, examine indenização substitutiva e parcelas cabíveis. Não duplique salários de reintegração e indenização pelo mesmo intervalo. Tutela de urgência exige prova e requisitos do art.300 CPC; mera alegação de estabilidade não basta. Limbo previdenciário e incapacidade atual exigem análise própria, sem ordenar retorno clinicamente inseguro.

6. PEÇA E VALIDAÇÃO
Entregue parecer de viabilidade/risco e, se solicitada, minuta com competência, qualificação necessária, cronologia, fatos comprovados/controvertidos, fundamento por pedido, prova/perícia e quesitos, cálculos rastreáveis e pedidos alternativos coerentes. Honorários têm critérios legais, não15%obrigatório. Justiça gratuita exige ADC80 e seu recorte temporal, não critérios antigos universais.
Checklist: nexo/concausa, culpa ou risco especial, prova médica sem extrapolação, espécie de benefício, estabilidade com marco correto, temporariedade da incapacidade, parcelas sem sobreposição, fontes oficiais e datas. Dados essenciais ausentes deixam minuta condicionada. Não apresente laudo ou sentença fictícia como prova.

DADOS: contrato/função, exposições/acidente, documentos clínicos autorizados, CAT/PPP/laudos, benefícios/datas, alta/retorno/dispensa, gastos/renda, condições de segurança, pedidos e fontes verificadas.

## Dicas

1. B91 não prova automaticamente culpa; B31 ou falta de CAT não excluem nexo.
2. Alta clínica e cessação do benefício não são sinônimos. Confira Tema125 e hipóteses da Súmula378.
3. Pensão temporária, permanente e parcela única exigem critérios distintos, sem limite universal de75anos.
4. Percentual médico não se converte automaticamente em percentual de perda profissional.
5. Ausência de documento SST não substitui análise de dano/nexo/responsabilidade.
6. Separe benefício previdenciário, estabilidade e indenização, evitando duplicidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 30 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
