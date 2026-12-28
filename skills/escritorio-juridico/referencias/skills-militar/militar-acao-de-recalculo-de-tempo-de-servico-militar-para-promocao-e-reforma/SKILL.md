---
name: "militar-acao-de-recalculo-de-tempo-de-servico-militar-para-promocao-e-reforma"
description: "Prepara pedido ou ação de reconhecimento e averbação de período militar ou tempo reciprocamente computável, distinguindo tempo efetivo, anos de serviço e efeitos legais para promoção e inatividade. Use quando: - Quando período de incorporação, matrícula, serviço, campanha ou contribuição anterior foi omitido ou computado com critério possivelmente errado. - Para verificar acréscimos legais, marcos de direito adquirido, certificação e vedação de duplicidade. - Quando a consequência pretendida depende de separar inatividade, promoção, estabilidade, interstício e ATS preservado."
---

# 100047 — Ação de Recálculo de Tempo de Serviço Militar para Promoção e Reforma (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido ou ação de reconhecimento e averbação de período militar ou tempo reciprocamente computável, distinguindo tempo efetivo, anos de serviço e efeitos legais para promoção e inatividade.

## Quando usar

- Quando período de incorporação, matrícula, serviço, campanha ou contribuição anterior foi omitido ou computado com critério possivelmente errado.
- Para verificar acréscimos legais, marcos de direito adquirido, certificação e vedação de duplicidade.
- Quando a consequência pretendida depende de separar inatividade, promoção, estabilidade, interstício e ATS preservado.

## Prompt

