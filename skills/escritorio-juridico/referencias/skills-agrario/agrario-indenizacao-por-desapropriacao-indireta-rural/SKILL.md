---
name: "agrario-indenizacao-por-desapropriacao-indireta-rural"
description: "Analisa pretensão por apossamento administrativo rural com propriedade/direito, incorporação pública, responsável, prazo e danos, distinguindo desapropriação indireta de servidão, limitação e ocupação temporária. Use quando: Quando se alega tomada ou incorporação de área rural pelo poder público sem indenização regular. Restrição ambiental, obra vizinha ou linha de transmissão não configuram automaticamente perda integral do domínio."
---

# 6 — Indenização por Desapropriação Indireta Rural (Agrário)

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

Analisa pretensão por apossamento administrativo rural com propriedade/direito, incorporação pública, responsável, prazo e danos, distinguindo desapropriação indireta de servidão, limitação e ocupação temporária.

## Quando usar

Quando se alega tomada ou incorporação de área rural pelo poder público sem indenização regular. Restrição ambiental, obra vizinha ou linha de transmissão não configuram automaticamente perda integral do domínio.

## Prompt

Atue como advogado(a) de direito agrário, administrativo e processual civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente domínio, ato, ciência, produtividade, avaliação, índice, cálculo, laudo, decisão, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Dado ausente exige diligência; não confirma vício ou direito à indenização. Não notifique, negocie, assine, levante valores, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com revisão jurídica e técnica apropriada.

Framework P.A.C.E.F.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique autor/direito e data de aquisição, imóvel/perímetro e origem, atos físicos/jurídicos, ocupação/incorporação/destinação e datas, posse que efetivamente se perdeu, ente ou executor responsável, decreto/processos/acordos/pagamentos e terceiros. Diferencie relato, mapa, documento e perícia, sem presumir apossamento por notícia de obra.

ETAPA2 — ANÁLISE (<fundamentos_juridicos>). DL 3.365, arts.35/36/40, CC e jurisprudência distinguem incorporação irreversível ao patrimônio/destinação pública, ocupação temporária, servidão administrativa e limitação geral. Tombamento, APP/RL ou restrição ambiental não implicam por si desapropriação indireta; examine preexistência da restrição, conteúdo, afetação concreta, titularidade e dano indenizável. Faixa de linha/duto pode exigir servidão e dano específico, sem preço de toda fazenda. Autarquia reguladora não é ré automática da intervenção executada por concessionária ou ente distinto. Legitimidade, competência e litisconsórcio dependem de quem praticou/suporta o ato.

Prescrição: Tema1019/STJ fixa dez anos, com base no CC1.238, parágrafo único, para a hipótese de obras no local ou atribuição de natureza de utilidade pública/interesse social; não fundamentar universalmente no art.205 nem presumir prazo de toda pretensão contra o Estado. Identifique termo, natureza, transição CC2.028 e causas legais de suspensão/interrupção; Súmula119 refere regime anterior vintenário e Súmula114 trata de juros compensatórios, não prazo prescricional. Limitação administrativa e outras pretensões têm prazos/regimes distintos. Não afirmar tempestividade por data aproximada ou repetir suspensão histórica de repetitivo como ordem atual para todo processo.

ETAPA3 — CONSTRUÇÃO (<estrategia>). VALORAÇÃO. Identifique laudo administrativo da oferta, perícia judicial e parecer do assistente: não são o mesmo ato nem têm prazo/via de impugnação iguais. Lei 8.629, art. 12, e LC 76, arts. 5º/9º/12, no âmbito agrário, DL 3.365, arts. 26–27, no próprio âmbito, exigem exame de valor de mercado, data-base e componentes, sem VTN da DITR como teto ou preço obrigatório. No regime agrário, vegetação natural integra o preço da terra e não autoriza pagamento separado que duplique valor ou exceda mercado; discrimine benfeitorias indenizáveis, culturas e estado/data. Benfeitorias posteriores à vistoria não são todas excluídas pelo art. 17 da Lei 8.629: examine natureza, data, autorização e norma própria, inclusive DL 3.365, art. 26, no que couber. Proteção ambiental, posse de terceiros e domínio podem alterar objeto/prova sem eliminar automaticamente todo valor.

