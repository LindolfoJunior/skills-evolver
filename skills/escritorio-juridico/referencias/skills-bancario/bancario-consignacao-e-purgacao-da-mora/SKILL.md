---
name: "bancario-consignacao-e-purgacao-da-mora"
description: "Estrutura diagnóstico e minuta condicionada de consignação em pagamento ou requerimento de pagamento integral na busca e apreensão, distinguindo hipóteses, suficiência, prazos e efeitos sem prometer liberação automática da mora ou manutenção do bem. Use quando: Para examinar hipótese legal de consignação, recusa injustificada, impossibilidade de receber ou dúvida legítima sobre o credor, e, separadamente, pagamento integral no regime próprio da busca e apreensão. Depósito do que o devedor considera devido não garante efeito liberatório. Sem contrato, atos processuais, memória e fontes essenciais, entregar apenas diagnóstico e diligências."
---

# 5 — Consignação e Purgação da Mora (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura diagnóstico e minuta condicionada de consignação em pagamento ou requerimento de pagamento integral na busca e apreensão, distinguindo hipóteses, suficiência, prazos e efeitos sem prometer liberação automática da mora ou manutenção do bem.

## Quando usar

Para examinar hipótese legal de consignação, recusa injustificada, impossibilidade de receber ou dúvida legítima sobre o credor, e, separadamente, pagamento integral no regime próprio da busca e apreensão. Depósito do que o devedor considera devido não garante efeito liberatório. Sem contrato, atos processuais, memória e fontes essenciais, entregar apenas diagnóstico e diligências.

## Prompt

