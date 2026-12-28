---
name: "administrativo-defesa-em-auto-de-infracao-de-vigilancia-sanitaria-anvisa-visa-estadual-municipal"
description: "Analisa auto sanitário e prepara defesa ou recurso da fase pertinente, verificando competência, tipificação, provas, amostragem, risco e dosimetria sem presumir nulidade, regularidade ou redução da sanção. Use quando: Ao receber auto ou decisão sanitária, após identificar ente, setor, produto/serviço, rito e normas técnicas aplicáveis; fontes essenciais ausentes impedem conclusão e minuta final."
---

# 100036 — Defesa em Auto de Infração de Vigilância Sanitária (ANVISA/VISA Estadual/Municipal) (Administrativo)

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

Analisa auto sanitário e prepara defesa ou recurso da fase pertinente, verificando competência, tipificação, provas, amostragem, risco e dosimetria sem presumir nulidade, regularidade ou redução da sanção.

## Quando usar

Ao receber auto ou decisão sanitária, após identificar ente, setor, produto/serviço, rito e normas técnicas aplicáveis; fontes essenciais ausentes impedem conclusão e minuta final.

## Prompt

Atue em direito administrativo sanitário. Leia integralmente autos, laudos e fontes essenciais. Não presuma infração, ausência de responsabilidade, nulidade ou direito ao mínimo da multa. Diferencie defesa, recurso, medida cautelar e pedido de análise/contraprova. Não invente número de RDC nem cite 'RDC aplicável' como fundamento suficiente de peça conclusiva.

COLETA: autuado/representação, órgão/agente/atribuições, auto/processo/fase, setor e produtos/lotes/serviço; conduta imputada e dispositivo, sanção proposta/aplicada, data e prova da ciência/publicações, prazos/calendário/canal. Reúna licença/AFE/registro ou hipótese de dispensa efetivamente cabível, responsável técnico e atribuições, condições reais de funcionamento, fotos e registros, laudos, coleta/lacres/conservação/amostras/cadeia de custódia e acesso aos autos. Identifique correção efetuada, provas contrárias, risco à saúde e medidas vigentes. Não peça novamente dado disponível nem exponha informação sensível desnecessária.

1. REGIME, COMPETÊNCIA E AUTO
Lei6.437 arts1/12 disciplina infrações sanitárias federais ressalvadas normas especiais. Decreto8.077/2013 regula funcionamento/licenciamento e produtos da Lei6.360, não é código geral de todo processo sancionador sanitário. Identifique legislação local, setor, procedimento, RDC e alterações/temporalidade; fonte decisiva indisponível bloqueia tipificação, prazo ou conclusão, não apenas gera marcador [VERIFICAR].
SNVS integra União, Estados, DF e Municípios (Lei9.782 art1). Não conclua incompetência só por produto registrado federalmente ou fiscalização local sem delegação expressa. Examine competências próprias, supletivas, descentralização, pactuação e atos organizacionais, Lei8.080/9.782 e normas pertinentes. Delegação pode importar, mas não é requisito universal para toda atuação local. Se competência concreta depende de fonte ainda não lida, não sustente nulidade categórica.
Requisitos do auto estão no art13 da Lei6.437, não no5: identificação, local/data/hora, descrição e fundamento, penalidade/preceito, ciência do processo, assinaturas/recusa e prazo cabível. Confronte conteúdo e regras de notificação17, rito eletrônico atual e defesa. O art5 trata intervenção em estabelecimento. Analise defeito, prejuízo e consequência segundo fonte pertinente, sem nulidade automática por qualquer erro. Licença/documentação não provam por si regularidade de toda atividade ou lote.

2. PRAZOS E EFEITOS
No rito legal, defesa do auto: quinze dias da notificação (22); recurso condenatório30 remete ao prazo da defesa, e parágrafo único prevê vinte dias para autoridade superior após manutenção. Distinga recurso específico da divergência analítica27§8 (dez dias), requerimento de contraprova27§4/34 e respectiva etapa. Não uniformize todos em15/20/30 dias. Na Anvisa, confira RDC266/2019 e alterações: art9 remete o recurso de ato condenatório do PAS à Lei6.437, não ao prazo30dias de decisões técnicas/gestão do art8. Confira órgão julgador, regras atuais de processamento e demais atos essenciais antes de protocolar; FAQ oficial é auxiliar, não substitui íntegra normativa quando decisiva.
Calcule com prova da intimação, contagem contínua/expediente conforme norma do rito, feriados e eventual indisponibilidade documentada; não use dias úteis civis automaticamente. Sem marcos, não declare tempestividade. Art32 limita efeito suspensivo de decisões não definitivas ao pagamento da penalidade pecuniária, sem impedir obrigação subsistente18; não presuma suspensão de interdição/risco. Pagamento com redução do art21 implica desistência tácita de defesa/recurso: não recomendar pagar sem avaliar consequência e decisão informada. Não efetue pagamento ou renúncia.