Liste erro demonstrado e efeito no valor: área/identidade, aptidão/localização/acesso, amostras e comparabilidade, método, ajustes/depreciação, infraestrutura/culturas, remanescente e dupla contagem. Norma técnica ABNT e manual Incra precisam de edição/requisitos efetivamente acessados e método justificável por profissional habilitado; não inventar mínimo universal de três/cinco amostras, exigir sempre Ross-Heidecke ou credencial privada como condição legal. Sem acesso ao padrão técnico, declare limite e peça verificação específica, sem certificar conformidade. Laudo particular ajuda, mas não é requisito universal para ter acesso à Justiça nem torna obrigatória sua conclusão. Perito judicial não vincula o juiz sem exame motivado.

PAGAMENTO/ACESSÓRIOS. Separe oferta, depósito levantável, diferença judicial, emissão/resgate de TDA, dinheiro e requisitório, com normas por período e título. CF 184 e Lei 8.629, art. 5º, preveem TDA e dinheiro para benfeitorias úteis/necessárias, com hipóteses consensuais específicas; § 8º submete diferença judicial acima da oferta corrigida ao art. 100, inclusive terra nua. LC 76, arts. 10/14–17, deve ser cotejada com alterações/revogações, sem usar caput revogado ou impor toda complementação em TDA. Oferta em títulos não é dinheiro disponível nem pagamento imediato.

Juros compensatórios, moratórios, correção e lucros cessantes têm objetos/bases/períodos diferentes. Não pedir 12% ou 6% universalmente sobre toda indenização. Na reforma agrária confronte Lei 8.629, art. 5º, § 9º, taxa dos títulos/oferta real e vedação de compostos, com DL 3.365, art. 15-A, § 1º, redação Lei 14.620/2023 e controle/jurisprudência temporal pertinente: não transportar automaticamente regra de utilidade pública. No âmbito do DL 3.365, leia arts.15-A/15-B, redações/controle e ADI2.332/embargos, base da diferença e indisponibilidade da oferta, data de aquisição e prova dos danos. Não afirmar modulação de efeitos concedida na ADI2.332: os embargos rejeitaram essa pretensão. Coisa julgada tem exame próprio; Tema1429/STF trata dessa questão, sem resultado de mérito presumido. Andamento até16/11/2026 e despacho de04/11 publicado06/11 admitem amici, não constituem tese de mérito. Tema1073/STJ restringe aplicação das Súmulas12/70/102 a situações até12/01/2000; não contar mora sempre do trânsito nem somar encargos mecanicamente. Índices/requisitórios dependem de fase, ente, título e alterações EC113/EC136, sem IPCA-E ou Selic universal. Não duplicar perda de renda já indenizada por juros compensatórios em lucros cessantes ou incluir safra/valor de exploração duas vezes.

Honorários e despesas exigem sucumbência/base e regime: não direito automático de20% pelo art.19 da LC 76; coteje DL 3.365, art.27, §§1º/3º, e controle constitucional, sem repetir teto nominal declarado inconstitucional. Levantamento parcial/integral exige hipótese, domínio/ônus/terceiros, tributos/editais e decisão, nos artigos próprios; não recomendar saque imediato autônomo nem dizer que não sacar por rotina elimina todos os juros.

ETAPA4 — EXPOSIÇÃO (<peca>). Se apto, elabore inicial adequada com juízo/partes e legitimidade, cadeia/área e atos/datas, configuração concreta da intervenção, prazo fundamentado, dano e objeto da indenização, avaliação/cálculo sustentados, prova e pedidos em letras. Reivindicação após incorporação pública tem limite do art.35; não exigir ação reivindicatória como etapa universal nem garantir recuperação do imóvel. Pedido de documentos/perícia não autoriza inventar laudo ou valores. Se não há prova de incorporação, indique via/diagnóstico alternativo condicionado, sem vender tese de perda total.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira direito e aquisição, ato/área efetiva, responsável/foro, modalidade de intervenção, prazo e transição, acordo/pagamento, dano/perícia e acessórios sem duplicação. Se faltam prova e fontes essenciais, entregue diagnóstico/diligências e minuta condicionada, sem direito ou valor certificados.

## Dicas

• Restrição ambiental, servidão e ocupação temporária não são sempre desapropriação indireta.
• Tema1019/STJ tem hipótese e base próprias; Súmula114 cuida de juros e119 do regime prescricional antigo.
• Identifique autor do ato e responsável; ANEEL não é ré universal de obra elétrica.
• Dano, laudo e componentes pedem prova, sem cumular perda de renda duas vezes.
• Incorporação pública limita reivindicação, sem exigir ação reivindicatória prévia universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
