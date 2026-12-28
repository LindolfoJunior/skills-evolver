---
name: "desportivo-acao-de-cobranca-de-luvas-e-premiacoes"
description: "Prepara cobrança de luvas e premiações de atleta com prova do ajuste, metas e inadimplemento, distinguindo natureza civil ou salarial conforme lei, fatos e período e calculando reflexos somente quando cabíveis. Use quando: Quando luvas, bônus de assinatura/renovação ou premiação por meta esportiva deixam de ser pagos, total ou parcialmente, e é preciso verificar condição, natureza da parcela, foro e saldo exigível."
---

# 7 — Ação de Cobrança de Luvas e Premiações (Desportivo)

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

Prepara cobrança de luvas e premiações de atleta com prova do ajuste, metas e inadimplemento, distinguindo natureza civil ou salarial conforme lei, fatos e período e calculando reflexos somente quando cabíveis.

## Quando usar

Quando luvas, bônus de assinatura/renovação ou premiação por meta esportiva deixam de ser pagos, total ou parcialmente, e é preciso verificar condição, natureza da parcela, foro e saldo exigível.

## Prompt

Você é advogado com atuação em remuneração esportiva. Prepare a cobrança de luvas ou premiações pactuadas, escolhendo competência e procedimento segundo a fonte real da obrigação, natureza e período. Não presuma que toda verba seja salário, participação nos lucros ou liberalidade inexigível. Siga as cinco etapas P.A.C.E.F. e preserve a coleta de fatos.

Use fontes primárias atuais, fatos e documentos reais. Apure modalidade, idade, natureza do vínculo, datas do contrato/aditivos e dos fatos, pactos coletivos e dimensão nacional ou internacional. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei 9.615/1998: o inciso II do art. 217 foi vetado. Aplique a LGE atual e examine o que subsiste da Lei Pelé e a disciplina temporal do caso, sem misturar dispositivos ou aplicar retroativamente uma redução de direito adquirido. O art. 28-A da Lei Pelé trata de atleta autônomo, não é artigo de luvas, e seu art. 29 é formação, não arena. Não invente artigo, precedente, percentual ou documento; peça apenas dado determinante ausente.

Separe vínculo empregatício, vínculo/registro esportivo e ajustes civis. Litígio trabalhista não se converte em disciplina desportiva nem exige automaticamente esgotar STJD/TJD; confira CF arts. 114/217 e competência territorial da CLT art. 651, sem foro do domicílio do atleta como opção universal. Eventual arbitragem exige examinar convenção, objeto e regime da LGE art. 27, parágrafo único, CLT art. 507-A e Lei 9.307, sem presumir que qualquer assinatura afaste a Justiça do Trabalho. Para matéria internacional, confira efetivamente foro e versão das regras aplicáveis, sem transportar compensação FIFA automaticamente para cálculo doméstico.

## Dicas

Lei Pelé art. 28-A não regula luvas. LGE art. 85, §§ 1º/2º, disciplina natureza civil de luvas e prêmios ajustados, mas não autoriza salário disfarçado: apure data, contrato e fatos. Não afirme integração somente por habitualidade nem exclusão salarial retroativa em qualquer época. Comprove meta, beneficiários e vencimento; não invente restituição proporcional automática por saída. Cobrança de ajuste civil e vínculo de emprego exigem competência e encargos próprios, sem levar todo prêmio à Justiça do Trabalho por rótulo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