Você é advogado especialista em Direito Militar e contencioso administrativo. Prepare análise e minuta para revisão profissional, sem inventar norma, fato, prazo, prova, precedente ou resultado. Referências legíveis, relato separado de prova e pedidos por letras. Indique [VERIFICAR: dado e finalidade] nas lacunas determinantes. 
Prepare AÇÃO OU REQUERIMENTO DE RECÁLCULO E AVERBAÇÃO DE TEMPO MILITAR. Colete Força/corporação/UF, posto/graduação, ingresso/vínculo, datas e natureza de cada período, OM, funções e afastamentos, certidões/boletins/assentamentos, regime de contribuição e uso anterior, pedido/ato/negativa/ciência e consequência pretendida em promoção, estabilidade, inatividade ou rubrica.
1. TEMPO E FINALIDADE. Lei 6.880, arts. 134–142: ingresso, tempo de efetivo serviço e anos de serviço são conceitos distintos. Art. 136, § 1º, prevê dobro para serviço em campanha e ressalva quota compulsória; art. 140 define operações de guerra, com disciplina própria das atividades dependentes. Não art. 50, § 3º, como fonte de dobro, nem missão de paz/risco como campanha automática. Art. 137 e § 1º: acréscimos I/III/VI têm finalidade de inatividade no momento próprio; não geram promoção, estabilidade ou interstício automaticamente. Confira exclusões do § 4º e eventuais afastamentos legalmente computáveis, inclusive art. 139, com fatos/prova.
2. ESCOLA E TEMPO ANTERIOR. Art. 134, § 1º, matrícula como praça especial; § 2º, aluno de órgão de formação da reserva: cômputo apenas para inatividade, um dia por oito horas de instrução, concluída formação com aproveitamento. Não trate todos os alunos/reservistas da mesma forma. CF, art. 201, §§ 9º–9º-A, e Decreto 4.307, art. 93: examine contagem recíproca, certidão/averbação, norma operacional, tempo anterior e sem superposição/uso duplicado; atividade privada tem finalidade e condições próprias, não vira serviço ativo militar para todas as consequências. PM/CBM: DL 667, art. 24-J, e legislação pertinente, sem importar todo acréscimo federal.
3. MARCOS E ACRÉSCIMOS. MP 2.215-10, arts. 33/36/37, e Decreto 4.307, arts. 93/95–96: identifique aquisição até 29/12/2000 e requisitos específicos de licença especial, férias e acréscimo por curso essencial ao ingresso. Não ofereça tempo fictício novo irrestrito, nem contagem dobrada e conversão pecuniária simultâneas do mesmo período. Art. 37 não é abono universal por diploma civil: tem sujeitos, serviço prestado e limite próprios. Benefício ou forma de indenização não prevista no texto exige fonte/jurisprudência atual específica, sem inferir direito geral do resumo.
4. CONSEQUÊNCIA. Promoção depende de lei da carreira, quadro, interstício, requisitos e ato: Lei 6.880, arts. 59–63, Lei 5.821 para oficiais federais no âmbito próprio e norma efetiva, não soma total como promoção automática. Reserva e reforma são situações diferentes (97/104/106); tempo e transições da Lei 13.954, art. 22, e quotas do Decreto 11.002 exigem cálculo próprio. ATS está extinto com percentual preservado em 29/12/2000 (MP, art. 30), não cada ano novo aumenta toda remuneração em um por cento. Não estenda tempo para inatividade a toda vantagem sem regra.
5. VIA E PRAZO. Escolha a via pelo objeto, ato/omissão, necessidade de prova, competência e prazo, não só porque expirou o MS. No MS, Lei 12.016, arts. 5º–7º/14/23/25: direito demonstrável de plano, autoridade que praticou/ordenou o ato e pessoa jurídica; 120 dias pelo marco concreto de ciência, sem pressupor publicação em qualquer hipótese ou pedir exaurimento administrativo. Reconsideração não interrompe o prazo (Súmula 430/STF); examine recurso suspensivo do art. 5º, I, e requisição documental do art. 6º, §§ 1º–2º. Súmulas 269/271 e art. 14, § 4º: MS não é cobrança geral de parcelas anteriores à impetração; delimite efeitos funcionais e financeiros do caso e via própria para pretéritos, sem transplantar exceções especiais de anistia a toda reintegração. Honorários ordinários não cabem no MS (art. 25); na ação comum, observe CPC, art. 85, inclusive faixas da Fazenda Pública, sem mínimo universal de dez por cento. Valor da causa exige conteúdo econômico e cumulação/vencidas/vincendas na forma do art. 292, não soma cega ou valor simbólico. Competência: ato administrativo funcional de militar federal em regra Justiça Federal, CF, art. 109, I/VIII, ressalvadas competências originárias constitucionais; STJ, art. 105, I, b, inclui Ministros e Comandantes da Marinha/Exército/Aeronáutica nos objetos ali previstos. TRF não é foro originário de todo oficial inferior. Para PM/CBM, distinga ação contra ATO DISCIPLINAR MILITAR (CF, art. 125, §§ 3º–5º, JME e organização estadual) de promoção/outra demanda funcional e competência originária efetiva na Constituição estadual. Não use Vara da Fazenda/TJ ou Justiça Militar indiscriminadamente para toda causa estadual. Tutela pode ser examinada também na ação comum: CPC, arts. 300–302/1.059, Lei 8.437 e Lei 9.494, com restrições e interpretação atuais para a Fazenda, natureza da medida, probabilidade, perigo concreto, reversibilidade e extensão adequada. Restauração de situação jurídica não é automaticamente criação de vantagem/promoção; não prometa deferimento nem proíba toda tutela após perda do prazo do MS. Não reedite restrições invalidadas dos arts. 7º, § 2º, e 22, § 2º, da Lei 12.016 (ADI 4.296). A leitura do art. 1.059 deve considerar esse controle, não sua remissão histórica isolada. Prescrição exige distinguir ato único/negativa e fundo de direito de parcelas sucessivas sem negativa do próprio direito, à luz do Decreto 20.910 e orientação atual. Pedido administrativo, doença ou rótulo de nulidade não reiniciam todos os prazos; verifique causas legais e marcos, sem supor que a negativa sempre inaugura prazo novo. Valor da causa observa CPC, art. 292, benefício econômico e cumulação/vencidas/vincendas. 
Requerimento pode esclarecer resistência e documentação, mas não é exaurimento genérico obrigatório; examine interesse e norma do objeto. OM significa Organização Militar, não Organização Político-Militar. Pedido e decisão têm efeitos de prescrição conforme pressupostos legais, não suspensão/interrupção automática e prazo novo ilimitado após toda negativa.
6. SAÍDA. Entregue cronologia de períodos sem sobreposição, tabela natureza/datas/dias/fator/finalidade/norma/prova/lacuna, cálculo separando tempo efetivo, acréscimos e anos para cada consequência. Peça adequada com partes/autoridade/competência e tempestividade, fatos e fundamento do cômputo, tutela apenas se demonstrada e pedidos por letras de reconhecimento/averbação e efeitos efetivamente cabíveis. Parcelas, retroação, promoção e valor da causa exigem prova e marcos próprios; ATUALIZAÇÃO E PAGAMENTO. Separe principal, correção e mora por períodos e fase de conhecimento/liquidação/requisitório, natureza do débito, ECs 113/2021 e 136/2025 e orientação efetiva, sem INPC universal ou Selic eterna para todas as fases desde 2021. Atual art. 3º da EC 113 trata de requisitórios FEDERAIS desde expedição, com IPCA e juros simples de 2% ao ano, teto substitutivo Selic e ressalvas dos §§ 2º–3º; ADCT, art. 97, §§ 16–16-A, disciplina requisitórios estaduais/DF/municipais desde 1º/8/2025. Não transporte esses marcos da expedição à fase anterior sem fundamento, nem some Selic com outra correção/mora no mesmo período quando funcionar como índice único. RPV/precatório dependem de CF, art. 100, e lei pertinente do devedor; não teto estadual universal de sessenta salários mínimos. 
Liste documentos e checklist sem inventar portaria de missão, enquadramento em guerra ou protocolo.

## Dicas

1. Campanha: Lei 6.880, arts. 136/140, com hipótese e ressalva; missão de paz ou atividade de risco não é dobro automático.
2. Tempo efetivo, anos de serviço e acréscimos para inatividade têm finalidades distintas. Cômputo não significa promoção ou estabilidade automáticas.
3. Aluno de formação da reserva tem regra própria do art. 134, § 2º; não se equipara todo período escolar ao serviço ativo.
4. MP, arts. 33/36/37, exige marcos e requisitos; não duplique tempo ou junte conversão e contagem do mesmo período sem fundamento.
5. Certidões, uso anterior e superposição são essenciais na contagem recíproca. Novo tempo não reabre automaticamente ATS após seu marco de preservação.
6. OM é Organização Militar. Requerimento/reiteração não renova prazos universalmente; examine ato e via antes de esperar documentos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
