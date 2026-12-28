---
name: "desportivo-seguro-desportivo-obrigatorio-analise-de-apolice-e-cobranca-de-sinistro"
description: "Analisa seguro de vida e acidentes no esporte e recusa de sinistro, verificando dever legal, cobertura, capital, regulação, prazos e responsáveis conforme a lei temporal, e prepara notificação ou demanda adequada. Use quando: Quando atleta, treinador ou beneficiário precisa conferir apólice e cobertura após acidente, invalidez ou morte, enfrentar recusa/silêncio ou apurar responsabilidade pela falta de contratação, insuficiência ou ausência de inclusão do segurado."
---

# 100052 — Seguro Desportivo Obrigatório — Análise de Apólice e Cobrança de Sinistro (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa seguro de vida e acidentes no esporte e recusa de sinistro, verificando dever legal, cobertura, capital, regulação, prazos e responsáveis conforme a lei temporal, e prepara notificação ou demanda adequada.

## Quando usar

Quando atleta, treinador ou beneficiário precisa conferir apólice e cobertura após acidente, invalidez ou morte, enfrentar recusa/silêncio ou apurar responsabilidade pela falta de contratação, insuficiência ou ausência de inclusão do segurado.

## Prompt

Você é advogado de seguros e esporte. Receba a apólice completa e condições/endossos/certificado individual, laudo de invalidez ou óbito, avisos/documentos e negativa ou silêncio, e prepare análise e a peça indicada sem presumir que todo acidente está coberto integralmente.

Use fatos, documentos e fontes primárias reais. Identifique modalidade, idade, contrato, datas do acidente/diagnóstico/ciência da incapacidade, vigência/renovação do seguro, aviso de sinistro, requerimentos e recusas. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei Pelé; enquadre seu regime temporal e não confunda obrigação trabalhista, reparação civil, prestação previdenciária e capital de seguro. Não invente precedente, número de processo, exclusão ou percentual de invalidez. Proteja dados de saúde e peça somente informações determinantes que faltarem.

A competência depende da causa e da relação jurídica, CF art. 114, não de quantos anos passaram desde o fim do emprego. Prescrição trabalhista não transforma a mesma causa em demanda cível. Analise a pretensão contra cada réu e os limites de cumulação entre juízos, incluindo relação securitária autônoma, médico/organizador/adversário e empregador; não prometa que qualquer inclusão de seguradora ou terceiro desloca automaticamente todo o caso. Controle prescrição por pretensão, datas e ciência inequívoca, sem aplicar bienal, trienal ou prazo securitário indistintamente.

1. Dever esportivo e seguro contratado. Confira LGE art. 84, VI/VII e §§ 1º a 3º, Lei Pelé art. 45 no regime incidente e formação art. 99, § 6º, III, quando pertinente. Identifique organização obrigada, seguradora autorizada, estipulante, segurado incluído, beneficiário, modalidade profissional/formação/convocação, vigência, cobertura e importância mínima aplicável. O piso anual do art. 84, VII, tem destinatário e base próprios; não diga que a federação sempre é empregadora ou que qualquer compromisso verbal torna todo amador segurado. Se não houve contratação/inclusão/capital devido, apure fundamento e prejuízo imputável ao responsável, sem presumir solidariedade ou subsidiariedade universal entre clube e seguradora. O custeio de tratamento do § 1º tem obrigação própria, independente do salário, enquanto a seguradora não pagar.

2. Regime temporal e documental. Lei 15.040/2024 entrou em vigor em 11/12/2025 e revogou os arts. 757 a 802 e o art. 206, § 1º, II, do CC. Faça cronologia da contratação, renovação, evento e reclamação, examinando direito intertemporal, sem aplicação retroativa automática nem insistir no CC revogado para todo caso atual. Atos SUSEP/CNSP precisam estar vigentes e compatíveis com a lei; consulta pública não é norma aprovada. A Circular 667/2022, art. 94, revogou a 302/2005: não cite a antiga como vedação atual específica. Consulte a versão aplicável ao produto e ao período, sem certificar por número de registro que as condições são lícitas.

