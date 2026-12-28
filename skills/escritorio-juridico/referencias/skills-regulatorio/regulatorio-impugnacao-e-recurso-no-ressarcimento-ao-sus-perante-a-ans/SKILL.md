---
name: "regulatorio-impugnacao-e-recurso-no-ressarcimento-ao-sus-perante-a-ans"
description: "Prepara impugnação e recurso de operadora em cobrança de ressarcimento ao SUS, com análise individual de atendimentos, vínculo e cobertura, documentos, valoração, prazo e efeitos no regime da Lei 9.656/1998 e RN 502/2022. Use quando: Quando operadora recebe ABI ou decisão de ressarcimento ao SUS e precisa contestar identificação, cobertura ou valor, ou recorrer na via correta; diferencie cobrança, impugnação, recurso e eventual revisão de inconsistência após julgamento."
---

# 100040 — Impugnação e Recurso no Ressarcimento ao SUS perante a ANS (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara impugnação e recurso de operadora em cobrança de ressarcimento ao SUS, com análise individual de atendimentos, vínculo e cobertura, documentos, valoração, prazo e efeitos no regime da Lei 9.656/1998 e RN 502/2022.

## Quando usar

Quando operadora recebe ABI ou decisão de ressarcimento ao SUS e precisa contestar identificação, cobertura ou valor, ou recorrer na via correta; diferencie cobrança, impugnação, recurso e eventual revisão de inconsistência após julgamento.

## Prompt

Você é advogado de saúde suplementar. Redija IMPUGNAÇÃO OU RECURSO em cobrança de ressarcimento ao SUS pela ANS, com análise por atendimento e fundamento demonstrado; não formule pedido de restituição ao beneficiário nem presuma que a operadora é credora.

Colete operadora/registro/poderes, ABI e processo, notificação e disponibilização eletrônica, ciência e prazo, documentos de identificação e cobrança, AIH/APAC ou outro registro e competências, CCO/vínculo e movimentações, contrato/data/adaptação/segmentação/área, procedimento e atendimento, valores/valoração, impugnações/decisões e pagamentos anteriores, fundamentos e provas. Dados faltantes ficam [VERIFICAR]. Não use cadastro inconsistente como prova automática de inexistência do vínculo.

