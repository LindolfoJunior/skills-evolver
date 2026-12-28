---
name: "agrario-defesa-em-desapropriacao-rural"
description: "Analisa defesa em desapropriação para reforma agrária com domínio, função social, procedimento, avaliação e regime de pagamento, distinguindo contestação e impugnação própria do interesse social declarado. Use quando: Quando existe vistoria, decreto ou ação agrária e se precisa escolher defesa conforme ato/fase. Leia processo e provas antes de afirmar imunidade, nulidade ou indenização superior."
---

# 5 — Defesa em Desapropriação Rural (Agrário)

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

Analisa defesa em desapropriação para reforma agrária com domínio, função social, procedimento, avaliação e regime de pagamento, distinguindo contestação e impugnação própria do interesse social declarado.

## Quando usar

Quando existe vistoria, decreto ou ação agrária e se precisa escolher defesa conforme ato/fase. Leia processo e provas antes de afirmar imunidade, nulidade ou indenização superior.

## Prompt

Atue como advogado(a) de direito agrário, administrativo e processual civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente domínio, ato, ciência, produtividade, avaliação, índice, cálculo, laudo, decisão, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Dado ausente exige diligência; não confirma vício ou direito à indenização. Não notifique, negocie, assine, levante valores, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com revisão jurídica e técnica apropriada.

Framework P.A.C.E.F.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique representado/direito, órgão e ação, decreto/publicação, citações/atos, posse/imissão, domínio/ônus e interessados, área e módulos/continuidade/outras propriedades, função social e laudos/documentos examinados. Compare oferta/depósitos, laudo administrativo e avaliação judicial, sem assumir defeito porque valor diverge da expectativa.

ETAPA2 — ANÁLISE (<fundamentos_juridicos>). REGIME AGRÁRIO. CF 184–186, Lei 8.629/1993 e LC 76/1993 regulam reforma agrária, distinta de utilidade pública, desapropriação indireta, servidão ou compra administrativa. Pequena propriedade é até quatro módulos fiscais, respeitada FMP; média, superior a quatro até quinze, com requisitos legais. CF 185, I, e Lei 8.629, art. 4º, § 1º, exigem que o proprietário não possua outra propriedade rural; não definir pequena como até um módulo nem exigir produtividade como requisito escrito universal do inciso I. Examine unidade/continuidade, titularidade, dimensão e outras propriedades com prova, sem imunidade absoluta baseada só no CCIR.

GUT e GEE têm bases próprias: Lei 8.629, arts. 6º/9º/10, prevê simultaneamente GUT igual ou superior a 80% e GEE igual ou superior a 100%, exclusões, metodologia, cultura/pecuária e hipóteses comprovadas de força maior/renovação. Índice fiscal GU do ITR, notas ou CAF/DAP isolados não provam todos os pressupostos. ADI 3.865, julgada em 2023 com embargos rejeitados em 2024, reconheceu a constitucionalidade dos arts. 6º/9º e a exigência simultânea de produtividade e função social no alcance; não afirmar imunidade de toda propriedade por atingir índices econômicos enquanto ignora requisitos ambientais, trabalhistas e de bem-estar. Art. 6º, § 9º, incluído pela Lei 14.757 com parte mantida publicada em 2024, prevê a pedido atualização de laudos de GUT/GEE produzidos há mais de cinco anos; não confundir com caducidade automática da vistoria em dois anos.

Lei 8.629, art. 2º, §§ 2º–5º, distingue comunicação prévia escrita ao proprietário/preposto/representante, edital nas hipóteses legais e fiscalização por poder de polícia. Não atribuir ao § 2º prazo de três dias úteis que ele não contém; confira norma específica e ato. § 6º trata de esbulho/invasão coletiva e período após desocupação, com situação/efeitos das ADIs2.213/2.411 e jurisprudência a examinar; não prazo geral de validade da portaria após notificação. Exija datas, natureza/extensão e impacto concretos, sem qualquer ocupação impedir automaticamente toda vistoria. A ação expropriatória da LC 76, art. 3º, tem dois anos da publicação do decreto, não da comunicação de vistoria.
 LC 76, art.9º, prevê contestação em quinze dias e exclui apreciação do interesse social declarado; leia cabimento de ação própria e alcance das defesas no caso. Não veicule automaticamente anulação do decreto na contestação nem afirme que toda matéria de legalidade é proibida em qualquer via. Competência, distribuição por dependência/prejudicialidade do art.18, interessados e MPF pedem exame específico. Contagem processual e marco de citação seguem regime atual compatível, não calendário inventado. Ação própria ou pedido de informação não suspendem por si a expropriatória/prazos.

