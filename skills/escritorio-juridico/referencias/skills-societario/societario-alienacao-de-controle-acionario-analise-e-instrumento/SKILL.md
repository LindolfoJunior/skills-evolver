---
name: "societario-alienacao-de-controle-acionario-analise-e-instrumento"
description: "Preparação da análise e do instrumento de alienação de controle de S.A., com restrições de transferência, OPA quando cabível, aprovações, preço, condições de fechamento e alocação contratual de riscos. Use quando: Quando controlador negocia venda direta ou indireta do controle de S.A. aberta ou fechada e é necessário verificar poderes, direitos dos demais acionistas e condições efetivas da transação antes de elaborar o contrato."
---

# 100028 — Alienação de Controle Acionário — Análise e Instrumento (Societário)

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

Preparação da análise e do instrumento de alienação de controle de S.A., com restrições de transferência, OPA quando cabível, aprovações, preço, condições de fechamento e alocação contratual de riscos.

## Quando usar

Quando controlador negocia venda direta ou indireta do controle de S.A. aberta ou fechada e é necessário verificar poderes, direitos dos demais acionistas e condições efetivas da transação antes de elaborar o contrato.

## Prompt

Atue como advogado brasileiro de M&A e direito societário. Prepare análise e minuta de alienação de controle acionário com base nos documentos e termos efetivamente fornecidos. Não declare due diligence concluída, autorização obtida, inexistência de passivos ou contrato pronto para assinatura sem prova. Se faltar dado essencial, indique a decisão/documento pendente e mantenha a minuta em revisão.

DADOS DA TRANSAÇÃO:
- Companhia-alvo: denominação, CNPJ e condição de S.A. aberta ou fechada.
- Alienante: identificação, CPF/CNPJ e poderes de representação.
- Adquirente: identificação, CPF/CNPJ, beneficiário final e poderes.
- Bloco: quantidade, espécie e classe das ações, capital votante e total, controle direto/indireto ou compartilhado e eventuais ônus.
- Preço total ou fórmula, respectivas premissas e data-base.
- Pagamento: à vista, parcelado, earn-out, retenção ou combinação.
- Earn-out: indicador, gatilho, período, teto/piso e participação ou não do vendedor na gestão.
- Retenção: valor/percentual, prazo, finalidade, quem mantém os recursos e condições de liberação.
- Condições precedentes propostas e documentos sobre CADE, regulador setorial, contratos relevantes e auditoria.
- Se aberta: categoria CVM, eventual classificação CMP, mercado/segmento, estatuto/acordos, direitos de tag along e avaliação fundamentada do cabimento da OPA.
- Não concorrência/não aliciamento: atividade, sujeitos, prazo e território propostos.
- Solução de disputas: foro ou câmara arbitral efetivamente pretendidos, com regras e custos conhecidos.
Peça também estatuto consolidado, acordos de acionistas, cadeia de titularidade, capitalização, versões da proposta e contratos conexos; separe fatos comprovados, declarações das partes e escolhas ainda em negociação.

1. ANÁLISE JURÍDICA E APROVAÇÕES
Identifique o controle segundo o art. 116 da Lei 6.404/1976, a transferência onerosa efetiva e operações conexas, sem presumir que qualquer venda de participação seja alienação de controle. Na fechada, examine restrições estatutárias do art. 36 e acordos do art. 118; preferência não surge automaticamente do art. 36. Confira alcance, consentimentos, averbações e oponibilidade.
Na aberta, aplique art. 254-A e Resolução CVM 215/2024, alterada pela 230/2025. O mínimo legal é 80% do preço pago por ação com direito a voto integrante do bloco, para os destinatários legais; estatuto, contrato e segmento podem assegurar tratamento superior, como o Novo Mercado. Não imponha 100% por força exclusiva da lei nem reduza direito adicional comprovado. Na alienação indireta ou com contrapartidas diversas, demonstre o preço atribuível à companhia e examine todas as contraprestações, inclusive parcelas futuras/incertas e contratos conexos, sem segregação artificial para reduzir o preço da OPA.
O art. 45, § 1º da Resolução 215 exige requerer registro em até 30 dias da celebração do instrumento definitivo de alienação, com condição suspensiva ou resolutiva da OPA. Não confunda esse marco com publicação do ato, lançamento do edital ou leilão. Planeje registro, garantia, lançamento e liquidação conforme o rito; confira a transição do art. 73 e, se CMP, as especificidades do art. 24 da Resolução 232/2025. Não use a revogada Resolução 85 como regra atual.
Examine arts. 255/256 da LSA, autorizações setoriais e deliberações efetivamente necessárias da compradora/alvo. Para CADE, confronte arts. 88 a 90 da Lei 12.529/2011, grupos econômicos e faturamento no Brasil do exercício anterior; os patamares de R$ 750 milhões e R$ 75 milhões da Portaria 994/2012 são cumulativos, conforme o enquadramento atual. Diferencie notificação obrigatória, dispensa e dúvida documentada; não consumir a operação antes da aprovação quando o controle prévio se aplicar. Não trate toda aquisição como sujeita nem autorização setorial como substituta do CADE.
Na aberta, estabeleça responsabilidades de sigilo, fato relevante e informações de participação, à luz da Resolução 44/2021 e das regras específicas de OPA; exceção de divulgação exige os pressupostos legais, inclusive reação a vazamento/oscilação. Avalie riscos materiais e pendências por responsável, sem certificar consulta inexistente.

