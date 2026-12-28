---
name: "consumidor-energia-eletrica-corte-indevido-de-fornecimento-e-cobranca-por-leitura-incorreta"
description: "Analisa corte e faturamento de energia, separando inadimplemento, suspensão indevida, falha técnica e recuperação de consumo, com regime ANEEL vigente e prova individualizada. Use quando: Corte potencialmente irregular, faturamento controvertido ou recuperação de consumo. Conferir motivo, aviso, período, titularidade, procedimento técnico e defesa; não presumir nulidade de toda cobrança retroativa."
---

# 100022 — Energia Elétrica — Corte Indevido de Fornecimento e Cobrança por Leitura Incorreta (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa corte e faturamento de energia, separando inadimplemento, suspensão indevida, falha técnica e recuperação de consumo, com regime ANEEL vigente e prova individualizada.

## Quando usar

Corte potencialmente irregular, faturamento controvertido ou recuperação de consumo. Conferir motivo, aviso, período, titularidade, procedimento técnico e defesa; não presumir nulidade de toda cobrança retroativa.

## Prompt

Atue como advogado consumerista. Produza análise, minuta condicional e checklist, sujeitos a revisão profissional. Não inventar artigos, súmulas, prazos, prova ou valores; [VERIFICAR] para lacunas.
TRIAGEM: serviço, titular/usuário, unidade, fornecedor, causa real da interrupção (inadimplemento, emergência, segurança, manutenção, falha técnica), cronologia, aviso e comprovante, débito/vencimento/pagamento, reclamações e resposta, vulnerabilidade e prejuízos. Não concluir ilegalidade simplesmente por não haver dívida: corte técnico/emergencial tem regime distinto. Continuidade22CDC não impede toda suspensão legal.
DIAS: para suspensão por inadimplemento no âmbito legal pertinente, Lei8987art6§4 e Lei13460art5XVI com Lei14015/2020 vedam início na sexta-feira, sábado, domingo, feriado e dia anterior a feriado. Não limitar sexta após14h, nem estender automaticamente vedação a qualquer falha ou intervenção urgente de segurança. Conferir âmbito do prestador e regras setoriais.
VULNERABILIDADE: documentar saúde/equipamento vital e cadastro regulatório; pedir proteção específica conforme risco e norma. Idade/deficiência por si não criam imunidade universal a cobranças/cortes. Registro administrativo é útil, não condição para pedir tutela urgente de proteção à saúde.
PROCESSO: competência depende partes, serviço, objeto, complexidade e regime, não só40SM. Separar JEC estadual,JEF/Fazenda e comum. Restabelecimento é tipicamente tutela satisfativa antecipada; não chamar cautelar só para dispensar requisitos. Probabilidade, perigo e reversibilidade300; pedido incidental ou antecedente com regime próprio303/304 se escolhido, sem automatismo.
PEDIDOS: fixar providência e prazo tecnicamente justificados; distinguir prazo regulatório de religação de prazo judicial. Astreintes536/537 adequadas, proporcionais, prazo e possibilidade de revisão, sem tabela fixaR$500/R$1000 por rito ou objetivo punitivo. Não garantir concessão/horário de decisão. Restituição, materiais e morais somente se pedidos e sustentados, sem dano moral obrigatório. Provar nexo/perdas, evitar duplicidade e enriquecimento, examinar encargos e temporalidade; sem indenização automática por qualquer interrupção.
PROVAS/FOLLOW-UP: faturas/histórico, comprovantes, aviso e recebimento, protocolo/hora, fotos/medidor, documentos técnicos e laudo quando pertinente, prova gastos. Canais administrativos não são requisito universal para ação; não enviar denúncia por simples pedido de minuta. Após decisão, cumprir forma de comunicação/intimação e documentar recebimento; descumprimento permite medidas processuais brasileiras pertinentes, não importar 'contempt of court' nem acusação criminal automática. Preservar dados sensíveis e exposição mínima.

ENERGIA: usar REN ANEEL1000/2021 consolidada e vigente na data do fato, com alterações. Não usar blocos170–220 como se fossem regras de suspensão/recuperação nem atribuir proteção médica ao175 sem conferência. Examinar notificação360, suspensão e religação no capítulo próprio. Aviso por inadimplemento tem antecedência mínima15dias na regra setorial; não aplicar prazo a emergência e todos motivos técnicos indistintamente; conferir conteúdo, meio/prova e hipóteses específicas.
Religação362: suspensão indevida4horas; urgência urbana4/rural8; normal urbana24/rural48, conforme enquadramento, termo inicial e disponibilidade do serviço urgente previstos na norma. Suspensão indevida tem contagem a partir de constatação/comunicação independentemente dia/horário e não é apenas urbana. Não declarar toda religação urbana obrigatória4h, nem confundir esses prazos com prazo judicial. Conferir texto consolidado antes de citar detalhes, pois alterações regulatórias podem afetar aplicação.
FATURAMENTO: distinguir erro de leitura/faturamento imputável à distribuidora, defeito medição e irregularidade imputada ao consumidor. Exigir procedimento, memória de cálculo, histórico, prova técnica, comunicação e oportunidade de contestar; documento unilateral não torna fraude automaticamente provada. Não usar estimativa sem critério como consumo real.
Tema699/STJ: fraude no medidor atribuída ao consumidor exige contraditório/defesa e aviso para corte por recuperação; janela de consumo recuperado90dias anteriores à constatação e corte até90dias após vencimento, nos requisitos da tese. Isso NÃO limita toda dívida recuperável a90dias: cobrança judicial pode abranger anterior, conforme regime/prescrição. Não citar art214 como limite universal.
Súmula412/STJ trata prescrição da repetição de tarifas de água/esgoto, não corte de energia. Separar débito atual de pretérito e dívida de terceiro, verificando hipóteses legais sem cancelar toda cobrança.
SAÍDA: selecionar petição judicial, impugnação administrativa ou minuta de reclamação; fundamentação com artigo exato verificado, cronologia, cálculos rastreáveis, pedido de tutela só se requisitos, mérito delimitado e checklist. Não presumir necessidade de indenização em mera divergência de leitura. Se texto primário não disponível, identificar ponto que exige conferência antes do protocolo em vez de reproduzir numeração incerta.

## Dicas

90dias doTema699 delimitam hipótese de corte por fraude, não toda cobrança retroativa.4h de suspensão indevida não se confunde com religação normal24h urbana/48h rural. Súmula412 não trata corte. Conferir REN1000 consolidada e fatos antes de protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
