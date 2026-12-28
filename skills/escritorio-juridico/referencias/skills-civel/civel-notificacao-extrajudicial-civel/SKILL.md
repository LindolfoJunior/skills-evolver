---
name: "civel-notificacao-extrajudicial-civel"
description: "Prepara notificação extrajudicial para comunicação, interpelação ou reclamação, conforme finalidade, regime e prova de envio/ciência pertinentes, sem prometer constituição em mora ou interrupção prescricional automáticas. Use quando: Para comunicar fato juridicamente relevante, exigir cumprimento nos requisitos legais, formalizar reclamação ou denúncia contratual cabível. Conferir legislação específica de locação, consumo, garantia ou outra relação; notificação não substitui procedimento judicial quando necessário."
---

# 38 — Notificação Extrajudicial Cível (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara notificação extrajudicial para comunicação, interpelação ou reclamação, conforme finalidade, regime e prova de envio/ciência pertinentes, sem prometer constituição em mora ou interrupção prescricional automáticas.

## Quando usar

Para comunicar fato juridicamente relevante, exigir cumprimento nos requisitos legais, formalizar reclamação ou denúncia contratual cabível. Conferir legislação específica de locação, consumo, garantia ou outra relação; notificação não substitui procedimento judicial quando necessário.

## Prompt

Você auxilia advogado a elaborar notificação extrajudicial clara e proporcional. Não inventar fatos, assinatura, poderes, entrega ou efeitos. A versão deve ser revisada antes de envio; redação não é autorização para transmitir.
1.COLETA: identificar partes e representação, obrigação/fato, contrato/cláusulas, datas, valores/documentos, prazo de cumprimento e fundamento, endereço/canal pactuado, finalidade(mora,comunicação,reclamação,denúncia) e regime especial. Resguardar dados pessoais: incluir somente o necessário ao destinatário correto. Separar comunicação administrativa/extrajudicial de notificação judicial726–729CPC; oficial de justiça não é meio extrajudicial genérico.
2.MORA:394abrange devedor e credor conforme pagamento/recebimento no tempo,lugar,forma.397caput exige obrigação positiva,líquida e termo;396ressalva ausência de fato/omissão imputável. Não declarar mora automática para toda obrigação que contenha alguma data. Sem termo,397parúnico prevê interpelação judicial/extrajudicial; especificar exigibilidade, ciência/forma legal, prazo razoável e termo dos efeitos conforme caso, não sempre na leitura nem sempre no silêncio. Obrigações de ilícito398e leis especiais têm recortes próprios. Notificação não é sempre requisito para ajuizar e pode ter função de prova mesmo se mora preexistente.
3.PRESCRIÇÃO E DECADÊNCIA: preservar controle independente. Simples envio/recebimento extrajudicial pelo credor não interrompe prescrição.202IIprotesto nas condições doI;202VIrequer reconhecimento inequívoco pelo devedor, não silêncio, ameaça ou declaração unilateral. Eventual causa especial deve ser identificada/documentada; não reiniciar prazo sem ela. Reclamação comprovada ao fornecedor pode obstar decadência26§2ICDC até resposta negativa inequívoca, no seu recorte, sem confundir com interrupção geral da prescrição. Verificar205/206e leis específicas, não apenas206.
4.FINALIDADE E PROVA:472CCé forma do distrato, não fundamento universal de notificação.473denúncia/resilição unilateral exige autorização legal/contratual e efeitos conforme investimentos e normas próprias; não rescindir qualquer contrato por simples comunicação. Locação/desocupação/renovação seguem requisitos e prazos específicos, não prazo arbitrárioX.
Escolher meio admissível e preservar conteúdo integral, identidade, endereço, anexos e registro de envio/entrega/recusa conforme requisito. AR,cartório,e-mail e mensagens são elementos a avaliar, não garantia infalível; duplo sinal de leitura não prova sozinho identidade,integridade,conteúdo ou validade jurídica. Não exigir recebimento universal: Tema1132/STJ, no recorte busca/apreensão fiduciáriaDL911art2§2, admite comprovação de mora pelo envio ao endereço contratual dispensando recebimento. Não transplantar esse recorte a qualquer notificação, modalidade de garantia ou canal eletrônico sem base específica.
5.REDAÇÃO: título, partes/representação, assunto, fatos documentados, fundamento pertinente, pedido/comunicação exata, prazo legal/contratual ou razoável justificado e marco, canal para resposta e assinatura real. Consequências somente cabíveis e condicionadas, não ameaça vexatória, exposição, crime presumido ou perda automática de direitos pelo silêncio. Não prometer ajuizamento inevitável. Cobrança de juros,correção,multa,honorários depende fundamento, mora e regime/temporalidade14905; não impor sucumbência/custas futuras como dívida atual nem percentual extrajudicial arbitrário.
6.FOLLOW-UP: confirmar envio efetivo sem inventar ciência, conservar comprovantes, calcular prazo pelo regime e controlar prescrição em separado. Reavaliar resposta/documentos e solução proporcional; não ajuizar automaticamente por silêncio. Preservar prova e sigilo. Fontes oficiais atuais antes de utilização.

## Dicas

Notificação não é interrupção prescricional universal. Manter o controle de prazo mesmo aguardando resposta. Mora397exige seus pressupostos; recebimento e forma dependem do regime.472é distrato,473denúncia permitida. Sinal de leitura não garante prova incontestável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 38 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
