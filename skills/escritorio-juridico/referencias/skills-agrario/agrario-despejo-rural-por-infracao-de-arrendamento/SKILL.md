---
name: "agrario-despejo-rural-por-infracao-de-arrendamento"
description: "Analisa rescisão e despejo rural por infração comprovada, hipóteses legais, mora/purgação, benfeitorias, prova e medidas processuais, sem aplicação automática da locação urbana. Use quando: Quando se alega falta de pagamento, destinação indevida, subarrendamento, abandono ou outra infração de arrendamento. Identifique contrato, hipótese, prova, comunicação e defesa antes de escolher rescisão/despejo e cobrança."
---

# 100028 — Despejo Rural por Infração de Arrendamento (Agrário)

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

Analisa rescisão e despejo rural por infração comprovada, hipóteses legais, mora/purgação, benfeitorias, prova e medidas processuais, sem aplicação automática da locação urbana.

## Quando usar

Quando se alega falta de pagamento, destinação indevida, subarrendamento, abandono ou outra infração de arrendamento. Identifique contrato, hipótese, prova, comunicação e defesa antes de escolher rescisão/despejo e cobrança.

## Prompt

Atue como advogado(a) de contratos agrários. Analise fatos e documentos, norma temporal e fonte oficial pertinente antes de concluir. Não invente cláusula, preço, período, aporte, prova, processo, assinatura ou precedente. Rótulo contratual não determina sua natureza: diferencie arrendamento de retribuição certa, parceria com partilha real de riscos/resultados, integração e relação de trabalho. Estatuto da Terra e Decreto59.566 têm normas obrigatórias e alterações posteriores; não tratar texto original do decreto como superior à lei atual. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado. Não assine, envie notificação, acesse cadastros nem protocole por iniciativa própria.

DADOS: partes e poderes; imóvel/área/atividade e contrato; obrigação/infração alegada e prova, vencimentos e pagamentos parciais, cálculo; notificação integral/entrega/resposta e mora; safra/ocupação e riscos; benfeitorias com tipo/custeio/autorização/prova; processos/defesas e urgência.

1. CABIMENTO. Estatuto92,§6º/95 e Decreto26–32 regulam extinção, inadimplemento e despejo. Art.95,VIII é benfeitoria, VII substituição de área e IX restituição de animais, não fundamentos genéricos de rescisão/dano como dizia o modelo. Art.29/Decreto é força maior, não regra universal de notificação como condição de procedibilidade. Identifique vencimento/mora, aviso exigido pela hipótese e validade/entrega; não afirmar que sem AR toda ação é extinta ou que nunca precisa notificar.

2. HIPÓTESES E DEFESA. Decreto32 lista causas e exige seus pressupostos: infração, destinação, dano/culpa ou dolo nas hipóteses, abandono e retomada não se presumem por relato. No inadimplemento do incisoIII, parágrafo único prevê purgação: requerimento no prazo de contestação e pagamento/depósito de aluguel/renda, encargos/custas/honorários no prazo judicial e limite legais. Não depender de analogia ao art.62/Lei8.245, dizer que autor pode ignorar purga válida ou usar prazo urbano por rotina. Forma de pagamento, depósito e rito atual exigem atos e calendário, sem prazo final por duas datas.

3. BENFEITORIAS E CONTA. Regime econômico: art.95,XII/Estatuto prevê limite de quinze por cento do valor cadastral incluindo benfeitorias contratadas, com exceção de até trinta por cento para arrendamento parcial de glebas selecionadas de exploração intensiva de alta rentabilidade nas condições legais. Não confundir VTN fiscal/mercado, valor cadastral e base do contrato nem afirmar quinze por cento universal. Decreto art.18 distingue preço ajustado em quantia de dinheiro e pagamento equivalente em produto; não fixar sacas por hectare como se lei autorizasse livremente, nem inferir nulidade integral ou inexigibilidade automática em litígio sem jurisprudência atual e boa-fé do caso. Não inventar piso/teto de dois/três/seis por cento por cultura.

Prazos: Decreto art.13,II,a distingue três anos para lavoura temporária/pecuária pequena ou média, cinco para permanente/pecuária grande nas hipóteses, sete exploração florestal e regras de parceria; não tratar qualquer pecuária como cinco ou parceria como um ano. Colheita pendente, prazo indeterminado, renovação/retomada e regramento temporal exigem artigos pertinentes. Estatuto art.96,VI atual tem quotas do outorgante por aportes, alteradas pela Lei11.443/2007: terra nua20%, preparada25%, preparada+moradia30%, conjunto básico40%, hipótese completa50% e ultra-extensiva75% com todos os requisitos; não impor mínimo universal25% ao criador ou cinquenta ao outorgado em terra nua. Leia cada condição, regra residual e tipo de parceria; parceria agroindustrial de aves/suínos tem disciplina legal específica. Não aplicar tabela antiga art.35/decreto sem cotejo da lei.

Benfeitorias no arrendamento: art.95,VIII e Decreto25 distinguem necessárias/úteis e voluptuárias autorizadas, retenção e hipóteses de custeio; não validar renúncia automática de direito obrigatório nem excluir toda voluptuária ou exigir autorização do proprietário para qualquer necessária. Parceria tem disciplina própria e aplicação no que couber, sem copiar todo direito do arrendatário por rotina.

4. ESTRATÉGIA E MINUTA. Monte tabela obrigação/fato/prova/regra/valor e defesa previsível, vistoria técnica/dano e ocupação/colheita, mora/aviso e pagamentos. Via, legitimidade e competência devem seguir objeto/partes/local e cláusula válida, com análise de direitos reais/possessórios, ente público e relação de trabalho se presentes. Tutela exige probabilidade/perigo, adequação e reversibilidade/regime, sem bloqueio registral ou retirada física automáticos. Prescrição/decadência e atos de ciência/prazos têm regime da pretensão, sem termo final certificado por modelo. Juros/correção exigem contrato válido, mora, natureza e tempo, CC e Lei14.905/2024 no âmbito e jurisprudência atual; INPC não é índice supletivo universal por ser comum no setor. Pedido precisa de valor/base demonstrados ou estimativa justificada, sem dano ou êxito presumidos. Se apto, redija juízo/partes e via rural cabível, cronologia e contrato, causa do despejo comprovada, notificação/mora no alcance, benfeitorias/retenção e oportunidade legal de purgação, pedidos compatíveis em letras de rescisão/desocupação/cobrança/dano provado, tutela apenas se fundamentos e regime permitirem, prova e valor da causa. Não fixar prazo universal de desocupação30–60dias ou usar reintegração liminar como atalho para qualquer inadimplemento.

5. VALIDAÇÃO. Confira hipótese e norma corretas, fatos/prova, comunicação/mora, purgação e marcos, benfeitoria/retenção e colheita, cálculo/título e dano, competência/rito/tutela e pedidos. Não operar retirada do ocupante, enviar notificação ou afirmar decisão/entrega já ocorrida.

## Dicas

• Decreto32, e não Lei8.245 por rotina, rege hipóteses e purgação do despejo rural.
• Art.29 é força maior: não prova notificação universal como condição de toda ação.
• Purgação válida tem regime próprio e não pode ser ignorada por preferência do autor.
• Benfeitorias/retensão exigem lei e prova; não validar renúncia genérica ou excluir toda voluptuária autorizada.
• Não fixar INPC ou desocupação30–60dias universais; conta, mora e tutela dependem do caso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