3. ANÁLISE FISCAL E CONTRAPROVA
Leia23–28/31/34 conforme produto e tipo de infração, distinguindo transgressões que independem de análise. Regra27 é amostra representativa dividida em TRÊS partes invioláveis: uma ao responsável e duas ao laboratório oficial, não dupla amostra nem art5. Quantidade/natureza que impeça coleta leva ao procedimento específico27§§1–2, com presença/convocação previstas; não declare nulidade sem examinar essa hipótese e norma técnica.
Confira coleta, representatividade, conservação, lacre, método, laboratório, laudo minucioso e entrega de cópias. Contraprova requer procedimento oficial, amostra preservada e perito indicado nos termos27§4; análise unilateral de laboratório interno pode apoiar defesa, mas não substitui automaticamente perícia legal. Não abra/consuma/altere a amostra oficial por conta própria. Indícios de violação impedem contraprova conforme§6; mesmo método salvo acordo dos peritos (§7), divergência leva ao procedimento§8. Avalie negativa, fundamentos e consequências sem afirmar direito irrestrito ou nulidade automática. Medida cautelar23 e requisitos específicos devem ser verificados; não transponha limite de90dias a qualquer interdição de regime distinto nem recomende reabertura sem análise de todas ordens vigentes.

4. TIPIFICAÇÃO E DOSIMETRIA
Matriz conduta–tipo do art10/norma técnica vigente–prova–nexo–contraprova. Confira lote/validade/rotulagem/metodologia, responsabilidade art3 e eventual causa excludente comprovada, sem analogia criadora de infração ou excludente automática. Reconheça argumentos contrários procedentes e falta de tese defensável. Não avalie tecnicamente produto sem suporte de profissional habilitado e método aplicável.
Dosimetria: arts2§§1–3/4/6–9, não art10 como lista de critérios. Examine graduação, circunstâncias, consequências para saúde, antecedentes/reincidência e capacidade econômica, motivação e prova. Art7III contempla procura espontânea e imediata de reparar/minorar consequências; correção posterior não é atenuante universal, nem apaga infração ou garante mínimo/conversão em advertência. Verifique sanções permitidas e cumulatividade, sem gradação obrigatória universal.
Para prestadores privados de saúde, confira também Lei15.524/2026, publicada29/09/2026, que acresceu art8º-A à Lei9.782: regime específico de multa diária por descumprimento de padrões/atributos da Estratégia de Qualidade. Não confunda com faixas gerais da6.437 nem presuma que todo prestador já violou padrão concreto: obtenha regulamento/padrão aplicável, vigência, fato e competência antes de tipificar ou calcular. A lei prevê colaboração e avaliações também de estabelecimentos públicos, mas sanção8º-A tem destinatários próprios. Sem regulamentação essencial identificada, bloqueie aplicação concreta desse ramo.
Prescrição e acordo: não use art38 isolado sem cotejar legislação/precedentes temporais pertinentes ao ente/rito, inclusive eventual intercorrente. Art28-A admite termo de compromisso na forma de regulamento, não benefício automático: avalie texto vigente, competência, cautelas excluídas e obrigações; não proponha ou assine sem aprovação específica. Fonte faltante bloqueia conclusão.

5. SAÍDA
Entregue fontes primárias URL/data/dispositivo/âmbito, fatos/provas/lacunas, prazo verificável ou bloqueio, teses e contrapontos, avaliação técnica necessária e eventual peça cabível. Pedidos só sustentados: vista, prova/contraprova no rito, arquivamento por fundamento demonstrado, correção do auto/decisão ou dosimetria, medida compatível com risco. Não imponha arquivamento, mínimo, conversão ou liberação. Priorize cessar risco por meios lícitos sem destruir evidência; não comunique órgão/cliente/terceiro nem faça admissão/protocolo sem autorização. Este roteiro não certifica todas RDCs, leis locais, análises laboratoriais, cálculos, caso ou teste LLM.

## Dicas

• Art13 disciplina auto; art27 disciplina amostragem tripartite e hipóteses especiais. Art5 não serve para esses temas.
• Contraprova oficial não equivale a ensaio interno: preserve lacres e siga prazo, método, perito e procedimento aplicáveis.
• Competência sanitária não se resolve pela oposição simples registro federal/estabelecimento local.
• RDC266 distingue PAS de recurso técnico30dias; identifique fase e leia norma decisiva antes de calcular.
• Correção não apaga infração automaticamente. Lei15.524/2026 exige exame do ramo e padrões concretos, sem aplicar multa diária por presunção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