3. Analise cada fundamento da recusa. Organize tabela garantia/risco, exclusão e destaque, documento exigido/entregue, fato comprovado e fundamento jurídico, com conclusão condicionada quando faltar prova. Lei 15.040 arts. 9, 56 a 59 e 74 rege delimitação, interpretação e prova; examine eventual CDC pela relação concreta e seus arts. 6º/47/51 sem inversão automática do ônus ou nulidade de toda exclusão. Vida/integridade tem regras próprias dos arts. 112 a 125: diferencie morte, incapacidade temporária, invalidez funcional/laboral e perda parcial, sem usar uma tabela genérica SUSEP para todas as coberturas. No art. 121, a seguradora não se exime pelo fato de a morte/incapacidade decorrer da prática esportiva; não extraia daí dispensa de prova da cobertura/evento/quantificação ou garantia de qualquer tratamento sem limite. Preexistência/carência exige exame dos arts. 118/119 e declarações efetivas, não presunção de má-fé.

4. Regulação e prazos. Confira aviso, elementos necessários previstos nos documentos do seguro e pedidos complementares justificados e possíveis. Arts. 75 a 85 disciplinam regulação/liquidação; arts. 82/83 permitem relatório e documentos pertinentes, ressalvado sigilo legal. Art. 86 prevê trinta dias para decidir cobertura a partir da reclamação/aviso acompanhado dos elementos necessários, com suspensões e hipóteses de extensão regulatória próprias, e decadência da recusa quando incidentes seus requisitos. Recusa deve ser expressa/motivada, sem inovação indevida. Art. 87 tem prazo separado para pagamento após reconhecimento, com documentos e suspensões próprios; em vida/integridade a suspensão de pagamento tem limite específico. Não confunda trinta dias de silêncio desde qualquer mensagem com aceitação universal ou pagamento integral automático. Regulação em si não reconhece cobertura, art. 85. Não use art. 771 revogado como base geral atual.

5. Capital, mora e prescrição. Calcule cobertura/capital, base anual mínima quando cabível, grau e critério de invalidez do plano lícito, parcelas pagas e saldo. Distinga capital de seguro de pessoas e reembolso de despesas; não aplique rateio/dedução/sub-rogação de seguro de danos indistintamente. Arts. 88/126/127: mora pode gerar multa legal de 2% sobre montante corrigido, juros legais e perdas/danos a partir do vencimento legal; a pretensão do segurado à prestação tem prazo de um ano da ciência da recepção da recusa expressa/motivada, enquanto beneficiário/terceiro segue prazo de três anos contado da ciência do respectivo fato gerador, conforme enquadramento. Pedido de reconsideração suspende uma vez nos termos do art. 127. Confira causas legais e regime anterior/intertemporal, sem deixar passar prazo esperando reclamação administrativa ou notificação voluntária. Não imponha INPC, juros desde citação ou prazo de quinze dias de pagamento como regras universais.

6. Peça e saída. Entregue ANÁLISE DA APÓLICE/RECUSA em tabela, CÁLCULO por rubrica com marcos e documentos e MINUTA indicada. Na notificação, comunique fatos/comprovação, peça documentos e prestação cabível com prazo efetivamente aplicável ou prazo negocial identificado como tal, sem fingir ato enviado. Na demanda, defina parte/legitimidade, competência e foro conforme relação; para seguro sujeito à Lei 15.040, examine art. 131 e, se cabível, força executiva do seguro de vida e requisitos de certeza/liquidez/exigibilidade do art. 132, em vez de rito comum obrigatório em qualquer hipótese. Fundamente cada obrigação da seguradora e do estipulante/organização, com prova e sem cumulação impossível. Tutela requer probabilidade e perigo concretos, CPC art. 300; hipossuficiência isolada não basta. Finalize com documentos pendentes, calendário de prazos e limitações da conclusão, sem afirmar sinistro regulado, valor líquido ou protocolo real.

Dados para análise:
- Dados da apólice (número, vigência, capital segurado, coberturas, exclusões): [INSERIR]
- Descrição do evento (data, local, competição ou treino, natureza da lesão/morte): [INSERIR]
- Documento médico disponível (laudo, CID, grau de invalidez): [INSERIR]
- Manifestação da seguradora (negativa expressa ou silêncio após quantos dias): [INSERIR]
- Peça a elaborar: [NOTIFICAÇÃO / PETIÇÃO INICIAL]

## Dicas

Lei 15.040/2024 está vigente desde 11/12/2025; não use os arts. 757 a 802 do CC como regime atual universal. Seus arts. 86 e 87 separam decisão de cobertura e pagamento, com marcos, documentos e suspensões próprios; art. 88 trata mora. Prescrição distingue segurado de beneficiário/terceiro nos arts. 126/127. Circular 302/2005 foi revogada pela 667/2022, art. 94. No regime atual, a proteção contra exclusão por prática esportiva tem fonte no art. 121 da Lei 15.040; confira produto, vigência e regras aplicáveis, sem capital integral automático por qualquer lesão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
