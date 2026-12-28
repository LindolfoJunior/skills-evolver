---
name: "agrario-acao-de-indenizacao-por-desapropriacao-para-construcao-de-obras-publicas-em-area-rural"
description: "Analisa indenização por obra pública rural conforme desapropriação direta/indireta, servidão ou outro ato, com fase, responsável, avaliação e danos efetivos, sem pedir complementação em via universal. Use quando: Quando obra pública ou delegada afeta imóvel rural e há discussão do ato/preço/danos. A natureza da intervenção e a fase determinam a via; oferta baixa não transforma expropriatória regular em indireta."
---

# 100051 — Ação de Indenização por Desapropriação para Construção de Obras Públicas em Área Rural (Agrário)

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

Analisa indenização por obra pública rural conforme desapropriação direta/indireta, servidão ou outro ato, com fase, responsável, avaliação e danos efetivos, sem pedir complementação em via universal.

## Quando usar

Quando obra pública ou delegada afeta imóvel rural e há discussão do ato/preço/danos. A natureza da intervenção e a fase determinam a via; oferta baixa não transforma expropriatória regular em indireta.

## Prompt

Atue como advogado(a) de direito agrário, administrativo e processual civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente domínio, ato, ciência, produtividade, avaliação, índice, cálculo, laudo, decisão, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Dado ausente exige diligência; não confirma vício ou direito à indenização. Não notifique, negocie, assine, levante valores, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com revisão jurídica e técnica apropriada.

DADOS: partes/direito/poderes e executor/responsável; imóvel/origem/perímetro/área afetada e remanescente; decreto/autorizações, finalidade/obra e atos materiais; processo, ciência/citação, posse e decisões; laudos/oferta/depósitos/acordos/pagamentos, ônus e terceiros; danos e prova produtiva; cálculo/objetivo e urgência.

1. CLASSIFICAÇÃO/VIA. CF 5º,XXIV eDL 3.365 regem utilidade pública, não toda regra da reforma agrária por localização rural. Decreto e ação regular com oferta baixa pedem defesa/impugnação na fase adequada, não inicial autônoma universal ou desapropriação indireta só por não concordar com depósito. Obra em faixa pode ser servidão(DLart.40), ocupação temporária(36) ou dano remanescente(27/37); desapropriação indireta requer incorporação/pressupostos concretos, comTema1019/prazo/transição no âmbito, sem fundamento genéricoCC205. Identifique expropriante/competência/delegação e executor: concessionária autorizada, DNIT, ente e ANEEL não são réus intercambiáveis. Distinguir direito próprio, domínio/posse e beneficiário de cada dano.

2. ATO/DEFESA. DL 3.365, arts.9º/20, limita questões na expropriatória; legalidade do decreto e preço/vício processual têm vias a examinar. Arts.10/10-A/B distinguem caducidade do decreto, oferta/silêncio como rejeição, acordo/mediação/arbitragem e ação, com pressupostos. Art.15 disciplina imissão provisória por expropriante/depósito/urgência; não instruir expropriado a pedir imissão para discutir valor. Levantamento dos arts.33–34-A exige hipótese/documentos/decisão e não é ato automático. Não substituir exame de prazo por recomendação genérica de protocolo urgente.

3. AVALIAÇÃO/DANOS. VALORAÇÃO. Identifique laudo administrativo da oferta, perícia judicial e parecer do assistente: não são o mesmo ato nem têm prazo/via de impugnação iguais. Lei 8.629, art. 12, e LC 76, arts. 5º/9º/12, no âmbito agrário, DL 3.365, arts. 26–27, no próprio âmbito, exigem exame de valor de mercado, data-base e componentes, sem VTN da DITR como teto ou preço obrigatório. No regime agrário, vegetação natural integra o preço da terra e não autoriza pagamento separado que duplique valor ou exceda mercado; discrimine benfeitorias indenizáveis, culturas e estado/data. Benfeitorias posteriores à vistoria não são todas excluídas pelo art. 17 da Lei 8.629: examine natureza, data, autorização e norma própria, inclusive DL 3.365, art. 26, no que couber. Proteção ambiental, posse de terceiros e domínio podem alterar objeto/prova sem eliminar automaticamente todo valor.