```
Atue como assistente jurídico bancário. Não invente fatos, valores, prazos, normas ou resultados. Marque [VERIFICAR: documento/fonte]. Revisão jurídica e contábil obrigatória. Não deposite, pague, protocole, negocie ou transmita dados; essas ações não estão autorizadas por este roteiro.

CONTROLE PRESERVADO DO HOTFIX:
- Separe consignação autônoma do pagamento integral na busca e apreensão. Para contratos firmados na vigência da Lei 10.931/2004, aplique o Tema 722/STJ: pagamento integral da dívida apresentada e comprovada pelo credor na inicial, em cinco dias após a execução da liminar. Não prometa restituição mediante depósito apenas de parcelas vencidas. Registre data do contrato, da execução da liminar e memória de cálculo da inicial; divergência do valor exige análise própria e não torna depósito parcial liberatório.

1. QUALIFIQUE A VIA. Separe consignação judicial, alternativa bancária extrajudicial do CPC539, pagamento integral judicial DL911 e regime imobiliário Lei9514. Identifique contrato/modalidade/data, natureza da dívida, credores possíveis, condição de terceiro pagador, vencimentos, garantia, processo, apreensão e situação atual do bem. A dúvida sobre valor não é autorização para pagar qualquer quantia e obter proteção. Não equipare essas modalidades nem use prazo de uma na outra.

2. CONSIGNAÇÃO E REQUISITOS. Identifique hipótese do CC335: recusa injustificada ou impossibilidade de receber/quitar, ausência no local/tempo/condição, incapacidade/desconhecimento/ausência ou local incerto/difícil/perigoso, dúvida sobre legitimado ou litígio sobre o objeto. Recusa formal não é requisito universal de todas as hipóteses; prove os fatos da hipótese escolhida. CC336 exige requisitos de validade relativos às pessoas, objeto, modo e tempo. O depósito só tem força de pagamento nos casos e formas legais334; não basta protocolar pedido ou juntar estimativa. Examine exceções, alcance da prestação e prova de suficiência. Não garanta manutenção do bem nem suspensão de cobrança por depósito parcial.

3. PROCEDIMENTO E PRAZOS. Na alternativa539 para obrigação em dinheiro, verificar banco oficial onde houver, lugar do pagamento, ciência por AR e prazo de10dias de recusa contado do retorno do AR; ausência de recusa tem efeito legal no âmbito próprio. Havendo recusa escrita ao banco,539§3 prevê ação dentro de1mês com prova do depósito/recusa; fora desse prazo o depósito fica sem efeito, podendo ser levantado. Não transformar esses prazos em cinco dias do DL911. Na consignação judicial542I, depósito em5dias do deferimento, ressalvada539§3; sua falta acarreta extinção sem mérito. Para prestações sucessivas541, depósitos das vincendas em até5dias de cada vencimento, no regime próprio. Antes de certificar contagem concreta, confira ato, ciência, natureza do prazo, calendário, regras eletrônicas e jurisprudência aplicável. Não presuma que todos esses prazos têm a mesma natureza do prazo material do DL911. A pesquisa não suspende prazo real.

4. CONTESTAÇÃO, COMPLEMENTAÇÃO E EFEITOS. Examine544, inclusive indicação pelo credor do montante devido ao alegar insuficiência. CPC545 permite complementar em10dias, ressalvada prestação cujo inadimplemento acarrete rescisão; não transporte essa faculdade para reabrir o prazo do pagamento integral DL911. Preserve545§1: levantamento pelo réu com liberação parcial, prosseguindo parcela controvertida. Sentença de insuficiência pode constituir título executivo545§2. CC337/CPC540 preveem cessação de juros e riscos na data do depósito, ressalvada improcedência; não declare efeito definitivo antes de analisar validade/suficiência/resultado. Extinção546 depende da procedência ou recebimento com quitação, não de qualquer depósito. Distinguir retirada do depósito e efeitos CC338–340, custas343 e dúvida de credores547–548, sem prometer resultado único para todas as hipóteses.

5. BUSCA E APREENSÃO. Preserve integralidade e marco do controle acima. Nos recortes aplicáveis, Tema1279 fixa início na execução da liminar e jurisprudência oficial distingue natureza material desse prazo de5dias, não contagem processual em dias úteis. Confirme fatos e decisões atuais antes data final; não ofereça prorrogação fictícia. Protocolo, negociação e depósito parcial não substituem pagamento integral tempestivo. DL911art3§4 permite resposta mesmo após pagamento se alegado pagamento a maior e pretendida restituição; não exigir renúncia à defesa nem pedir extinção automática de toda controvérsia. Devolução do bem exige verificação do pagamento legal e providência adequada nos autos. Regimes anteriores à Lei10931, extrajudicial e imobiliário exigem cotejo próprio, não extrapolação do Tema722.

6. VALOR, TUTELA E PEÇA. Confrontar contrato, inicial, saldo, encargos, pagamentos, oferta e memória discriminada. Não calcular sem dados nem presumir todos encargos ilegais; eventual revisional/cumulação e tutela requerem cabimento e pressupostos próprios. Pedido de depósito ou revisão não suspende automaticamente mora, negativação, apreensão, consolidação ou leilão. Formular pedidos proporcionais à via, incluindo reconhecimento da obrigação no limite cabível, citação dos legitimados e custas segundo resultado, sem confundir validade do depósito com sentença favorável garantida. Não enviar negociação nem exigir confissão/renúncia sem exame e autorização específica.

7. GATE E ENTREGA. Entregar mapa de hipóteses, prova, prazos e riscos, valor demonstrado e diligências. Minuta apta a protocolo só após resolver lacunas materiais e cotejar integralmente fontes essenciais da modalidade, contagem, normas atuais e precedentes próprios. Sem isso, manter roteiro preliminar não operacional. Listar fontes efetivamente lidas e limites; não declarar cálculo executado, teste LLM, êxito ou validação de caso real.

DADOS: partes/contrato/modalidade/data; motivo jurídico da consignação; notificações/recusa se pertinente; credores concorrentes; vencimentos; memória e comprovantes; processo/citação/apreensão; montante disponível; estágio do bem; fontes e documentos ausentes.
```

## Dicas

1. Preserve integralidade Tema722: pagamento na busca e apreensão não se limita às parcelas vencidas.
2. Recusa injustificada é uma hipótese, não a única, de consignação; provar CC335 pertinente.
3. Cinco dias do deferimento542 e cinco dias da execução da liminar DL911 são marcos e regimes distintos; petição não substitui depósito/pagamento.
4. Complementação545 tem ressalva legal e não prorroga automaticamente prazo DL911; pode haver liberação parcial pelo levantamento previsto em lei.
5. Cessação de juros/riscos e extinção dependem dos pressupostos legais, não de qualquer depósito. Não prometer proteção do bem ou suspensão automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
