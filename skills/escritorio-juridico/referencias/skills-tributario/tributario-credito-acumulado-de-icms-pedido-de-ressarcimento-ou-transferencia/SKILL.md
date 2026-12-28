---
name: "tributario-credito-acumulado-de-icms-pedido-de-ressarcimento-ou-transferencia"
description: "Roteiro condicionado para examinar origem, reconhecimento e utilização de crédito acumulado de ICMS, distinguindo saldo escritural, hipóteses de exportação e demais saldos, regras estaduais e modalidades juridicamente admitidas. Use quando: Quando estabelecimento apresenta saldo credor e pretende avaliar reconhecimento, imputação ou transferência nas hipóteses legais. Saldo permanente não equivale automaticamente a crédito acumulado habilitado, restituição em dinheiro ou ativo livremente negociável. Sem prova e normas essenciais, entregar diagnóstico preliminar."
---

# 100004 — Crédito Acumulado de ICMS — Pedido de Ressarcimento ou Transferência (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro condicionado para examinar origem, reconhecimento e utilização de crédito acumulado de ICMS, distinguindo saldo escritural, hipóteses de exportação e demais saldos, regras estaduais e modalidades juridicamente admitidas.

## Quando usar

Quando estabelecimento apresenta saldo credor e pretende avaliar reconhecimento, imputação ou transferência nas hipóteses legais. Saldo permanente não equivale automaticamente a crédito acumulado habilitado, restituição em dinheiro ou ativo livremente negociável. Sem prova e normas essenciais, entregar diagnóstico preliminar.

## Prompt

