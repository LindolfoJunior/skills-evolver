---
name: "agrario-creditos-do-produtor-rural-contra-cooperativa-em-crise-ou-liquidacao"
description: "Analisa crédito, quota-parte ou direito à restituição do produtor contra cooperativa rural, verificando primeiro o regime de crise/liquidação e a via cabível, sem presumir sujeição da cooperativa agropecuária à LREF. Use quando: Quando cooperativa rural em crise não paga ou restitui valores/produtos ao cooperado ou terceiro. Confirme natureza da entidade, atos/decisões, regime e título antes de habilitar ou classificar crédito."
---

# 100043 — Créditos do Produtor Rural contra Cooperativa em Crise ou Liquidação (Agrário)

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

Analisa crédito, quota-parte ou direito à restituição do produtor contra cooperativa rural, verificando primeiro o regime de crise/liquidação e a via cabível, sem presumir sujeição da cooperativa agropecuária à LREF.

## Quando usar

Quando cooperativa rural em crise não paga ou restitui valores/produtos ao cooperado ou terceiro. Confirme natureza da entidade, atos/decisões, regime e título antes de habilitar ou classificar crédito.

## Prompt

Atue como advogado(a) de direito agrário, empresarial e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente atividade, registro, documento fiscal/contábil, natureza de crédito, garantia, ciência, prazo, decisão ou precedente. Separe fatos comprovados, alegações e hipóteses. Não registre empresa, negocie, vote, envie ou protocole por iniciativa própria. Entregue análise e minuta no alcance sustentado; falta essencial pede diligência precisa, sem direito ou proteção judicial presumidos.

DADOS: cooperativa/espécie/estatuto e situação registral, vínculo de associado ou terceiro, ato de dissolução/liquidação/publicações e decisões/processo, liquidante/administrador e comunicações; origem e titularidade do crédito/produto, datas/contratos/notas/depósito/conta/cotas/sobras/garantias; bens identificáveis/estoques, pagamentos, habilitações/impugnações já feitas e urgência.

1. REGIME PRIMEIRO. Lei 5.764, art.4 e CC 982, parágrafo único: cooperativa agropecuária comum é sociedade simples e não se submete por rotina a recuperação judicial/falência de empresário. AgInt no REsp 1.996.481/RS (2026) reafirma regime próprio e afasta aplicação analógica da LREF após suspensão legal esgotada. Distingua cooperativa médica/operadora e cooperativa de crédito, que têm legislação/exceções próprias; não importar exceção de outro setor para cooperativa agrícola. Lei 11.101, art.6 §13 trata também de atos cooperativos na recuperação do cooperado, não cria recuperação de toda cooperativa credora. Se há decisão concreta aplicando regime excepcional, obtenha fundamento, alcance e estado atual; não ignorar ordem vigente, nem supor sua validade global sem exame.

2. CRÉDITO/DIREITO. Separe entrega para comercialização/mandato, compra e venda, depósito com/sem título, adiantamento, quotas, sobras e prejuízos. Lei 5.764arts.79/82/83 exige estatuto/contrato e poderes sobre produto; produto remanescente não é automaticamente propriedade restituível do cooperado. Quota-parte integralizada não é crédito quirografário comum imediato por simples insolvência. Art. 24 §4, estatuto, desligamento/exigibilidade, perdas e liquidação importam; arts. 68/71–74 põem pagamento do passivo e reembolso de quotas em etapas próprias. Art. 89 trata de prejuízos e rateio, não direito universal de receber sobras. Não antecipar capital por ação autônoma para escapar credores nem garantir devolução integral.

3. LIQUIDAÇÃO COOPERATIVA. Leia Lei 5.764arts.63–78 e atos atuais aplicáveis: quem instaura/liquida, poderes, arrecadação, relação de créditos, prova, direitos preferenciais, pagamento proporcional e contas finais. A suspensão do art. 76 tem pressupostos de publicação e prazo próprio de um ano, com prorrogação no alcance legal por no máximo mais um; não é stay universal renovável indefinidamente. Confira fonte, decisão e situação real antes de contar efeitos, preservando juros/encargos no âmbito. Não inventar procedimento de habilitação LREF, dez dias ou assembleia judicial para toda liquidação. Incidente, cobrança, restituição ou oposição depende do regime e fato; norma/ato operacional essencial não recuperado limita a minuta.

4. LREF APENAS SE CABÍVEL. Se entidade/regime/decisão realmente a tornam aplicável, distinga fase e destinatário: art. 7 §1 prevê 15 dias do edital pertinente para habilitação/divergência ao administrador; art. 8 prevê 10 dias da publicação da relação do art. 7 §2 para impugnação ao juízo, não da homologação de qualquer quadro-geral. Art. 9 exige origem/classificação, garantia/prova e valor atualizado até a data do pedido recuperacional ou decreto falimentar conforme caso; não INPC até hoje universal. Art. 10 tem consequências próprias para retardatárias, inclusive distinção RJ/falência, voto, rateios/custas, momento e decadência legal, sem estender todas a qualquer hipótese. Art. 189 §1I conta dias corridos no âmbito.

Classificação falimentar atual do art. 83 não mantém IV/V revogados como classes de privilégio especial/geral; §6 remete esses créditos à classe própria quirografária. Quotas não são oponíveis à massa como crédito comum por art. 83 §2; direitos societários não se confundem com obrigações comutativas documentadas. Restituição arts. 85–93 depende de propriedade/objeto/hipótese e prova; os 15 dias do art. 85, parágrafo único se referem à entrega de coisa vendida a crédito antes do requerimento, não prazo geral para ajuizar restituição após falência. Não prometer êxito ou prioridade apenas por produto identificável.

5. PRODUTO/VALIDAÇÃO. Faça cronologia e matriz regime/ato/credor/título/prova/valor/garantia/exigibilidade/prazo/autoridade/lacuna. Se apto, redija medida dirigida ao liquidante/órgão/juízo correto com qualificação, interesse/legitimidade, fase/tempestividade, fatos, prova e pedidos proporcionais de reconhecimento, correção, reserva, exibição, restituição ou cobrança no alcance. Tutela exige pressupostos e decisão, sem retirada ou pagamento privilegiado informal. Confira natureza da cooperativa e operação, atos atuais, estatuto, titularidade, capital versus dívida, preferência e cálculo. Sem essencial, diagnóstico e diligência urgente/minuta condicionada; não certificar habilitação, classe, restituição ou recuperação/falência da cooperativa.

## Dicas

• Cooperativa agropecuária comum tem regime próprio; confirme antes de usar LREF.
• Quotas, sobras, perdas, depósito e crédito por venda têm fatos e regras distintos.
• Produto em estoque não garante restituição nem capital integralizado vira crédito comum automaticamente.
• Art. 89 da Lei 5.764 trata de prejuízos; não prometa sobras com base nele.
• Prazos e destinatário seguem regime/fase reais; edital e decisão precisam ser lidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
