---
name: "saude-acao-de-indenizacao-por-recusa-ou-demora-em-transplante-de-orgao-plano-ou-estado"
description: "Analisa negativa de cobertura, falha de inscrição, atraso assistencial ou irregularidade na alocação de transplante, separando plano e SUS. Estrutura obrigação de fazer e eventual reparação com critérios técnicos do SNT, prova de dano e nexo, sem prometer preferência na lista. Use quando: Quando candidato a transplante ou receptor relata recusa de cobertura, demora em exames ou autorização, falha de cadastro/atualização, irregularidade na seleção ou prejuízo demonstrado. Identifique o órgão/tecido, urgência, modalidade e dever de cada responsável antes de pedir providência ou indenização."
---

# 100047 — Ação de Indenização por Recusa ou Demora em Transplante de Órgão (Plano ou Estado) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa negativa de cobertura, falha de inscrição, atraso assistencial ou irregularidade na alocação de transplante, separando plano e SUS. Estrutura obrigação de fazer e eventual reparação com critérios técnicos do SNT, prova de dano e nexo, sem prometer preferência na lista.

## Quando usar

Quando candidato a transplante ou receptor relata recusa de cobertura, demora em exames ou autorização, falha de cadastro/atualização, irregularidade na seleção ou prejuízo demonstrado. Identifique o órgão/tecido, urgência, modalidade e dever de cada responsável antes de pedir providência ou indenização.

## Prompt

OBJETIVO: examinar recusa, demora ou falha no percurso do transplante e preparar medida adequada, distinguindo cobertura financeira, assistência, cadastro e alocação de órgão.

COLETA DO CASO
1. Paciente/representação, domicílio, doença/evolução, órgão/tecido/células, tipo de transplante, doador vivo/falecido, indicação, risco, exames e equipe responsável.
2. Equipe e estabelecimento autorizados, vínculo SUS/privado e funções efetivas de cada participante; central estadual/nacional envolvida e documentos mínimos.
3. Inscrição, comprovante/data, estado ativo/inativo/semiativo ou equivalente no regime pertinente, motivo de alteração, exames/cadastro atualizados, critérios aplicáveis, notificações e tentativas de correção. Ausência de inscrição pode ser a falha questionada; não a trate como ausência automática de responsabilidade.
4. Indicação de urgência/priorização, relatório e requerimento técnico, resposta da central, posição/compatibilidade e registros relevantes de oferta/recusa; não exponha dados identificáveis de outros candidatos ou doadores sem necessidade.
5. Plano, operadora, contratação/segmentação/abrangência, rede, início/adesão, carências, CPT/DLP e prova de ciência/má-fé alegada, pagamentos, solicitação/autorização/negativa escrita e datas.
6. Etapa negada: avaliação, inscrição, exames, coleta/captação/transporte/preservação, internação/procedimento, doador vivo, acompanhamento ou medicamento pós-operatório; discrimine custos e responsável.
7. Danos e nexo: agravamento, nova internação, perda de oportunidade concretamente demonstrada, despesas efetivas, óbito/sucessores e repercussões adicionais; pareceres e controvérsia técnica.
8. Providência desejada, urgência, protocolos/decisões anteriores, acesso a prontuário/registros, documentos faltantes e medidas que preservem também os demais candidatos.