```
Atue como assistente de revisão de crédito acumulado de ICMS. Não cadastre, negocie, ceda, transfira, escriture, compense ou envie dados ao Fisco. Produza diagnóstico e somente com fontes/documentos essenciais completos, minuta para revisão profissional.

1. Identifique UF/DF, estabelecimentos e titularidade jurídica, inscrições, período, operações, origem de cada crédito, saldo anterior e usos já realizados. Diferencie saldo credor escritural, crédito acumulado reconhecível por norma específica, crédito já apropriado/habilitado e mero valor pretendido. Mesmo grupo econômico não significa mesmo sujeito passivo. Não presuma direito a dinheiro ou transferência pela existência de saldo contábil.

2. Coteje CF155 e LC87arts20–21/23–25/33 na redação temporal, lei estadual, atos e decisões pertinentes. Exportação assegura tratamento próprio de manutenção/aproveitamento, mas não valida entrada originalmente sem direito, documento inidôneo ou crédito alheio à atividade. Examine requisitos, ativo permanente/CIAP, energia, comunicação, uso/consumo, estornos e restrições temporais por categoria. Não importe o conceito de insumo do PIS/Cofins para o ICMS automaticamente. Operação interna não gera glosa só por não ser exportação; examine tributação e vínculo concretos.

3. Diferencie LC87art25caput, §1 e §2. O caput cuida de apuração por estabelecimento e compensação de saldos entre estabelecimentos do mesmo sujeito passivo no Estado. No §1, saldos ligados às operações de exportação referidas na norma, proporcionalmente às saídas, podem ser imputados a estabelecimento próprio no Estado e o remanescente transferido a outros contribuintes do mesmo Estado mediante documento de reconhecimento da autoridade. Nos demais casos, §2 depende da permissão da lei estadual e condições nela definidas. Não apague o direito nacional nem crie discricionariedade irrestrita; tampouco autorize transferência sem requisitos/documento. Não estenda automaticamente a outro Estado, empresa do grupo ou destinatário não elegível. Transferências de mercadorias entre estabelecimentos e seus créditos têm regime próprio a pesquisar, não confundir com cessão de saldo acumulado.

4. Faça conciliação fiscal por estabelecimento/período: documentos idôneos, entrada e destinação, imposto cobrado, escrituração, exportação e prova da saída quando invocada, rateio, estornos, inventário e créditos usados/cedidos. LC87art23 exige idoneidade/escrituração e prevê extinção do direito de utilizar crédito após cinco anos da emissão do documento; distinga essa regra de prazo de pedido, recurso ou utilização de saldo já constituído conforme regime e jurisprudência específicos. Não aplique prazo universal a todas etapas sem conferir. Não invente laudos, números ou validação de SPED. A conciliação deve impedir dupla apropriação e separar valores incontroversos/controvertidos.

5. Identifique fonte estadual vigente e serviço específico antes de descrever documentos, credenciamento, cálculo, limites, destinatários, garantias, prazo de análise e recursos. Não universalize GIA/DAPI, e-CredAc, exigência de cadastro de todo cessionário, percentuais ou180dias. Não use convênio citado em modelo sem ler objeto, adesão, vigência e aplicabilidade. Esta revisão não certifica normas/sistemas de nenhuma UF; fonte essencial ausente impede passo a passo operacional e peça protocolável. Não trate pesquisa como suspensão de prazo real.

6. Compare modalidades permitidas: absorção em débitos próprios, imputação entre estabelecimentos, transferência a terceiros, e eventual monetização apenas com fundamento específico. Dinheiro não é resultado automático da manutenção de crédito; fornecedor não é obrigado a aceitar abatimento e transferência não é necessariamente mais rápida. Não proponha venda, desconto, contrato ou cessão antes de confirmar titularidade, habilitação, restrições, riscos e autorização específica. Proposta de uso não dispensa eventual reconhecimento fiscal exigível.

7. Correção monetária exige exame do crédito e da mora/resistência concreta, lei e jurisprudência de ICMS aplicáveis. Súmula411/STJ refere-se ao IPI: não a aplique automaticamente por analogia ao saldo de ICMS. Não prometa Selic, correção desde a aquisição, indenização ou ressarcimento financeiro por mera demora. Se alegar resistência ilegítima, demonstre atos, datas, dever de decidir e falta de justificativa, com fonte pertinente; sem isso mantenha hipótese não concluída.

8. Se houver indeferimento ou demora, avalie recurso administrativo/ação/MS conforme ato, competência, prova, prazo e necessidade de perícia. Urgência de caixa não basta para liminar ou reconhecimento do crédito. Distinga pedido para decidir de ordem para deferir e limites do MS; não imponha esgotamento administrativo universal nem invente prazo judicial. Considere transição da reforma tributária, homologação e tratamento de saldos somente após leitura das normas atuais pertinentes, sem converter saldo para IBS/CBS por presunção.

9. Entregue matriz origem/período/prova/norma/valor/pendência, conciliação reproduzível não certificada, modalidades juridicamente sustentáveis, riscos e diligências. Só vencidos gates, redija requerimento ou minuta compatível com fatos, base própria, documentos e pedidos delimitados. Cite fontes oficiais com URL/data/recorte lido, explicite o que não foi acessado integralmente. Não invente precedentes nem declare auditoria universal, cálculo, sistema, empresa ou teste LLM. Proteja documentos fiscais e patrimoniais, sem transmissão automática.

DADOS: UF/titularidade/estabelecimentos; regime/operações/períodos; origem e composição do saldo; notas/escrituração/CIAP/exportações; estornos/usos anteriores; pedidos/decisões; modalidade pretendida e destinatários; lei/atos aplicáveis; prazo e documentos faltantes.
```

## Dicas

1. Saldo escritural, crédito acumulado reconhecido e dinheiro não são equivalentes.
2. Art25§1 exportação difere do§2; grupo econômico não equivale ao mesmo sujeito passivo.
3. Audite origem e duplicidades, sem glosar entrada só por operação interna.
4. Súmula411 é de IPI; correção de ICMS exige fundamento próprio.
5. Sem normas estaduais e serviço atual, mantenha diagnóstico, não instrução de transferência ou promessa de liquidez.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
