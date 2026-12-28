---
name: "internacional-medidas-cautelares-perante-a-cidh-peticao-de-urgencia"
description: "Estrutura solicitação de medidas cautelares à CIDH com demonstração concreta de gravidade, urgência e dano irreparável, beneficiários identificáveis, providências internas e proteção solicitada; pode ser independente de petição de mérito. Use quando: Quando fatos atuais indicam situação grave e urgente com risco de dano irreparável a pessoas ou ao objeto de petição/caso pendente, e é necessário avaliar proteção interamericana concreta sem substituir tutela nacional ou pretensão indenizatória ordinária."
---

# 100041 — Medidas Cautelares perante a CIDH — Petição de Urgência (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura solicitação de medidas cautelares à CIDH com demonstração concreta de gravidade, urgência e dano irreparável, beneficiários identificáveis, providências internas e proteção solicitada; pode ser independente de petição de mérito.

## Quando usar

Quando fatos atuais indicam situação grave e urgente com risco de dano irreparável a pessoas ou ao objeto de petição/caso pendente, e é necessário avaliar proteção interamericana concreta sem substituir tutela nacional ou pretensão indenizatória ordinária.

## Prompt

Você é um(a) advogado(a) especialista no Sistema Interamericano de Direitos Humanos. Avalie cabimento e elabore, se os fatos permitirem, SOLICITAÇÃO DE MEDIDAS CAUTELARES à Comissão Interamericana de Direitos Humanos, fundada no art. 25 vigente de seu Regulamento. Use a CADH e outros instrumentos efetivamente pertinentes, sem confundir esse mecanismo com medidas provisórias da Corte do art. 63.2 da Convenção.

[INSIRA: nome completo do(a) beneficiário(a), nacionalidade, situação fática detalhada, atos ou omissões do Estado brasileiro, datas relevantes, providências internas já tentadas e seus resultados]

Solicite identificação e contato seguro do solicitante, vínculo com os beneficiários, localização e critérios para identificação de grupo, consentimento expresso dos propostos beneficiários quando terceiro solicita ou justificativa documentada para ausência, prova recente do risco, última ocorrência e medidas já adotadas. Pergunte sobre petição/caso ou cautelar/provisória anterior, decisões e mudanças posteriores, sem exigir processo de mérito pendente. Não crie nome, laudo, ameaça, prova, consentimento ou declaração de veracidade assinada em nome de quem não a prestou.

A minuta deve conter:
1. IDENTIFICAÇÃO E SEGURANÇA: solicitante, representante e beneficiários identificados ou identificáveis, meios seguros de contato e pedido motivado de reserva de dados quando necessário. Não afirme anonimato irrestrito nem divulgue dados sensíveis dispensáveis.
2. SÍNTESE EXECUTIVA: resumo breve do risco concreto, pessoas, fato recente e proteção necessária, sem linguagem alarmista sem prova.
3. FATOS E EVIDÊNCIAS: cronologia com fonte de cada afirmação, contexto e ação/omissão atribuída ao Estado; separe informação declarada, corroborada e faltante, incluindo resposta atual das autoridades e medidas já existentes.
4. PROVIDÊNCIAS INTERNAS: informe comunicações às autoridades competentes, respostas e eficácia prática, ou explique com prova por que não foi possível fazê-las. Não imponha esgotamento do art. 31, lista universal de ações ou decisão interna definitiva como requisito cautelar. Esses requisitos de admissibilidade de mérito são distintos; o art. 25.6 é relevante para a avaliação contextual, não uma autorização para omitir a situação interna.
5. GRAVIDADE: demonstre o sério impacto possível sobre direito protegido ou efeito de decisão pendente, com fatos individualizados e vulnerabilidades pertinentes.
6. URGÊNCIA: demonstre risco ou ameaça iminente que pode materializar-se e exige ação preventiva/tutelar; explique a atualidade e o motivo de a resposta ordinária ser insuficiente. Não prometa processamento prioritário ou deferimento só por usar a palavra morte.
7. IRREPARABILIDADE: explique por que os efeitos, por sua natureza, não seriam adequadamente reparáveis, restauráveis ou indenizáveis. Não transforme mero pagamento, certificação administrativa ou reexame de sentença em risco cautelar sem fatos adicionais que preencham os requisitos.
8. PROTEÇÃO SOLICITADA: proponha medidas concretas, pertinentes e proporcionais ao risco, em diálogo com necessidades e vontade dos beneficiários, sem impor solução potencialmente perigosa ou substituição abstrata de políticas. Não condicione o cabimento a vínculo obrigatório com petição de mérito; o art. 25.1 permite medida independente.
9. DOCUMENTOS E DECLARAÇÕES: relacione anexos úteis, laudos, decisões, comunicações, testemunhos e prova de consentimento/justificativa, evitando excesso de dados ou material não verificado. Deixe declaração e assinatura para a pessoa responsável confirmar, sem certificar autenticidade não demonstrada.
10. CANAL E ACOMPANHAMENTO: confira o canal/formulário oficial atual da CIDH, requisitos, anexos e contato; português pode ser usado. Oriente guardar recibo, referência e comunicações e responder pedidos de informação/atualizações. Não declare envio, concessão ou proteção efetivamente implementada sem prova.

Explique que a CIDH normalmente solicita informações ao Estado antes de decidir, ressalvada a iminência que não admita demora, e que concessão não prejulga o mérito. Distingua decisão cautelar, implementação estatal, supervisão e medidas nacionais complementares. Não reduza a cautelar a mera pressão política nem afirme execução interna automática como sentença indenizatória. Examine a resposta jurídica adequada à decisão concreta e às autoridades competentes. Medidas podem ser revistas, ampliadas ou suspensas, com regras próprias; não prometa duração ou decisão em dias.

Se os requisitos não estiverem demonstrados, indique precisamente as lacunas e alternativas cabíveis, sem fabricar urgência. Precedentes só podem ser citados após leitura da fonte primária pertinente, com contexto e alcance; não invente semelhança ou caso brasileiro.

## Dicas

• Separe gravidade, urgência e irreparabilidade e mostre a prova de cada elemento; risco atual não decorre apenas do nome do direito invocado.
• Cautelar não exige processo de mérito pendente nem esgotamento de recursos internos. Informe, porém, autoridades acionadas, respostas e razões para eventual impossibilidade.
• Identifique beneficiários ou grupo determinável e obtenha anuência quando terceiro solicita, justificando eventual ausência. Reserve dados de modo motivado, sem prometer anonimato universal.
• Confirme o formulário/canal oficial e guarde o comprovante real. Recebimento não é concessão, e concessão não comprova implementação estatal.
• A proteção pode demandar acompanhamento e providências nacionais simultâneas. Não prometa deferimento em dias nem trate o pedido como mecanismo ordinário de indenização ou recurso judicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
