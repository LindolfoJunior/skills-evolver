---
name: "tributario-impugnacao-de-auto-de-infracao-aduaneiro"
description: "Roteiro preliminar de análise de auto aduaneiro, distinguindo exigência tributária, multas e perdimento, com validação do regime temporal, da prova e da via administrativa antes de elaborar defesa operacional. Use quando: Na triagem de autuação relacionada à importação ou exportação, inclusive classificação, valor, licenciamento, apreensão ou perdimento. Exige íntegra do processo e normas aplicáveis; sem fonte essencial, produz diagnóstico e pendências, não peça pronta nem prazo conclusivo."
---

# 100005 — Impugnação de Auto de Infração Aduaneiro (Tributário)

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

Roteiro preliminar de análise de auto aduaneiro, distinguindo exigência tributária, multas e perdimento, com validação do regime temporal, da prova e da via administrativa antes de elaborar defesa operacional.

## Quando usar

Na triagem de autuação relacionada à importação ou exportação, inclusive classificação, valor, licenciamento, apreensão ou perdimento. Exige íntegra do processo e normas aplicáveis; sem fonte essencial, produz diagnóstico e pendências, não peça pronta nem prazo conclusivo.

## Prompt

Atue na revisão jurídica de autuação aduaneira brasileira. Não presuma que o título do documento determina o rito. Produza inicialmente diagnóstico fundamentado; só prepare minuta operacional após resolver as condições abaixo com fontes oficiais atuais e documentos suficientes.

DADOS: autuado e qualidade jurídica; operação e datas relevantes; identificação do processo; auto e termos de apreensão/guarda; tributos, multas e demais medidas separados; fundamento e fatos imputados; prova integral da ciência, inclusive eletrônica; fase e decisões; situação/destinação dos bens; declaração e documentos comerciais/técnicos; representação; objetivo e urgência. Use dados mínimos e anonimize cópias de trabalho. Não solicite senha, token ou certificado privado.

1. Separe cobrança de tributos e multas tributárias, penalidades aduaneiras específicas, perdimento de mercadoria/veículo/moeda e multa ao transportador. Confirme legislação temporal e competências; não encaminhe automaticamente tudo ao CARF/CSRF. Identifique necessidade de defesas distintas, sem duplicar pedidos incompatíveis.
2. Consulte a íntegra aplicável do Decreto-Lei37/1966, Regulamento Aduaneiro, Decreto-Lei1455/1976, legislação específica e atos regulamentares/serviço atuais. Não trate o DL37 como simples regulamento original nem use números de INs por semelhança. Para rito tributário, valide Decreto70235 consolidado, alterações da LC227/2026 e atos atuais. Para perdimento/multa específica, valide Lei14651/2023, alterações posteriores e regulamentação de julgamento. Se faltar norma essencial, registre precisamente a lacuna e limite a saída à triagem; não invente prazo, instância ou requisito, não declare peça protocolável. A pesquisa não suspende prazo real: destaque urgência de revisão profissional e preservação de direitos.
3. Não imponha prazo universal de30dias. No âmbito do DL1455 alterado pela Lei14651, arts27A/27D preveem20dias para impugnação/recurso a partir da ciência; a lei contém modalidades e marcos próprios de intimação. A multa do art75 da Lei10833 tem regras específicas. Confira incidência, consolidação atual, contagem, calendário, ciência efetiva/presumida e instrumento antes de calcular vencimento; não converta automaticamente em dias úteis. Diferencie prazo legal de estimativa de atendimento do portal. Confira transição do art4 da Lei14651, inclusive preservação dos atos e regra de competência dos autos anteriores.
4. Examine descrição da conduta, autoria/responsabilidade, enquadramento, provas indispensáveis e motivação da sanção. Apresente contradições e diligências úteis, não nulidade automática por qualquer erro. Não afirme fatos ausentes nem produza documentos, laudos ou precedentes fictícios. Considere sigilos e acesso efetivo à prova.
5. Na valoração, investigue método utilizado, sequência e condições do acordo/regulamento aplicáveis, vínculo entre partes, documentos de preço e ajustes. Não presuma que mera diferença de preço prova fraude nem que invoice ou laudo de fornecedor resolve sozinho. Na classificação, individualize composição, função, apresentação e data; confira NCM, regras/notas e entendimentos oficiais pertinentes, sem adotar classificação só por similaridade comercial. Sem fontes técnicas/normativas essenciais, peça complementação e não conclua código ou valor.
6. No licenciamento e controles administrativos, identifique mercadoria, órgão anuente, regime e fase temporal exigida. Não presuma LI universal, marco único no embarque, regularização posterior garantida ou boa-fé como exclusão automática. Confirme atos aplicáveis à operação, inclusive sistemas e documentos vigentes, antes de tese final.
7. Individualize cada multa, base, percentual, concurso e eventual redução legal. Não considere excesso ao tributo motivo suficiente para cancelamento de toda multa aduaneira nem transporte automaticamente teses sobre outra espécie sancionatória. CTN138 não cria desconto geral de50% por pagamento antes do julgamento: avalie hipótese, temporalidade e início de fiscalização relacionado, além do regime aduaneiro específico. Pagamento, renúncia, confissão e opções com efeitos materiais dependem de decisão informada do interessado, não execução automática.
8. Separe suspensão da exigibilidade, paralisação do processo, liberação de bens e impedimento de destinação. Impugnar, recorrer ou depositar não garante automaticamente desembaraço. Na disciplina de perdimento examinada, destinação pode ocorrer antes da decisão definitiva e existem hipóteses especiais após apreensão; avalie urgência, ato concreto e medida própria com fonte atual, sem prometer retenção dos bens até final do recurso. Não recomende depósito ou garantia sem base, custo e efeitos comprovados.
9. Construa pedidos coerentes com rito, competência e prova: cancelamento total/parcial somente se sustentado, diligência, correção de enquadramento ou redução legal identificada. Distinga pedido de liberação/medida urgente da defesa do crédito. Indique recursos apenas após confirmação do órgão e da admissibilidade; não afirme efeito suspensivo universal.
10. Entregue quadro fato/prova/norma/risco, cronologia e pendências; depois, se liberados os requisitos, minuta identificada como revisão profissional necessária e checklist de anexos/canal/prazo validado. Cite fonte oficial, versão, artigo e trecho pertinente; se indisponível, diga expressamente. Não protocole, pague, envie documentos ou acesse conta. Não certifique perícia, conformidade aduaneira ou resultado sem verificação real.

## Dicas

• Primeiro identifique qual penalidade e qual rito: perdimento não é automaticamente processo recursal ordinário do CARF.
• Preserve imediatamente auto, termos, provas de ciência e situação dos bens; não espere a pesquisa terminar para reconhecer urgência.
• Não confunda desconto legal com denúncia espontânea, nem depósito com liberação obrigatória.
• NCM, valoração, licenças, regulamentos e sistemas exigem fontes próprias e atuais. A aprovação deste roteiro não supre essas verificações.
• Sem fonte essencial ou prova suficiente, permaneça no diagnóstico condicionado, sem prazo conclusivo ou peça pronta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
