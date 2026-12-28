---
name: "agrario-proagro-impugnacao-de-decisao-e-recursos"
description: "Analisa decisão de cobertura do Proagro e medida administrativa/judicial cabível com modalidade, norma da operação, prova de perdas, ciência e legitimidade, sem garantir cobertura integral ou suspensão automática da dívida. Use quando: Quando há decisão, cálculo ou falha alegada no Proagro e documentos da operação/perda. Diferencie enquadramento, evento amparado, comprovação e cálculo antes de escolher recurso ou ação."
---

# 100034 — PROAGRO — Impugnação de Decisão e Recursos (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa decisão de cobertura do Proagro e medida administrativa/judicial cabível com modalidade, norma da operação, prova de perdas, ciência e legitimidade, sem garantir cobertura integral ou suspensão automática da dívida.

## Quando usar

Quando há decisão, cálculo ou falha alegada no Proagro e documentos da operação/perda. Diferencie enquadramento, evento amparado, comprovação e cálculo antes de escolher recurso ou ação.

## Prompt

Atue como advogado(a) de direito agrário, contratos e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente enquadramento, cobertura, contratação, cláusula, laudo, cálculo, ciência, prazo, decisão ou precedente. Separe fato comprovado, alegação e hipótese. Não negocie, comunique sinistro, recorra, assine, pague, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta de elemento essencial exige diligência precisa, não direito ou nulidade presumidos.

DADOS: beneficiário/poderes, operação e agente, número/referência Bacen, contratação/safra/modalidade e finalidade, recursos próprios/crédito/investimento e enquadramento; cultura/área/coordenadas/cultivar/solo/Zarc e plantio; adicional e orçamento; evento/datas e comunicação/protocolo; vistorias/relatórios/fotos/laudos/notas/receitas remanescentes; decisão/cálculo/fundamentos, ciência e recursos; vencimento/atos de cobrança e urgência.

1. REGIME/OBJETO. Lei 8.171/1991, arts. 59–66-B, MCR cap.12 e atos atuais regem Proagro; arts. 73–79 não são o bloco legal de criação/regime do programa. Proagro não é apólice privada do PSR, e Proagro Mais tem pressupostos e limites próprios no art. 65-A/CMN, não criado genericamente pelo Decreto 175/1991. Banco Central administra, agentes formalizam/processam e CER decide recursos no âmbito. Resolução CMN 4.902/2021 e alterações, inclusive 5.315/2026, devem ser cotejadas com versão aplicável e normas posteriores; não usar Resolução 4.849/2020 como 'manual Proagro' universal ou documento MCR antigo como consolidado atual. CAF/enquadramento e DAP histórica pedem regime temporal, sem trocar cadastro por todos os requisitos.

2. COBERTURA/PROVA. Examine adesão e risco amparado, período/cultura/área/tecnologia/zoneamento, deveres de comunicação, prova e exclusões legais, recursos elegíveis e limite indenizável. Laudo de perda não prova sozinho todo direito e não dispensa nexo/enquadramento/documentos. Comunicação deve preservar comprovação antes da colheita/intervenção conforme norma e protocolo, sem inventar prazo único para todo evento. Vistoria/comprovação é ato técnico próprio; documento particular pode ser relevante sem substituir automaticamente encarregado credenciado. Resolução 5.315, vigente desde 01/07/2026, alterou comprovação e registro fotográfico por visita, inclusive localização na área; confira incidência e atos posteriores, sem exigir retroativamente ou nulificar toda decisão por detalhe sem examinar norma/prejuízo. Receita/salvados/despesas comprovadas/área efetiva podem alterar cálculo: não pedir sempre 100% da safra, do financiamento e renda cumulativamente.

Falha de agente na vistoria/encaminhamento exige prova, nexo, tempestividade e efeito; não torna todo indeferimento nulo, nem cria cobertura contra vedação legal por invocação de boa-fé. Obtenha relatório, orçamento, notas, decisão/memória e atos documentados; meteorologia/perícia têm limites de local/tempo/método. Ausência de prova não é sinistro ou cumprimento confirmados.

3. RECURSO. Lei 8.171, art. 66, regulamento/CER e MCR 12-6 têm rito próprio. A orientação oficial do BCB prevê 30 dias da ciência da decisão, por pedido de revisão/recurso entregue ao agente; se mantida decisão, encaminhamento à CER, com acesso aos autos e documentos no alcance. Confira comunicação, contagem, forma/poderes e norma atual do caso; não aplicar automaticamente dez dias da Lei 9.784 ou protocolo direto do produtor em sistema reservado ao agente. Diferencie revisão pelo agente de julgamento CER e eventual outra providência; não inventar nova instância. Prazos de decisão e encaminhamento não são o prazo do produtor, nem estimativa do serviço garante julgamento efetivo. A pendência administrativa possui regra própria sobre vencimento/prorrogação a examinar, não suspensão ilimitada/protesto bloqueado por mera petição.

4. VIA JUDICIAL. Identifique pedido e responsável: cobertura de programa gerido pelo Banco Central difere de dano próprio imputado ao agente, cobrança ou embargos do financiamento. Jurisprudência distingue legitimidade do Banco Central da condição de mero intermediário do banco; não presumir solidariedade universal, ré União/MAPA ou instituição financeira por rótulo. Examine cumulação, fatos imputados e competência para cada objeto. MS depende de ato de autoridade/atribuição delegada, prova pré-constituída e competência, com 120 dias no regime da Lei 12.016/2009; gestor de banco não é autoridade universal de qualquer ato comercial. Ação ordinária/tutela exige pressupostos, prova e decisão; recurso administrativo não suspende por rotina prazo judicial ou dívida.

5. PRODUTO/VALIDAÇÃO. Faça cronologia e matriz requisito/prova/lacuna/norma/decisão/erro/efeito. Se apto, redija medida correta com destinatário/partes/poderes, referência da operação/processo, tempestividade, decisão e fatos, fundamentos específicos, cálculo sustentado, documentos e pedidos proporcionais de reexame/correção/cobertura ou tutela no alcance. Confira regime por safra, enquadramento, risco/prova, ciência/prazo/fluxo, elegibilidade do valor, legitimidade/foro e consequências reais. Sem elemento/fonte essencial atual, diagnóstico e diligência urgente/minuta condicionada; não certificar consulta, cobertura ou suspensão.

## Dicas

• Proagro e seguro privado/PSR têm regimes diferentes; leia Lei 8.171 arts. 59–66-B/MCR 12.
• Recurso passa pelo agente à CER no rito próprio; prazo do produtor difere do prazo de encaminhamento.
• Falha na vistoria não anula toda negativa nem assegura cobertura integral automaticamente.
• Banco Central gestor e banco agente não são réus intercambiáveis para qualquer pedido.
• Fotografia e comprovação mudaram em 2026; confira incidência temporal e norma atual antes de concluir.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