Liste erro demonstrado e efeito no valor: área/identidade, aptidão/localização/acesso, amostras e comparabilidade, método, ajustes/depreciação, infraestrutura/culturas, remanescente e dupla contagem. Norma técnica ABNT e manual Incra precisam de edição/requisitos efetivamente acessados e método justificável por profissional habilitado; não inventar mínimo universal de três/cinco amostras, exigir sempre Ross-Heidecke ou credencial privada como condição legal. Sem acesso ao padrão técnico, declare limite e peça verificação específica, sem certificar conformidade. Laudo particular ajuda, mas não é requisito universal para ter acesso à Justiça nem torna obrigatória sua conclusão. Perito judicial não vincula o juiz sem exame motivado.

PAGAMENTO/ACESSÓRIOS. Separe oferta, depósito levantável, diferença judicial, emissão/resgate de TDA, dinheiro e requisitório, com normas por período e título. CF 184 e Lei 8.629, art. 5º, preveem TDA e dinheiro para benfeitorias úteis/necessárias, com hipóteses consensuais específicas; § 8º submete diferença judicial acima da oferta corrigida ao art. 100, inclusive terra nua. LC 76, arts. 10/14–17, deve ser cotejada com alterações/revogações, sem usar caput revogado ou impor toda complementação em TDA. Oferta em títulos não é dinheiro disponível nem pagamento imediato.

Juros compensatórios, moratórios, correção e lucros cessantes têm objetos/bases/períodos diferentes. Não pedir 12% ou 6% universalmente sobre toda indenização. Na reforma agrária confronte Lei 8.629, art. 5º, § 9º, taxa dos títulos/oferta real e vedação de compostos, com DL 3.365, art. 15-A, § 1º, redação Lei 14.620/2023 e controle/jurisprudência temporal pertinente: não transportar automaticamente regra de utilidade pública. No âmbito do DL 3.365, leia arts.15-A/15-B, redações/controle e ADI2.332/embargos, base da diferença e indisponibilidade da oferta, data de aquisição e prova dos danos. Não afirmar modulação de efeitos concedida na ADI2.332: os embargos rejeitaram essa pretensão. Coisa julgada tem exame próprio; Tema1429/STF trata dessa questão, sem resultado de mérito presumido. Andamento até16/11/2026 e despacho de04/11 publicado06/11 admitem amici, não constituem tese de mérito. Tema1073/STJ restringe aplicação das Súmulas12/70/102 a situações até12/01/2000; não contar mora sempre do trânsito nem somar encargos mecanicamente. Índices/requisitórios dependem de fase, ente, título e alterações EC113/EC136, sem IPCA-E ou Selic universal. Não duplicar perda de renda já indenizada por juros compensatórios em lucros cessantes ou incluir safra/valor de exploração duas vezes.

Honorários e despesas exigem sucumbência/base e regime: não direito automático de20% pelo art.19 da LC 76; coteje DL 3.365, art.27, §§1º/3º, e controle constitucional, sem repetir teto nominal declarado inconstitucional. Levantamento parcial/integral exige hipótese, domínio/ônus/terceiros, tributos/editais e decisão, nos artigos próprios; não recomendar saque imediato autônomo nem dizer que não sacar por rotina elimina todos os juros.

4. PRODUTO/VALIDAÇÃO. Se apto, faça medida correta: contestação/manifestação pericial, ação por intervenção configurada ou pedido em fase própria, com juízo/partes/cabimento/prazo, cronologia, direito eárea, ato/perda efetiva, norma, avaliação/cálculo sustentados, quesitos/prova e pedidos compatíveis de preço/dano/remanescente/acessórios. Depreciação/isolamento/perda de acesso ao remanescente exige nexo e prova, sem extensão integral automática. Não somar valor depropriedade íntegra com indenização integral de servidão/mesmodano. Confira classificação, ente/legitimidade/foro, fase,prazo, oferta e levantamento, área/remanescente, valor e acessórios por período, direitos de terceiros e suporte dos pedidos. Com lacuna essencial, diagnóstico/diligências e minuta condicionada, sem indenização/saque certificados.

## Dicas

• Oferta baixa em expropriatória regular não vira desapropriação indireta automaticamente.
• Linha/duto podem configurar servidão; obra não implica preço de toda fazenda.
• Identifique executor/ente e regra de delegação, sem ANEEL como ré universal.
• Expropriado não pede imissão do expropriante nem saca depósito por iniciativa própria.
• Remanescente e renda pedem prova e sem duplicação com valor/acessórios já indenizados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