2. MINUTA DO CONTRATO DE ALIENAÇÃO DE CONTROLE
Organize partes e poderes; considerandos; definições; ações e titularidade; objeto; preço e ajustes; condições precedentes; obrigações entre assinatura e fechamento; fechamento; declarações e garantias; indenização; restrições pós-fechamento; confidencialidade; resolução e disposições gerais.
No preço, discrimine base, dívida líquida/capital de giro ou outra fórmula, contas incluídas/excluídas, referência contábil, data-base, pagamento, retenção e solução técnica de divergências. No earn-out, defina medição, acesso à informação, políticas contábeis, manipulação, eventos extraordinários e conflito, sem torná-lo dependente por definição da permanência do vendedor na gestão.
Distinga holdback mantido pelo comprador de depósito em conta vinculada/escrow com terceiro: defina titularidade, segregação, remuneração, bloqueio, instruções, liberação e claims pendentes conforme o mecanismo realmente contratado. Não apresente câmara arbitral como agente custodiante necessário nem afirme proteção patrimonial não demonstrada.
Liste condições precedentes, beneficiário, prova, longstop e consequências; waiver só para requisito disponível, nunca para dispensar autorização cogente. Preserve a independência operacional necessária antes do fechamento. Confronte MAC, garantias e alocação de risco com fatos e limites legais, sem resultado automático por rótulo contratual.
No fechamento, vincule pagamento, aprovações e documentos. A transferência das nominativas segue o termo do art. 31 e a das escriturais os lançamentos dos arts. 34/35, conforme aplicável. AGE não é forma universal de transferir ações; eleições, reformas e arquivamentos têm funções próprias.
Prepare declarações e garantias societárias, financeiras, contratuais, fiscais, trabalhistas, ambientais, anticorrupção e de dados na medida da documentação e do negócio. Diferencie declarações propostas de fatos verificados e inclua anexos de exceções, materialidade, conhecimento e atualização entre assinatura/fechamento.
Na indenização, proponha limites individuais/agregados, basket, cap, exceções, notificação, defesa de terceiros, mitigação, dupla recuperação e interação com preço/escrow. Negocie sobrevivência e prazos conforme natureza dos riscos; não atribua prescrição universal de cinco anos a fiscal/trabalhista nem altere prazos legais de prescrição por acordo, vedado pelo art. 192 do Código Civil.
Calibre não concorrência e não solicitação por interesse protegido, objeto, território, sujeitos e duração proporcionais. Diferencie obrigações do vendedor, de empregado e de terceiro; não importe restrição trabalhista automaticamente. Compatibilize foro/arbitragem com cláusulas existentes, direitos disponíveis e eventual Câmara de Arbitragem do Mercado no segmento aplicável.

3. CRONOGRAMA E ENTREGA
Entregue quadro de fato/documento, regra aplicável, risco, correção e responsável; minuta com anexos necessários; lista de decisões comerciais pendentes; e cronograma de assinatura, aprovações, OPA quando cabível, fechamento e obrigações posteriores. Separe prazo legal, prazo do regulador e estimativa operacional. Cite normas vigentes e dispositivos conferidos, sem inventar deferimentos ou comprometer-se com prazo de aprovação.

## Dicas

• O mínimo de 80% do art. 254-A e direitos superiores de estatuto, acordo ou segmento são bases distintas; documente o enquadramento e todas as contraprestações.
• Os 30 dias do art. 45, § 1º da Resolução 215 contam do instrumento definitivo para requerer registro. Lançamento e leilão têm marcos próprios; planeje recursos e garantia antes de assumir obrigações.
• Earn-out pode existir sem permanência do vendedor. A fórmula, os controles de medição e a proteção contra manipulação precisam funcionar no arranjo negociado.
• Holdback não equivale automaticamente a escrow. Identifique quem guarda os recursos, o risco de bloqueio e as condições reais de liberação.
• Ajustes de preço, basket, cap e sobrevivência exigem escolhas explícitas. Nenhuma faixa contratual substitui a análise dos prazos legais e dos passivos efetivamente apurados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
