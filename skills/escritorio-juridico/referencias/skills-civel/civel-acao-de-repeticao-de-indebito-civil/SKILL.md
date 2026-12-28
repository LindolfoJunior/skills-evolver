---
name: "civel-acao-de-repeticao-de-indebito-civil"
description: "Restituição de pagamento indevido conforme regime civil e eventuais regras especiais, com exame de prova, exceções, prescrição e acessórios. Não pressupõe dolo nem autoriza devolução em dobro automática. Use quando: Quando pagamento sem causa jurídica de retenção estiver comprovado e não houver impedimento legal à repetição; distinguir restituição contratual, ação subsidiária de enriquecimento, consumo e regimes especiais."
---

# 100043 — Ação de Repetição de Indébito Civil (Cível)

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

Restituição de pagamento indevido conforme regime civil e eventuais regras especiais, com exame de prova, exceções, prescrição e acessórios. Não pressupõe dolo nem autoriza devolução em dobro automática.

## Quando usar

Quando pagamento sem causa jurídica de retenção estiver comprovado e não houver impedimento legal à repetição; distinguir restituição contratual, ação subsidiária de enriquecimento, consumo e regimes especiais.

## Prompt

Prepare minuta revisável de repetição de indébito, sem inventar pagamentos, notificações ou danos.
1. Colete relação jurídica, pagamento/destinatário, datas, motivo do indevido, contrato, prova do erro quando exigida877, coação se alegada, cobranças e resposta, título e regimes especiais. Regra876 e frutos/acessórios878 não eliminam exceções:879alienação do imóvel,880recebimento por dívida verdadeira com perda de título/prescrição/garantias,881obrigação fazer/nãofazer,882dívida prescrita/obrigação judicialmente inexigível,883fim ilícito. Não prometer restituição de qualquer pagamento não exigível. Distinguir boa-fé material e condições efetivas de restituição.
2. Enriquecimento884–886 é subsidiário quando há via própria; escolher causa de pedir real, não rótulo para alterar prescrição. Prazo205geral só na ausência de especial;206§3IV para pretensão genuína de enriquecimento, não toda repetição. Termo inicial depende do nascimento/exigibilidade da pretensão, pagamentos sucessivos e regime; não impor descoberta ou pagamento universalmente sem análise. CDC27 quinquenal é reparação por fato/acidente de produto/serviço com pressupostos próprios, não qualquer dano consumerista ou restituição contratual.
3. Consumo42parágrafo único: repetição em dobro do que foi pago em excesso, não mera cobrança sem pagamento. Tema929/STJ, tese publicada2026: conduta contrária à boa-fé objetiva, independentemente de dolo subjetivo; indícios podem incluir omissão/recusa frente à reclamação; fornecedor demonstra atuação leal/cuidadosa; observar engano justificável inclusive recortes da tese sobre divergência jurisprudencial ou cláusula posteriormente declarada nula. Verificar texto integral, período e disciplina temporal aplicável, inclusive precedentes/modulação anteriores, sem tratar erro de sistema automaticamente justificável. Súmula322STJ trata repetição em abertura de crédito em conta-corrente sem prova do erro, não exige dolo para dobro. Não confundir42CDC com sanção940CC por cobrança judicial de dívida paga, que tem pressupostos próprios e não se aplica automaticamente.
4. Atualização/juros: selecionar contrato válido, lei especial, título e períodos. Lei14905/2024: regime supletivo de correção389 e taxa legal406, com produção de efeitos pertinente, metodologia oficial CMN5171/BCB e taxa legal divulgada; não subtração artesanal nem retroatividade universal. Separar períodos anteriores, verificar jurisprudência aplicável e impedir cumulação de Selic integral com correção autônoma no mesmo intervalo. Termo de correção/juros deve ser justificado conforme natureza da restituição, mora e exigibilidade (397–405 e regras especiais), não citação versus recebimento decidido apenas por boa/má-fé878. Notificação pode constituir mora quando cabível, mas não é requisito universal de ação e recusa não gera dano moral automaticamente.
5. Dano moral exige fundamento e fato próprios, sem presunção por toda cobrança/recusa. Individualizar rubricas e evitar duplicidade. Valor da causa292incisos pertinentes: cobrança/restituição principal/acessórios vencidos, indenizaçãoV e cumulaçãoVI quando aplicáveis; não afirmar incisoII universal. Pedidos simples/dobro devem refletir regime e eventual subsidiariedade coerente, sem somar ambos.
6. Competência, citação, gratuidade, custas e honorários conforme regime. Revelia tem efeitos legais e exceções, não confissão automática. Redigir fatos, prova, causa de restituição, prescrição, cálculo por períodos e pedidos delimitados. Se dado ausente, sinalizar lacuna sem atestar prontidão para protocolo.

## Dicas

• Prove pagamento e fundamento do indevido; aplique877e exceções legais no contexto, sem ignorar Súmula322 no recorte bancário.
• DobroCDC exige pagamento em excesso e regime da boa-fé objetiva, não dolo universal nem simples erro de sistema como salvo-conduto.
• Prescrição decorre da pretensão efetiva; não escolher3ou10anos por conveniência.
• Mora e correção não se resolvem só pela boa/má-fé do recebedor. Confira datas, lei e taxa oficial, sem duplicarSelic.
• Notificação ajuda quando pertinente, mas sua ausência não impede sempre a ação e recusa não prova por si dano moral.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
