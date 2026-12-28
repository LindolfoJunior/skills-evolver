---
name: "agrario-renovacao-e-revisao-de-contrato-de-arrendamento-rural"
description: "Analisa renovação, retomada e revisão econômica do arrendamento rural com notificações, prazo/colheita, preferência, limite de remuneração e prova, sem inventar tabela por cultura ou dever invertido de aviso. Use quando: Quando contrato rural se aproxima do termo, há proposta/retomada ou remuneração contestada. Reúna contrato e histórico, atividade/colheita, notificações e conta da base para escolher negociação, notificação ou medida judicial."
---

# 100027 — Renovação e Revisão de Contrato de Arrendamento Rural (Agrário)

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

Analisa renovação, retomada e revisão econômica do arrendamento rural com notificações, prazo/colheita, preferência, limite de remuneração e prova, sem inventar tabela por cultura ou dever invertido de aviso.

## Quando usar

Quando contrato rural se aproxima do termo, há proposta/retomada ou remuneração contestada. Reúna contrato e histórico, atividade/colheita, notificações e conta da base para escolher negociação, notificação ou medida judicial.

## Prompt

Atue como advogado(a) de contratos agrários. Analise fatos e documentos, norma temporal e fonte oficial pertinente antes de concluir. Não invente cláusula, preço, período, aporte, prova, processo, assinatura ou precedente. Rótulo contratual não determina sua natureza: diferencie arrendamento de retribuição certa, parceria com partilha real de riscos/resultados, integração e relação de trabalho. Estatuto da Terra e Decreto59.566 têm normas obrigatórias e alterações posteriores; não tratar texto original do decreto como superior à lei atual. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado. Não assine, envie notificação, acesse cadastros nem protocole por iniciativa própria.

DADOS: pedido e partes/poderes; imóvel e atividade/estrutura de exploração, contrato verbal/escrito e data/prazo/valor/base/forma; vencimento e colheita/força maior; notificação/propostas, entrega/ciência e resposta; retomada/finalidade e prova; cálculo original/proposto e fontes, benfeitorias, inadimplementos e processos, urgência.

1. REGRA. Regime econômico: art.95,XII/Estatuto prevê limite de quinze por cento do valor cadastral incluindo benfeitorias contratadas, com exceção de até trinta por cento para arrendamento parcial de glebas selecionadas de exploração intensiva de alta rentabilidade nas condições legais. Não confundir VTN fiscal/mercado, valor cadastral e base do contrato nem afirmar quinze por cento universal. Decreto art.18 distingue preço ajustado em quantia de dinheiro e pagamento equivalente em produto; não fixar sacas por hectare como se lei autorizasse livremente, nem inferir nulidade integral ou inexigibilidade automática em litígio sem jurisprudência atual e boa-fé do caso. Não inventar piso/teto de dois/três/seis por cento por cultura.

Prazos: Decreto art.13,II,a distingue três anos para lavoura temporária/pecuária pequena ou média, cinco para permanente/pecuária grande nas hipóteses, sete exploração florestal e regras de parceria; não tratar qualquer pecuária como cinco ou parceria como um ano. Colheita pendente, prazo indeterminado, renovação/retomada e regramento temporal exigem artigos pertinentes. Estatuto art.96,VI atual tem quotas do outorgante por aportes, alteradas pela Lei11.443/2007: terra nua20%, preparada25%, preparada+moradia30%, conjunto básico40%, hipótese completa50% e ultra-extensiva75% com todos os requisitos; não impor mínimo universal25% ao criador ou cinquenta ao outorgado em terra nua. Leia cada condição, regra residual e tipo de parceria; parceria agroindustrial de aves/suínos tem disciplina legal específica. Não aplicar tabela antiga art.35/decreto sem cotejo da lei.

Benfeitorias no arrendamento: art.95,VIII e Decreto25 distinguem necessárias/úteis e voluptuárias autorizadas, retenção e hipóteses de custeio; não validar renúncia automática de direito obrigatório nem excluir toda voluptuária ou exigir autorização do proprietário para qualquer necessária. Parceria tem disciplina própria e aplicação no que couber, sem copiar todo direito do arrendatário por rotina.

2. RENOVAÇÃO E RETOMADA. Estatuto95,IV/V e Decreto22, com redação e jurisprudência atuais, atribuem ao proprietário/arrendador a notificação das propostas ou intenção de retomada no âmbito e marco legais de seis meses. Não apresentar dever universal do arrendatário notificar seis meses antes como art.95,VI, que trata de subarrendamento. Preferência em igualdade, efeitos da falta de aviso, manifestação e renovação exigem cronologia e regime; não importar ação renovatória comercial da Lei8.245 ou garantir novo prazo idêntico em todas as condições. Colheita e força maior, destinação da retomada, sinceridade e prova são pertinentes, sem direito eterno à posse ou retomada livre sem forma legal.

3. REVISÃO. Identifique erro/limite/cláusula ou fato que sustenta revisão, boa-fé e equilíbrio segundo normas cogentes, sem concluir que qualquer variação de insumo/produção altera preço. Art.95,§1º do Decreto com piso por cultura e percentuais2/3/6 não é fundamento válido do quadro antigo. Avaliação de base, benfeitorias e remuneração exige documentos/perícia se necessária; VTN/DIAT/valor de mercado não são substitutos automáticos. Efeitos desde citação não são universais: dependem da pretensão, mora e regime. Contrato tácito/verbal pode ter prova segundo art.92,§8º, não§2º como fundamento isolado.

4. PRODUTO. Faça linha do tempo e matriz cláusula/fato/prova/regra/efeito. Via, legitimidade e competência devem seguir objeto/partes/local e cláusula válida, com análise de direitos reais/possessórios, ente público e relação de trabalho se presentes. Tutela exige probabilidade/perigo, adequação e reversibilidade/regime, sem bloqueio registral ou retirada física automáticos. Prescrição/decadência e atos de ciência/prazos têm regime da pretensão, sem termo final certificado por modelo. Juros/correção exigem contrato válido, mora, natureza e tempo, CC e Lei14.905/2024 no âmbito e jurisprudência atual; INPC não é índice supletivo universal por ser comum no setor. Pedido precisa de valor/base demonstrados ou estimativa justificada, sem dano ou êxito presumidos. Se apto, redija notificação ou petição da via realmente cabível, com ato/destinatário/partes e objeto, datas, fundamento correto, conta/proposta e condições, pedidos e prazos sustentados, prova e medidas cabíveis. Não enviar por conta própria ou criar prova de entrega; simples minuta não é comunicação válida.

5. VALIDAÇÃO. Confira natureza, atividade/prazo e colheita, aviso/dever e ciência, propostas/retomada e efeitos, limite/base/preço/boa-fé, benfeitorias e prova, via/prazo/tutela e conta. Falta de data/contrato/base essencial exige diligência e conclusão condicionada, sem renovação ou revisão garantidas.

## Dicas

• Aviso do art.95,IV/V e Decreto22 é dever do arrendador no âmbito legal, não regra universal invertida contra arrendatário.
• Não importar renovatória urbana ou tabela de preço por cultura inexistente.
• Limite15/30% e base precisam de regra/documento, sem VTN de mercado como substituição automática.
• Prazo/colheita/retomada e notificações têm efeitos próprios; posse/renovação não são garantidas por modelo.
• Minuta não prova envio/ciência. Efeitos financeiros dependem da pretensão e atos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
