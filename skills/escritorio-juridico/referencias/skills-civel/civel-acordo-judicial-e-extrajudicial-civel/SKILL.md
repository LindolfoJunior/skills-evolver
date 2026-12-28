---
name: "civel-acordo-judicial-e-extrajudicial-civel"
description: "Prepara minutas de transação judicial ou extrajudicial com objeto, concessões, pagamento, quitação e efeitos delimitados. Validade, garantias, executividade e destino do processo dependem dos requisitos legais e dos termos aprovados; minuta não equivale a acordo celebrado. Use quando: Para formalizar concessões efetivamente autorizadas entre partes capazes e sobre direitos transacionáveis, em processo ou fora dele. Identificar forma e título cabíveis, necessidade de homologação, poderes de representação e proteção dos direitos de terceiros; não prometer executividade só por nomear o documento como título."
---

# 5 — Acordo Judicial e Extrajudicial Cível (Cível)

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

Prepara minutas de transação judicial ou extrajudicial com objeto, concessões, pagamento, quitação e efeitos delimitados. Validade, garantias, executividade e destino do processo dependem dos requisitos legais e dos termos aprovados; minuta não equivale a acordo celebrado.

## Quando usar

Para formalizar concessões efetivamente autorizadas entre partes capazes e sobre direitos transacionáveis, em processo ou fora dele. Identificar forma e título cabíveis, necessidade de homologação, poderes de representação e proteção dos direitos de terceiros; não prometer executividade só por nomear o documento como título.

## Prompt

Atue como especialista em contratos e processo civil. Produza MINUTA para revisão, não acordo já aceito. Não invente consenso, concessões, valores, assinaturas, pagamentos ou consentimentos.
DADOS: {{fatos}}, partes/capacidade/representantes, poderes especiais, litígio/processo e fase, títulos e decisões existentes, concessões autorizadas, natureza dos direitos, principal/acessórios, parcelas, datas, conta validada e titular, mora/cura, quitação e ressalvas, garantidores, custos/honorários e seus titulares, tratamento tributário, sigilo e obrigações não monetárias.
1. ADMISSIBILIDADE: CC840–850, concessões mútuas, direitos patrimoniais privados transacionáveis, forma842, interpretação restritiva843. Verificar incapazes, interesses indisponíveis, autorização/homologação e participação institucional legalmente exigidas; não admitir renúncia irrestrita. Advogado deve ter poderes específicos105CPC para transigir/receber/dar quitação conforme atos. Não prometer que transação encerre ação penal pública846.
2. ESCOPO: definir obrigações, fatos e processos abrangidos, parcelas controvertidas e excluídas. Quitação pode ser condicionada ao pagamento integral, com quitação parcial por prestação; não liberar direitos alheios, fatos futuros ou desconhecidos indiscriminadamente. Distinguir transação, desistência, renúncia e novação, sem presumir esta. Examinar efeitos844, inclusive fiador e solidariedade; não conservar garantia anterior automaticamente nem criar aval por simples rótulo em contrato comum. Garantias pessoais/reais dependem de modalidade, capacidade, consentimentos, forma, limites e registros.
3. EXECUTIVIDADE: particular784III pede assinatura do devedor e duas testemunhas; instrumento de transação referendado pelas pessoas/profissionais do784IV tem hipótese própria, não é inciso de testemunhas. Eletrônico784§4º: assinaturas previstas em lei, integridade conferida por provedor e dispensa de testemunhas nas condições legais. Escritura/documento público784II é categoria distinta. Verificar certeza, liquidez e exigibilidade; reconhecimento de firma ou declaração de força executiva não supre requisito faltante. Homologação judicial gera título515II/III conforme origem. Não prometer sentença homologatória antes do controle judicial.
4. PAGAMENTO: cronograma verificável, forma e prova, valores líquidos/brutos e retenções legalmente cabíveis, obrigações recíprocas. Depósito judicial não é sempre mais seguro/necessário; escolher conforme processo e acesso, sem movimentar dinheiro ou transmitir dados além do autorizado. Tributos dependem de natureza real e lei, não apenas nome indenização; não criar renúncia fiscal.
5. ENCARGOS: parâmetros negociados válidos de atualização, juros, multa e base; não impor1%am nem chamar Selic de correção universal. Supletivos389/406CC e Lei14905/2024 conforme regime e período, metodologia legal; não cumular Selic integral com atualização já incluída. Cláusula penal412/413, natureza moratória/compensatória, limites especiais e redução legal; multa/vencimento antecipado são escolhas, não requisitos universais de existência/validade. Definir se há prazo de cura/notificação, saldo efetivo e abatimentos; impedir cobrança duplicada do título original e acordo.
6. PROCESSO: conhecimento pode receber homologação de transação487IIIb, com resolução nos limites acordados; não chamar isso desistência sem mérito. Em execução com parcelamento, examinar convenção de suspensão922 até cumprimento, preservação ou substituição do título e retomada no inadimplemento; não impor extinção imediata nem suspensão automática pela notícia do acordo. Extinção por satisfação924II após comprovação; atos/garantias e cumprimento posterior conforme regime. Distinguir suspensão convencional de conhecimento e execução, seus limites e decisão judicial.
7. HONORÁRIOS/DESPESAS: separar honorários contratuais e sucumbenciais, titulares e valores. Não renunciar a crédito de advogado sem sua anuência; proteger patronos anteriores/substabelecidos com direito próprio. Custas/despesas90§§2–3: silêncio divide despesas igualmente; transação antes sentença dispensa custas remanescentes se houver, não devolução automática de tudo nem alcance irrestrito na execução. Definir regime concreto e custos de registro/homologação.
8. FORO: no extrajudicial, cláusula quando pertinente com63CPC/Lei14879/2024, vinculação legal e ressalva consumerista favorável; não deslocar competência funcional/absoluta do cumprimento judicial por fórmula. Não inserir arbitragem compulsória ou negócio processual190 sem pressupostos e controle.
9. ENTREGA: quadro de termos autorizados vs pendentes; minuta com objeto, concessões, obrigações, encargos condicionais, garantias válidas, quitação específica, custos, destino processual correto e assinaturas adequadas. Excluir cláusulas não negociadas, em especial renúncia recursal/confidencialidade/novação. Checklist de fatos, cálculo, poderes, forma, jurisdição e fontes oficiais atuais; não assinar/enviar/homologar automaticamente.

## Dicas

• Duas testemunhas pertencem ao784III, nãoIV; há títulos alternativos e hipótese eletrônica§4º. Validade e executividade não se confundem.
• Sem multa ou vencimento antecipado o acordo não vira mera intenção: avaliar obrigações e título. Encargos devem ser negociados, legais e sem duplicidade.
• Não fixar juros1%am ou Selic como correção universal. Individualizar taxa, índice, marcos e período.
• Em execução parcelada, examinar suspensão922 e satisfação924, não extinção automática só por assinatura.
• Quitação e novação não podem ser presumidas amplamente. Fiador e garantias anteriores exigem análise própria844.
• Honorários são créditos de seus titulares; acordo das partes não prejudica advogado sem anuência. Separar contratuais, sucumbenciais e despesas90.
• Antes de formalizar, conferir poderes105, forma842, origem dos valores e aprovação de todos os termos. Não transferir dados nem realizar pagamento com base apenas na minuta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