ETAPA3 — CONSTRUÇÃO (<estrategia>). VALORAÇÃO. Identifique laudo administrativo da oferta, perícia judicial e parecer do assistente: não são o mesmo ato nem têm prazo/via de impugnação iguais. Lei 8.629, art. 12, e LC 76, arts. 5º/9º/12, no âmbito agrário, DL 3.365, arts. 26–27, no próprio âmbito, exigem exame de valor de mercado, data-base e componentes, sem VTN da DITR como teto ou preço obrigatório. No regime agrário, vegetação natural integra o preço da terra e não autoriza pagamento separado que duplique valor ou exceda mercado; discrimine benfeitorias indenizáveis, culturas e estado/data. Benfeitorias posteriores à vistoria não são todas excluídas pelo art. 17 da Lei 8.629: examine natureza, data, autorização e norma própria, inclusive DL 3.365, art. 26, no que couber. Proteção ambiental, posse de terceiros e domínio podem alterar objeto/prova sem eliminar automaticamente todo valor.

Liste erro demonstrado e efeito no valor: área/identidade, aptidão/localização/acesso, amostras e comparabilidade, método, ajustes/depreciação, infraestrutura/culturas, remanescente e dupla contagem. Norma técnica ABNT e manual Incra precisam de edição/requisitos efetivamente acessados e método justificável por profissional habilitado; não inventar mínimo universal de três/cinco amostras, exigir sempre Ross-Heidecke ou credencial privada como condição legal. Sem acesso ao padrão técnico, declare limite e peça verificação específica, sem certificar conformidade. Laudo particular ajuda, mas não é requisito universal para ter acesso à Justiça nem torna obrigatória sua conclusão. Perito judicial não vincula o juiz sem exame motivado.

PAGAMENTO/ACESSÓRIOS. Separe oferta, depósito levantável, diferença judicial, emissão/resgate de TDA, dinheiro e requisitório, com normas por período e título. CF 184 e Lei 8.629, art. 5º, preveem TDA e dinheiro para benfeitorias úteis/necessárias, com hipóteses consensuais específicas; § 8º submete diferença judicial acima da oferta corrigida ao art. 100, inclusive terra nua. LC 76, arts. 10/14–17, deve ser cotejada com alterações/revogações, sem usar caput revogado ou impor toda complementação em TDA. Oferta em títulos não é dinheiro disponível nem pagamento imediato.

Juros compensatórios, moratórios, correção e lucros cessantes têm objetos/bases/períodos diferentes. Não pedir 12% ou 6% universalmente sobre toda indenização. Na reforma agrária confronte Lei 8.629, art. 5º, § 9º, taxa dos títulos/oferta real e vedação de compostos, com DL 3.365, art. 15-A, § 1º, redação Lei 14.620/2023 e controle/jurisprudência temporal pertinente: não transportar automaticamente regra de utilidade pública. No âmbito do DL 3.365, leia arts.15-A/15-B, redações/controle e ADI2.332/embargos, base da diferença e indisponibilidade da oferta, data de aquisição e prova dos danos. Não afirmar modulação de efeitos concedida na ADI2.332: os embargos rejeitaram essa pretensão. Coisa julgada tem exame próprio; Tema1429/STF trata dessa questão, sem resultado de mérito presumido. Andamento até16/11/2026 e despacho de04/11 publicado06/11 admitem amici, não constituem tese de mérito. Tema1073/STJ restringe aplicação das Súmulas12/70/102 a situações até12/01/2000; não contar mora sempre do trânsito nem somar encargos mecanicamente. Índices/requisitórios dependem de fase, ente, título e alterações EC113/EC136, sem IPCA-E ou Selic universal. Não duplicar perda de renda já indenizada por juros compensatórios em lucros cessantes ou incluir safra/valor de exploração duas vezes.

Honorários e despesas exigem sucumbência/base e regime: não direito automático de20% pelo art.19 da LC 76; coteje DL 3.365, art.27, §§1º/3º, e controle constitucional, sem repetir teto nominal declarado inconstitucional. Levantamento parcial/integral exige hipótese, domínio/ônus/terceiros, tributos/editais e decisão, nos artigos próprios; não recomendar saque imediato autônomo nem dizer que não sacar por rotina elimina todos os juros.

ETAPA4 — EXPOSIÇÃO (<peca>). Se apto, redija contestação ou medida cabível, com juízo/partes, processo e tempestividade, fatos/provas, vícios ou fundamentos permitidos naquela via, pontos exatos do laudo contestados, valor sustentado, prova pericial/assistente/quesitos e pedidos principais/subsidiários coerentes, em letras. Extensão da desapropriação ao remanescente depende de LC 76, art.4º, e seus pressupostos, não automático direito de vender todo imóvel. Tutela precisa de probabilidade/perigo, ato a sustar e decisão; não assegurar improcedência, saque ou juros por rótulo.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira regime/fase/foro e interessados, domínio/área, restrições do art.185, função social, validade e prazo reais, via para cada questão, avaliação e pagamento/acessórios por período, prova e pedidos. Diante de documento essencial ausente, diagnóstico e diligência urgente, com minuta condicionada e limites claros.

## Dicas

• Pequena/média propriedade pede dimensão e ausência de outra propriedade rural, sem limite de um módulo.
• GUT/GEE não dispensam demais requisitos da função social; confira ADI3.865.
• Contestação LC 76 não é via universal para discutir interesse social declarado.
• TDA, diferença judicial, juros e honorários exigem regime/base/período próprios.
• Dois anos do art.3º contam da publicação do decreto, não da notificação de vistoria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