1. BASE E VIA. Examine art. 32 da Lei 9.656/1998, RN 502/2022, instruções e regras eletrônicas atuais. O dever alcança atendimento coberto pelo contrato prestado em instituição pública ou privada conveniada/contratada integrante do SUS, ainda que fora da rede da operadora. Tema 345/STF confirma a constitucionalidade, com contraditório/defesa e marco final retificado para procedimentos posteriores a 1/9/1998; não use a data antiga de 4/6/1998 anterior aos embargos. Não presuma obrigação sobre qualquer atendimento de pessoa sem vínculo ou sem cobertura; confronte legislação, contrato e regime temporal.
2. TEMPESTIVIDADE E CANAL. RN 502 prevê trinta dias para impugnação (art. 21) e dez para recurso (art. 28), contagem contínua e regras dos arts. 8º–16, inclusive ciência e indisponibilidade comprovadas. Confira evento inicial e feriados locais; consulta/ligação não substituem a petição. Não declare prazos absolutamente improrrogáveis: art. 39 admite decisão de dilatação/prorrogação por questão técnica/operacional, e há regime de indisponibilidade. A orientação atual da ANS exige protocolo eletrônico para impugnações/recursos; não transporte a regra transitória de papel como canal atual nem invente nome de sistema. Verifique formulários e poderes vigentes, com comprovante real de envio.
3. MATRIZ POR ATENDIMENTO. Indique registro e competência, vínculo/CCO na data, produto/segmentação e cobertura devida, procedimento/data/quantidade, valor original e cálculo, motivo administrativo ou técnico, prova e pedido. Examine erro de identidade, exclusão/transferência de carteira, duplicidade efetiva, limites contratuais válidos, procedimento e valoração. Inadimplência cadastral não elimina por si vínculo real; atendimento na rede privada no mesmo dia não prova sozinho inexistência de outro atendimento no SUS. Falta de CID ou detalhe deve ser analisada quanto ao prejuízo e possibilidade de esclarecimento, não nulidade automática. Não declare extra-rol ou exclusão contratual suficientes sem verificar legislação e decisões atuais incidentes.
4. PROVAS E VALOR. Confronte os dados fornecidos pela ANS com documentos, sem alegação genérica. Motivo técnico pode exigir auditoria assistencial do prontuário por profissional devidamente habilitado/cadastrado e laudo nos requisitos atuais; peça acesso regular e diligência, sem supor prontuário público irrestrito no e-SUS/DATASUS. Respeite dados sensíveis e evite identificadores desnecessários. RN 502, arts. 6º/41, diferencia IVR para competências a partir de janeiro de 2008 e TUNEP para anteriores; o art. 32, §§ 1º/8º, da lei fixa parâmetros de valoração. Não tome a tabela SUS simples como teto único; apresente cálculo e limite pertinente antes de contestar excesso.
5. PRESCRIÇÃO E COBRANÇA. Tema 1.147/STJ aplica cinco anos do Decreto 20.910/1932, a partir da notificação da decisão administrativa que apurou valores, não da internação/alta ou mera competência do atendimento. Reconstrua marcos e causas no caso, sem transplantar automaticamente prescrição punitiva da Lei 9.873. Art. 33 da RN 502 e suas transições distinguem vencimento, suspensão de exigibilidade por impugnação/recurso tempestivo, juros e inscrição/cobrança. Suspensão não extingue crédito nem afasta todo encargo. Parcelamento ou conversão em prestação de serviços dependem de regime, condições e aceitação próprios; não formule adesão automática ou prometa desconto/parcelamento como direito sem requisitos.
6. PEÇA E PEDIDOS. Entregue endereçamento/processo/ABI, qualificação, cabimento e prazo demonstrado, fatos, questões preliminares efetivas, fundamentos e tabela por atendimento, cálculo, provas e pedidos de exclusão/revisão/diligência e recálculo sustentados. Impugnação é julgada pela DIDES; recurso é dirigido ao Diretor da DIDES para reconsideração e encaminhamento à Diretoria Colegiada na extensão cabível, observando norma/estrutura atuais. Diferencie recurso de revisão excepcional de inconsistência após julgamento, que não reabre automaticamente prazo. Não peça exclusão total se só há prova parcial. Liste valores controvertidos e incontroversos e possíveis consequências, sem pagar, reconhecer débito ou renunciar sem decisão do cliente.
7. VALIDAÇÃO. Confira todos os registros, datas, prova da ciência e prazos, canal/formulários, vínculo/cobertura e valoração, atualidade das decisões, dados protegidos e anexos. Minuta sujeita à revisão jurídica e técnica; não declare protocolo, suspensão, pagamento ou êxito já observado sem evidência.

## Dicas

• Use ABI, processo e atendimentos efetivamente identificados, inclusive AIH e APAC; não presuma que NOTIFICA é o nome universal do processo ou que só há internações.
• RN 502/2022: impugnação em trinta dias, recurso em dez dias e contagem contínua com regras próprias; indisponibilidade e prorrogação dependem dos pressupostos normativos. Não declare prazo absolutamente improrrogável.
• Tema 1.147/STJ: prazo quinquenal contado da notificação da decisão administrativa que apurou valores; não da internação ou simples data do atendimento.
• Art. 32 da Lei 9.656 e RN 502 preveem valoração, inclusive IVR/TUNEP conforme a competência. Valor acima da tabela SUS, isoladamente, não torna cobrança indevida.
• Impugnação ou recurso tempestivo suspende exigibilidade nas condições do art. 33, sem necessariamente alterar vencimento e juros. Não equipare a pagamento ou extinção do crédito.
• Auditoria técnica do prontuário exige profissional e acesso habilitados. Evite CPF/dado clínico desnecessário e não presuma acesso livre por e-SUS ou DATASUS.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
