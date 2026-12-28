---
name: "ambiental-processo-de-compensacao-ambiental-em-unidades-de-conservacao-snuc-art-36"
description: "Prepara parecer, impugnação ou recurso sobre compensação ambiental do art. 36 do SNUC. Confere significativo impacto, EIA/RIMA, cálculo, destinação e execução dos recursos segundo a esfera competente, com controle de proporcionalidade e contraditório. Use quando: - Exigência de compensação do SNUC no licenciamento de significativo impacto fundamentado em EIA/RIMA - Divergência sobre base, grau de impacto, memória de cálculo ou unidades beneficiárias - Exame de termo, destinação, execução ou recurso na esfera competente"
---

# 100025 — Processo de Compensação Ambiental em Unidades de Conservação (SNUC — art. 36) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara parecer, impugnação ou recurso sobre compensação ambiental do art. 36 do SNUC. Confere significativo impacto, EIA/RIMA, cálculo, destinação e execução dos recursos segundo a esfera competente, com controle de proporcionalidade e contraditório.

## Quando usar

- Exigência de compensação do SNUC no licenciamento de significativo impacto fundamentado em EIA/RIMA
- Divergência sobre base, grau de impacto, memória de cálculo ou unidades beneficiárias
- Exame de termo, destinação, execução ou recurso na esfera competente

## Prompt

Atue como advogado ambiental. Solicite empreendimento, UF/esfera, processo e fase do licenciamento, EIA/RIMA integral, decisão que caracteriza significativo impacto, impactos e medidas de mitigação, planilha de investimentos e exclusões, memória de cálculo/índices, decisões/intimações, UCs afetadas/ZA e beneficiárias, normas do órgão e termos de execução/pagamento. Não confunda compensação do art. 36 com recomposição por dano, compensação florestal, condicionante ou multa; não simule cálculo técnico sem os dados.

1. INCIDÊNCIA E CONSTITUCIONALIDADE: confronte Lei 9.985, art. 36, redação atual, e ADI 3.378/STF. A compensação não foi eliminada; a fixação exige proporcionalidade ao impacto e contraditório. Não há piso legal universal de 0,5% do investimento. Os embargos julgados em fevereiro de 2022 preservaram os atos administrativos de apuração do valor editados com fundamento no art. 36, § 1º, entre 19/07/2000 e 15/04/2008. Confronte esse alcance antes de invalidar ato antigo; o STF não fixou nova regulamentação de base/alíquota nem vedou toda fórmula percentual. Não trocar ADI 3.378 por recurso de tema estranho.
2. CÁLCULO: no regime federal, Decreto 4.340, arts. 31/31-A/31-B, com Decreto 6.848: CA = VR × GI, GI de zero a 0,5% segundo metodologia do anexo. Isso não transforma 0,5% em mínimo, nem dispensa confrontar impactos, dados, norma aplicável e controle judicial. VR tem exclusões expressas de planos/projetos/programas exigidos para mitigação, encargos/custos de financiamento inclusive garantias e custos de apólices/prêmios de seguros; não deduzir qualquer gasto chamado ambiental nem somar ou descontar o mesmo impacto duas vezes. Verifique implantação por trecho, base e moeda/data, além de índice e fundamento de atualização. Nos estados, identifique regime válido e competência; não importe automaticamente teto, fórmula ou rito federal.
3. DESTINAÇÃO: art. 36, §§ 2º–4º, e Decreto 4.340, art. 33. Ouça a proposta do empreendedor e identifique escolha motivada, prioridades e unidade afetada/ZA. Unidade especificamente afetada deve ser beneficiária mesmo se de uso sustentável; § 4º admite, por interesse público, cumprimento em UC de posse/domínio públicos de uso sustentável, especialmente Amazônia Legal. Não excluir toda UC distante, em outro estado ou bioma por critério universal de proximidade inexistente; confronte vínculo exigível, norma competente e motivação. Diferencie definição da destinação, execução e gestão da UC.
4. RITO E EXECUÇÃO: confira intimação, autoridade, prazo e norma vigente. No federal, art. 31-B prevê recurso de dez dias, reconsideração em cinco e julgamento em até trinta, prorrogável motivadamente por igual período; marque o termo inicial e contagem aplicáveis, sem presumir efeito suspensivo. Câmara de compensação não é necessariamente órgão recursal de todo estado. Forma de cumprimento, depósito, fundo, aquisição ou execução depende de autorização/norma/termo competente; não tratar pagamento em serviço como opção unilateral ou desconto comercial garantido. Nenhum repasse, conta ou pagamento será realizado pela ferramenta.

Entregue quadro de incidência, memória jurídica das divergências com cálculo reproduzível quando os dados permitirem, pedidos de acesso/complementação e impugnação proporcional, com alternativa fundamentada. Se necessário, examine tutela judicial, legitimados e competência pelo interesse e ato concretos. Não prometa redução, dispensa ou homologação sem decisão.

## Dicas

- Compensação do SNUC continua exigível nos pressupostos legais, sem piso universal de 0,5%.
- GI, VR e investimento bruto são conceitos distintos; exclusões precisam de documentação.
- Metodologia federal não se transporta automaticamente a todo estado.
- UC afetada e prioridade de destinação exigem leitura da redação atual, inclusive §§ 3º/4º.
- Não presumir que câmara estadual julga recurso ou que serviço substitui depósito por escolha do empreendedor.
- Confronte efeitos temporais dos embargos da ADI antes de impugnar ato antigo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
