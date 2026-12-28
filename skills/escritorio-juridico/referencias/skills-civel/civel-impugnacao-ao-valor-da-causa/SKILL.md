---
name: "civel-impugnacao-ao-valor-da-causa"
description: "Impugnação ao valor da causa em preliminar de contestação, conforme arts291–293 e337III. Apuração do critério legal e proveito discutido, com efeitos sobre custas/competência e honorários apenas segundo seus regimes próprios. Use quando: Quando o valor atribuído não observar o critério legal ou conteúdo patrimonial/proveito econômico da demanda. Não elevar/reduzir valores apenas por conveniência de honorários nem confundir valor da causa com condenação futura."
---

# 100028 — Impugnação ao Valor da Causa (Cível)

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

Impugnação ao valor da causa em preliminar de contestação, conforme arts291–293 e337III. Apuração do critério legal e proveito discutido, com efeitos sobre custas/competência e honorários apenas segundo seus regimes próprios.

## Quando usar

Quando o valor atribuído não observar o critério legal ou conteúdo patrimonial/proveito econômico da demanda. Não elevar/reduzir valores apenas por conveniência de honorários nem confundir valor da causa com condenação futura.

## Prompt

Prepare minuta de impugnação ao valor da causa, na contestação293/337III. Colete inicial/pedidos, valor, documentos, data-base, regime, competência e prazo. Não usar incidente apartado obrigatório do CPC antigo; eventual forma diversa exige fundamento processual específico.
1. Critérios292: I cobrança soma monetariamente corrigida do principal, mora vencida e penalidades até propositura; II ato jurídico ou sua parte controvertida, não sempre contrato inteiro; III alimentos12prestações pedidas; IV divisão/demarcação/reivindicação valor de avaliação da área/bem objeto, não automaticamente todo imóvel; V indenização inclusive moral valor pretendido; VI cumulação soma sem duplicar mesmo proveito; VII alternativos maior; VIII subsidiário principal. Prestações vencidas/vincendas§§1/2: somar ambas; vincendas equivalem a prestação anual se obrigação indeterminada ou superior a1ano, e soma se inferior. Explicitar cálculo, atualização e documentos.
2. Normas especiais prevalecem: Lei8245art58III nas ações ali enumeradas,12meses aluguel, com exceção expressa art47II de3salários vigentes ao ajuizamento; examinar cumulações. Não aplicar aluguel anual universalmente a qualquer litígio locatício. Possessória não recebe necessariamente valor integral do imóvel por analogia automática ao292IV: verificar proveito econômico e recorte jurisprudencial pertinente.
3. Valor certo291 ainda sem conteúdo imediatamente aferível. Pedido genérico só nas hipóteses324§1; eventual estimativa deve ser justificada, não dispensa valor nem legitima impugnação apenas por não liquidez. Dano moral observa valor pretendido292V.
4. Impugnação do réu na contestação sob pena de preclusão, sem excluir correção judicial292§3 ou hipótese superveniente juridicamente demonstrada. Assegurar contraditório. Não prometer redução/restituição automática de custas; lei local/gratuidade/recolhimentos orientam complementação ou pedido de restituição próprio.
5. Honorários85§2 observam condenação, proveito econômico obtido e, não mensurável, valor atualizado da causa, ressalvados regimes especiais. Valor da causa não altera necessariamente a base se outra prevalece. Reconvenção tem conteúdo/valor e sucumbência próprios; não usar como incentivo para manipular valor da demanda principal.
6. Competência: distinguir JEC estadual40SM, regimes federais/Fazenda60SM e hipóteses materiais legais. Não extinguir automaticamente todo feito acima40SM: verificar hipótese de competência, renúncia admissível/excedente e regime; em especial Lei9099art3§3 e art51. Remessa ou extinção depende do procedimento, não pedido universal. Custas e honorários em JEC seguem54/55, sem aplicar automaticamente85 a toda sentença.
7. Recurso: no procedimento comum, decisão sobre valor não é automaticamente agravável; em regra1009§1, ressalvada urgência de inutilidade do exame futuro Tema988 ou hipótese autônoma legal. Fase de liquidação/cumprimento/execução/inventário1015parágrafo único e outros regimes exigem análise própria.
Estruture diferença legal demonstrada, memória de cálculo e pedidos de retificação/efeitos estritamente cabíveis. Não inventar valores, laudos, vantagem estratégica ou afirmar peça pronta sem revisão.

## Dicas

• Use critério legal antes da preferência econômica da parte; valor da causa não é sempre base dos honorários.
• Parte controvertida do ato ou área pode ser menor que valor integral.
• Cumulação é incisoVI, nãoV; vincendas exigem§§1/2.
• Possessória e juizados demandam recortes próprios, sem valor integral ou extinção automática universais.
• Se corrigir custas, confira lei local, gratuidade e via de restituição, sem presumir reembolso automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
