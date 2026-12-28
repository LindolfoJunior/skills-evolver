---
name: "civel-incidente-de-fraude-a-execucao"
description: "Reconhecimento incidental de fraude à execução, conforme hipótese do art. 792 e contraditório prévio do adquirente. Produz ineficácia relativa perante o exequente, não anulação automática do negócio. Use quando: Quando alienação ou oneração se enquadrar concretamente no art. 792, inclusive ação de conhecimento capaz de reduzir o devedor à insolvência, e se pretender sujeitar o bem à execução. Distinguir fraude contra credores, regime fiscal e aquisição sucessiva; a mera existência de dívida ou alienação não basta."
---

# 100022 — Incidente de Fraude à Execução (Cível)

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

Reconhecimento incidental de fraude à execução, conforme hipótese do art. 792 e contraditório prévio do adquirente. Produz ineficácia relativa perante o exequente, não anulação automática do negócio.

## Quando usar

Quando alienação ou oneração se enquadrar concretamente no art. 792, inclusive ação de conhecimento capaz de reduzir o devedor à insolvência, e se pretender sujeitar o bem à execução. Distinguir fraude contra credores, regime fiscal e aquisição sucessiva; a mera existência de dívida ou alienação não basta.

## Prompt

Elabore minuta revisável de reconhecimento de fraude à execução, sem acusação presumida nem fatos inventados.
1. Colete processo/órgão/fase, partes, crédito, datas do ajuizamento e citação válida, negócio e registro, cadeia de adquirentes, averbações, insolvência e provas de ciência. Adapte endereçamento à Justiça competente; não limite automaticamente à estadual.
2. Enquadre especificamente art. 792: I ação real/reipersecutória averbada se houver registro; II execução averbada na forma828; III hipoteca judiciária ou constrição averbada originária do processo; IV ação capaz de reduzir o devedor à insolvência ao tempo do ato; V hipótese legal especial. Não exija insolvência de modo indiscriminado em todos os incisos nem trate qualquer venda durante processo como fraude.
3. Aplique Súmula375 e Tema243/STJ no recorte pertinente. Na regra civil examinada pelo repetitivo, citação válida é exigida, ressalvada averbação premonitória (antigo615-A§3, atual828§4); registro ou prova de má-fé não se substituem pela simples existência de dívida. Sem publicidade registral pertinente, cabe ao credor provar ciência da demanda capaz de levar à insolvência, conforme caso; parentesco ou preço não constituem por si conclusão automática. Considere art. 792§2 para bem não sujeito a registro: adquirente demonstra cautelas mediante certidões do domicílio do vendedor e local do bem. Essa regra não está no §1. No incidente de desconsideração, observar marco próprio792§3; não transplantar regra civil geral à fraude fiscal (CTN185/regime e precedentes próprios). Verificar cadeia e situação de cada aquisição sucessiva, sem contaminação automática.
4. Antes da declaração, intimar terceiro adquirente, facultando embargos de terceiro em15dias (792§4), com contagem/regime aplicável. Não chamar essa faculdade de mera contestação genérica nem atribuir o mesmo fundamento de prazo ao executado. Assegure contraditório deste pelo regime pertinente. Tutela cautelar anterior somente se requisitos concretos e contraditório diferido legalmente admissível, não declaração definitiva sem ouvir adquirente.
5. Consequência: ineficácia perante exequente (792§1), com sujeição do bem (790V) e medidas proporcionais. Não anular contrato ou cancelar propriedade automaticamente. Fraude contra credores tem via pauliana própria e Súmula195, não se resolve por anulação em embargos de terceiro. Penhora exige exame de titularidade, limites, impenhorabilidade e defesas; não é automática pela acusação.
6. Estruture fatos cronológicos, inciso aplicável, publicidade/ciência, situação patrimonial quando exigida, contraditório e pedidos. Proponha registros e constrição apenas necessários; não buscar dados bancários ou CPF por acesso indevido. Não prometer resultado, não inventar consulta SISBACEN/DETRAN como prova universal da situação de imóvel. Conferir matrícula/registro adequado e data da publicidade.
Pedidos: ouvir envolvidos; produzir provas; reconhecer ineficácia relativa se demonstrados requisitos; constrição/averbação pertinentes, sem autodeclaração de crime ou sanção automática.

## Dicas

• Monte cronologia de citação, averbação, negócio e registro. A data do crédito isolada não resolve a questão.
• Matrícula e registro do bem são fontes diferentes de extratos bancários; obtenha dados licitamente.
• O adquirente deve ser intimado antes da declaração e pode opor embargos de terceiro pelo art. 792§4.
• Bens não registráveis, desconsideração, fraude fiscal e cadeia de aquisições exigem recortes próprios.
• Ineficácia relativa não é anulação do negócio nem licença para ignorar impenhorabilidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
