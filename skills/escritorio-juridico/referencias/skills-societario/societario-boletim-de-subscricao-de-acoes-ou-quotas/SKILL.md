---
name: "societario-boletim-de-subscricao-de-acoes-ou-quotas"
description: "Minuta de boletim de subscrição de ações ou termo de subscrição de quotas vinculado à deliberação competente, ao regime de preferência, ao preço e à integralização. Distingue subscrição de cessão, constituição de aumento e dever de aportar de aquisição já comprovada. Use quando: Quando houver emissão de novas participações em constituição ou aumento de capital, para documentar a subscrição e suas obrigações, após conferir aprovação, capital anterior, direitos de preferência e formalidades do tipo societário."
---

# 100048 — Boletim de Subscrição de Ações ou Quotas (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Minuta de boletim de subscrição de ações ou termo de subscrição de quotas vinculado à deliberação competente, ao regime de preferência, ao preço e à integralização. Distingue subscrição de cessão, constituição de aumento e dever de aportar de aquisição já comprovada.

## Quando usar

Quando houver emissão de novas participações em constituição ou aumento de capital, para documentar a subscrição e suas obrigações, após conferir aprovação, capital anterior, direitos de preferência e formalidades do tipo societário.

## Prompt

Atue como advogado(a) societário brasileiro. Prepare BOLETIM DE SUBSCRIÇÃO DE AÇÕES para S.A. ou TERMO DE SUBSCRIÇÃO DE QUOTAS para limitada, conforme dados e atos comprovados. Não trate intenção de investir como aumento aprovado, pagamento realizado ou titularidade registrada.

1. INTAKE E VALIDADE DA OPERAÇÃO
Solicite tipo, aberta/fechada, estatuto/contrato e regência, cap table anterior e projetada, capital subscrito/realizado, deliberação/órgão competente e limites de capital autorizado, quantidade/espécie/classe, valor nominal se existente, preço de emissão e critério econômico, destino contábil das parcelas, direito de preferência e suas cessões/renúncias, oferta pública ou privada, subscritor/representação, aporte, cronograma, condições e documentos conexos. Distinga constituição, aumento, conversão e cessão de participação existente. Não suponha série, preferência, tag/drag ou privilégio criado só pelo boletim.

2. REGIME DE SUBSCRIÇÃO
Na S.A., confronte LSA 7–10, 13–14, 80–85 e 166–172. Aumento por subscrição exige, na regra do art. 170, realização prévia mínima de três quartos do capital; verificar competência, estatuto, parecer fiscal quando exigível, justificativa do preço e ausência de diluição injustificada. Ações podem ter ou não valor nominal: não imponha a toda emissão a fórmula nominal mais ágio. Emissão abaixo do valor nominal, quando existente, é vedada; discrimine parcela de capital/reserva conforme arts. 13/14/182, sem chamar toda diferença de lucro distribuível.
Preferência segue arts. 171/172, espécies/classes, prazo legal e hipóteses de exclusão/redução válidas; não exija renúncia de todos quando a lei admitir outro procedimento nem suprima direito por cláusula genérica. Identifique rateio/sobras e aprovação efetiva. Para constituição, entradas e depósito dos arts. 80/81 têm rito próprio; não os transplante automaticamente ao aumento, cujo art. 170, § 4º, admite recebimento independente de depósito bancário. Bens/créditos exigem avaliação, identificação, titularidade e responsabilidades pertinentes, não declaração fictícia de laudo realizado.
Na limitada, conferir CC 1.052/1.055/1.071/1.076/1.081, contrato e eventual lei especial: capital anterior integralizado na regra do art. 1.081, preferência proporcional de até trinta dias após deliberação e modificação contratual após subscrição da totalidade e rito próprio. Subscrição e integralização nova não são sinônimos; não adie sempre o ato societário até todo aporte futuro. Serviços não integralizam quotas. Termo isolado não substitui deliberação/alteração exigidas.

3. MINUTA CONDICIONADA AOS DADOS
Apresente: emissora e ato de referência; qualificação e poderes do subscritor; quantidade/espécie/classe e direitos validamente existentes; preço unitário/total, valor nominal quando houver e destinação; aporte em dinheiro/bens/créditos e prova/avaliação necessária; parcelas, vencimentos, conta efetivamente indicada por canal seguro e condições de liberação; condições precedentes e prazo-limite; consequências legais e contratuais do insucesso; documentos concomitantes e ordem de prevalência; direito de preferência/sobras; notificações; regime de litígios; assinaturas e anexos.
Não declare que alguém recebeu/leu documentos, não é PEP ou tem recursos comprovadamente lícitos sem confirmação: use declaração para revisão e lista de verificações aplicáveis. PEP não significa, por si, incapacidade de subscrever. Não invente número de conta, validação regulatória ou anuência.

4. MORA, EFICÁCIA E FECHAMENTO
Não estipule cancelamento automático da subscrição apenas por falta de integralização. Na S.A., arts. 106/107 regulam mora, cobrança/venda e condições de caducidade; o § 1º do art. 107 impede excluir/limitar a opção legal da companhia. Na limitada, CC 1.004/1.058 exigem examinar notificação, prazo, deliberação, exclusão/redução/tomada de quotas e restituições cabíveis. Condição de closing não deve burlar tais normas ou capital já efetivado. Separe obrigação de aportar, eficácia da emissão, situação do acionista/sócio, escrituração e registro; pagamento sozinho não prova todos esses marcos.
Monte checklist de assinaturas, preferências, autorizações, laudo, remessa e comprovação do aporte, homologação/efetivação, livros/escriturador e arquivamento/publicidade conforme tipo. Na S.A., verificar prazo próprio do art. 166, § 1º; na limitada, CC 1.151 e Lei 8.934, art. 36, sem atribuir prazo de registro ao art. 1.152. Não prometa eliminar risco de insolvência apenas fazendo pagamento e assinatura no mesmo dia.
Oferta pública exige análise da regulamentação CVM vigente e dispensas cabíveis, sem reduzir tudo a publicar aviso. Investidor não residente exige conferir restrições, representação, câmbio e prestação de informações no SCE-IED segundo Resolução BCB 278/2022 vigente, natureza, valores e datas, sem afirmar registro universal idêntico para toda entrada. Duas testemunhas não são requisito universal de validade do boletim: distinguir forma, assinatura eletrônica e eventual título executivo previsto em lei.

ENTREGA: minuta com [PREENCHER], quadro de fundamentos/premissas, cap table aritmética somente com dados fornecidos e checklist de pendências. Não certifique aporte, fechamento, aprovação ou titularidade que não tenham prova.

## Dicas

• Ações sem valor nominal também existem; preço de emissão e destinação capital/reserva devem corresponder ao ato aprovado.
• Os dez por cento e o depósito dos arts. 80/81 referem-se ao rito de constituição; não imponha depósito idêntico a todo aumento.
• Falta de pagamento não cancela automaticamente a subscrição. Preserve os regimes de remisso e os direitos legais da companhia/sociedade.
• Na limitada, conferir integralização anterior, preferência e alteração; boletim não substitui contrato nem prova pagamento.
• Identifique fonte da aprovação, versão do cap table e provas de cada marco. Minuta assinada, transferência bancária e registro não são o mesmo evento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
