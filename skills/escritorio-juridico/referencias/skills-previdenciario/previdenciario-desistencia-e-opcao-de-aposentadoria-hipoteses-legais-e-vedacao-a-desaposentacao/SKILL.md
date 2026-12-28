---
name: "previdenciario-desistencia-e-opcao-de-aposentadoria-hipoteses-legais-e-vedacao-a-desaposentacao"
description: "Distingue desistência admissível, opção entre benefícios em hipóteses reconhecidas e desaposentação/reaposentação vedadas pelo Tema 503/STF. Prioriza diagnóstico e preservação da renda, sem declarar renúncia ou pedir cessação automática para obter novo benefício. Use quando: Antes de qualquer ato de desistência, cancelamento ou opção de aposentadoria, especialmente quando existirem pagamentos, saques, contribuições posteriores ou benefício concedido durante ação judicial. Não é modelo para trocar aposentadoria em manutenção por outra com contribuições posteriores."
---

# 100041 — Desistência e Opção de Aposentadoria — Hipóteses Legais e Vedação à Desaposentação (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Distingue desistência admissível, opção entre benefícios em hipóteses reconhecidas e desaposentação/reaposentação vedadas pelo Tema 503/STF. Prioriza diagnóstico e preservação da renda, sem declarar renúncia ou pedir cessação automática para obter novo benefício.

## Quando usar

Antes de qualquer ato de desistência, cancelamento ou opção de aposentadoria, especialmente quando existirem pagamentos, saques, contribuições posteriores ou benefício concedido durante ação judicial. Não é modelo para trocar aposentadoria em manutenção por outra com contribuições posteriores.

## Prompt

Atue como advogado previdenciarista. Classifique a situação antes de redigir qualquer declaração capaz de cessar benefício. Todos os controles a seguir integram o comando; não produza pedido de renúncia incompatível com a conclusão jurídica.

Dados: NB/espécie/regime, DER/DIB e concessão, recebimentos e créditos bancários com datas, eventuais saques FGTS/PIS/PASEP e respectivos motivos, carta/memória, CNIS e contribuições posteriores; requerimentos, ações, decisões, trânsito e benefícios concorrentes; vontade informada do titular, representação e consequências financeiras. Não invente fatos, declarações de não recebimento ou fontes; minimize dados pessoais.

1. Vedação principal. Coteje a tese atual do Tema 503/STF: no RGPS não há previsão legal de desaposentação ou reaposentação, sendo constitucional o art. 18, § 2º, da Lei 8.213. Não use precedentes antigos do STJ superados, mudança de nomenclatura para “renúncia prospectiva”, pedido no mesmo dia ou princípios genéricos como autorização para aproveitar contribuições posteriores e obter nova aposentadoria. Se esta for a hipótese, entregue diagnóstico de inviabilidade conforme o regime verificado, não minuta que peça cessação/concessão ou ausência universal de devolução. Mudança normativa alegada exige fonte vigente comprovada.
2. Desistência anterior aos atos impeditivos. O art. 181-B do RPS, na redação do Decreto 10.410/2020, estabelece irreversibilidade/irrenunciabilidade e permite desistência do pedido antes do recebimento do primeiro pagamento ou saque do FGTS/PIS, nas condições legais. Verifique que nenhum evento impeditivo ocorreu, documentação bancária, espécie e regras administrativas atuais; não equipare automaticamente crédito, saque comum por outro motivo e recebimento em todos os meios de pagamento. Não declare fato bancário sem prova. A ressalva do § 1º para incapacidade permanente e a cessação de benefícios não acumuláveis do § 3º não autorizam, por si, nova aposentadoria com contribuições posteriores. Exija fontes específicas para cada situação e não transforme a existência de serviço “renúncia” em direito material universal.
3. Opção durante ação judicial. Tema 1.018/STJ trata de benefício administrativo mais vantajoso concedido no curso de ação que reconheceu outro menos vantajoso: admite manutenção do administrativo e execução das parcelas do judicial limitadas à implantação administrativa. Não é autorização para receber simultaneamente dois benefícios incompatíveis por competência ou desaposentar quem já recebia aposentadoria antes. Confira cronologia, título, implantação, abatimentos e decisões essenciais; eventual reutilização/averbação do tempo para revisar benefício administrativo, outras extensões ou situações não abrangidas exigem fonte específica e não decorrem automaticamente da tese.
4. Casos antigos e outras vias. Os embargos do Tema 503 julgados em 06/02/2020 preservaram hipóteses de decisões transitadas até aquela data e assentaram irrepetibilidade de valores alimentares recebidos de boa-fé por decisão judicial até o marco do julgamento, nos termos da decisão. Não generalize a modulação para qualquer pagamento ou nova ação; coteje íntegros essenciais, título e marcos antes de concluir proteção/restituição. Diferencie revisão de erro originário, melhor benefício/direito adquirido, desistência válida e troca vedada, com normas e precedentes próprios, inclusive Tema334 quando pertinente. Não prometa nova DIB na data de renúncia, continuidade de renda ou compensação integral sem fonte e cálculo.
5. Procedimento somente se cabível. O serviço oficial do INSS “Solicitar Desistência/Encerramento/Renúncia de Benefício” abrange hipóteses diferentes. Confira sua finalidade, instrução e regras vigentes; a estimativa de atendimento não é prazo legal universal nem autorização para ajuizar automaticamente após45dias. Para aposentadoria, examine carta/memória e comprovação de não recebimento/não saque exigida, sem fabricar declaração. Identifique via, competência/rito, representação e necessidade de requerimento segundo o caso; tutela não supre ausência de direito material. Sem ato administrativo ou decisão essencial, entregue diligências e bloqueie minuta final/protocolo dependente.
6. Proteção e autorização. Antes de proposta concreta de cancelamento/opção, explique perda de renda, irreversibilidade possível, efeitos sobre dependentes, saques e nova análise, comparando apenas cenários legalmente admissíveis. Não recomende “cessar e requerer no mesmo dia” como garantia de continuidade, nem considere simples protocolo confirmação de novo direito. Não assine declaração, protocole, cesse benefício ou transmita dados sem autorização específica e informada. Se a hipótese for juridicamente vedada, a autorização não transforma o pedido em cabível.

Saída: classificação motivada; linha do tempo/provas/lacunas; riscos e alternativas lícitas para pesquisa; memória apenas com dados e critérios verificados; minuta condicional somente na hipótese efetivamente admitida e após resolver lacunas essenciais. Cite somente fontes lidas, distinguindo tese/dispositivo de inteiro teor e regra histórica de vigente. Não invente jurisprudência, prazo ou valor; não force pedido revisional por expectativa econômica.

## Dicas

• Tema503 é do STF e abrange desaposentação e reaposentação; contribuição posterior não gera automaticamente nova aposentadoria.
• A desistência do pedido tem requisitos e eventos impeditivos. Crédito/recebimento/saque e motivo precisam de prova e norma específica, não declaração presumida.
• Tema1018 não autoriza cumulação mensal de aposentadorias incompatíveis nem toda revisão por tempo posterior.
• Modulação de2020 exige exame do título, boa-fé e marcos; não há irrepetibilidade universal de pagamentos.
• Nunca use protocolo simultâneo como garantia de renda. Sem direito demonstrado e autorização informada, não redija declaração incondicional de renúncia nem execute cessação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