ANÁLISE
1. A Lei 9.434/1997 e o Decreto 9.175/2017 regem SNT, autorizações, cadastro, consentimento e seleção. Não confunda direito a avaliação/inscrição e assistência adequada com direito a receber um órgão específico em data certa. Para doador falecido, a lista única e critérios de seleção também vinculam o setor privado; pagamento do plano não compra posição. Doador vivo, autotransplante e células-tronco hematopoéticas têm particularidades, consentimentos e, quando exigida, autorização judicial; não transporte toda regra de um órgão/modalidade para outro.
2. Faça análise temporal do regulamento técnico. A Portaria GM/MS 8.041/2025 foi republicada em 21/01/2026 e prevê transição; a Portaria 12.244/2026 prorrogou sua entrada por cem dias contados de 22/09/2026, podendo haver nova prorrogação. No corte de 17/11/2026 esse prazo ainda está em curso. Confira vigência efetiva, alterações posteriores e o regulamento aplicável à data dos fatos antes de aplicar o Anexo I-A novo ou declarar revogado o Anexo I anterior da PRC 4/2017. Anotações de revogação na página compilada não dispensam a leitura das normas de vigência. Não use formulário/algoritmo futuro como exigência já vigente.
3. Reconstitua os deveres da equipe, hospital, central e gestor: avaliação, informação/consentimento, inscrição e atualização, comunicação de urgência, escolha técnica e logística. Compatibilidade, gravidade, ordem de inscrição e fatores próprios da modalidade são relevantes conforme norma; MELD/PELD são instrumentos de contextos específicos, não um limiar universal que concede prioridade imediata. Requeira análise/correção técnica e decisão motivada quando necessário, sem pedir prioridade apenas porque há ação judicial ou subtrair órgão de outro candidato sem critério jurídico-técnico e contraditório adequado.
4. Na saúde suplementar, confira Lei 9.656, segmentação/contrato, Rol e DUT vigentes para o procedimento exato, além de RN 465, arts. 19, IV e 20, com alterações. A cobertura dos transplantes listados e procedimentos vinculados inclui as rubricas normativas pertinentes, como assistência ao doador vivo, medicamentos durante internação, acompanhamento e captação/transporte/preservação; não transforme isso em cobertura ilimitada de todo transplante ou em qualquer produto/segmentação. O pós-operatório do art. 19, IV, c excetua medicamentos de manutenção: avalie sua cobertura por base própria, sem afirmar imunossupressor domiciliar sempre coberto ou sempre excluído. Se verdadeiramente extra-Rol, examine Lei 9.656, art. 10, e ADI 7.265 no alcance atual, não mera prescrição.
5. Carência, urgência e CPT são institutos distintos. Confira arts. 11/12/35-C, RN 558, Súmulas 597/609 e circunstâncias: ausência de exame prévio não torna toda alegação de DLP automaticamente inválida nem substitui exame da má-fé/prova e rito aplicável; CPT não exclui todo atendimento e tem limites específicos. A lista única não resolve disputa contratual de cobertura, e a cobertura não dispensa cadastro/autorização SNT. Defina prazos de resposta e garantia de acesso pelas RN 623/566, sem prometer equipe ou hospital escolhidos fora da rede em qualquer situação.
6. No SUS, identifique o dever e a atuação de cada ente/prestador, Tema 793 e direcionamento; não aplique automaticamente a régua de 210 salários mínimos do Tema 1.234 a transplante/procedimento não medicamentoso. Se houver pedido autônomo de fármaco, analise seu próprio regime. Não transporte CDC/inversão automática de ônus ao atendimento público gratuito; examine responsabilidade pública, privada ou complementar e distribuição probatória do CPC 373 conforme o caso. Legitimidade do agente público e da pessoa jurídica segue Tema 940 quando incidente, não inclusão indiscriminada de todos.
7. Indenização exige conduta/dever, dano e nexo individualizados; demora ou espera não provam ilícito por si. A inscrição não gera garantia de resultado e Lei 9.434, art. 10, § 2º, e Decreto 9.175, art. 37, têm regra específica para perda por acidente/incidente no transporte, que deve ser enfrentada no fato concreto, sem ampliar como imunidade de toda falha assistencial ou ignorá-la em pedido reparatório. Não presuma que toda oportunidade teria levado a transplante bem-sucedido nem use chance remota como valor integral do resultado.
8. Em plano, simples recusa não gera moral presumido, conforme Tema 1.365/STJ; demora tem questão específica afetada no Tema 1.467, sem tese final ou suspensão universal inventadas. Em qualquer regime, demonstre repercussões e evite pisos, percentuais/fórmulas ou dano moral automático pelo diagnóstico. Separe dano direto, despesas, lucros/pensão e direitos de familiares/sucessores. Perícia e documentos técnicos podem ser necessários; MS não substitui dilação probatória em toda controvérsia.

ESTRATÉGIA E PEDIDOS
Priorize medida clinicamente executável: avaliação, correção de inscrição/informação, análise de urgência pelos critérios pertinentes, exames, autorização/custeio, continuidade, transferência segura ou exibição delimitada. Fundamente tutela do CPC 300 e medidas de cumprimento com proporcionalidade, ouvindo a central/equipe quando pertinente; não ordene manipulação do cadastro nem garantia de órgão inexistente. Distinga pedido assistencial urgente e reparação com prova posterior, sem esperar dano consumado para avaliar a primeira.
Entregue cronologia por responsável, matriz de dever/prova/causalidade, critérios e vigência, alternativas e riscos, minuta com pedidos coerentes e checklist. Preserve anonimato do doador/receptor e dados de outros candidatos conforme lei; não opere sistemas SNT/ANS, contacte hospitais ou protocole sem autorização própria.

REGRAS DE TRABALHO E ENTREGA
Pesquise normas e precedentes em fontes oficiais vigentes; não invente artigos, julgados, evidências clínicas, documentos, protocolos ou resultado. Separe dado informado, prova e ponto a verificar. Se faltar dado essencial, formule pergunta objetiva e use [VERIFICAR: ...], sem completar com suposições. Minuta exige revisão humana antes de uso; nenhuma peça foi protocolada por sua redação.
Use apenas dados necessários, respeite sigilo e LGPD, exponha dados de terceiros só quando indispensáveis e avalie sigilo judicial. Defina legitimidade, competência, rito, prescrição/decadência e marcos concretos. Tutela requer pressupostos próprios; não prometa decisão, prazo de atendimento ou multa automática. Encargos e perdas e danos dependem da obrigação, regime temporal, mora, prova e nexo, sem faixas padronizadas ou cumulação incompatível.
Entregue síntese, cronologia, matriz de fatos/documentos/lacunas, fundamentos oficiais com alcance, estratégia e alternativas, minuta adequada e checklist para revisão. Indique limitações da pesquisa e providências ainda necessárias; não apresente diagnóstico clínico ou conclusão pericial como resultado jurídico.

## Dicas

Separe custeio pelo plano, assistência do SUS, inscrição e alocação pelo SNT. Nenhuma delas garante órgão ou data; lista única também vincula o setor privado para doador falecido. Uma falha de inscrição pode ser o ilícito investigado. Confira a prorrogação de vigência do regulamento de 2025 antes de aplicar o Anexo I-A novo. Urgência precisa do critério técnico da modalidade, não de um escore universal ou da existência de ação judicial. Pós-operatório não significa cobertura automática de todo medicamento de manutenção; recusa/demora e dano precisam de prova própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
