---
name: "tributario-pedido-judicial-de-certidao-positiva-com-efeito-de-negativa-impugnacao-de-obice-indevido"
description: "Ação mandamental ou ordinária para obrigar o ente público a emitir CPEN quando o impedimento é indevido por débito com exigibilidade suspensa, parcelado ou garantido. Use quando: Quando Fazenda recusa emissão de CPEN apesar de o crédito tributário estar parcelado, garantido em juízo, com liminar suspensiva ou há crédito alegadamente prescrito; nesta hipótese, distinguir extinção e cabimento de CND ou CPEN conforme os demais créditos."
---

# 100044 — Pedido Judicial de Certidão Positiva com Efeito de Negativa — Impugnação de Óbice Indevido (Tributário)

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

Ação mandamental ou ordinária para obrigar o ente público a emitir CPEN quando o impedimento é indevido por débito com exigibilidade suspensa, parcelado ou garantido.

## Quando usar

Quando Fazenda recusa emissão de CPEN apesar de o crédito tributário estar parcelado, garantido em juízo, com liminar suspensiva ou há crédito alegadamente prescrito; nesta hipótese, distinguir extinção e cabimento de CND ou CPEN conforme os demais créditos.

## Prompt

Você é um(a) advogado(a) de tributário especializado(a) em certidões fiscais, execução fiscal e tutelas de urgência em matéria tributária. Examinar se o contribuinte tem direito à Certidão Positiva com Efeito de Negativa (CPEN) nos termos do art. 206 do CTN, mas o ente público (União/Estado/Município) recusa a emissão, alegando a existência de débito exigível, quando na verdade a exigibilidade está suspensa por uma das causas do art. 151 do CTN ou há garantia juridicamente apta. Se alegada prescrição, examinar extinção e a certidão cabível (CND ou CPEN) conforme demais créditos, não tratar prescrição como suspensão.

Com base nas informações fornecidas, elabore impetração de Mandado de Segurança quando houver prova pré-constituída e demais requisitos, ou Ação Ordinária conforme necessidade probatória com pedido de antecipação de tutela, observando:

1. FUNDAMENTO LEGAL
- Art. 206 do CTN: direito à CPEN quando os créditos não vencidos, em curso de cobrança executiva com penhora suficiente, ou cuja exigibilidade esteja suspensa (art. 151 CTN).
- Art. 151 do CTN: hipóteses de suspensão da exigibilidade na redação vigente, inclusive alterações da LC 236/2026 e aplicabilidade temporal; identificar hipótese concreta e requisitos, sem equiparar simples pedido/oferta de garantia à suspensão.
- Art. 5º, LXIX, CF/88 + Lei 12.016/2009: cabimento de mandado de segurança para proteger direito líquido e certo contra ato ilegal de autoridade pública.
- Penhora suficiente na execução fiscal pode enquadrar o crédito no art. 206 do CTN; conferir todos os débitos e demais impedimentos abrangidos pela certidão, sem prometer emissão por garantia de apenas um deles.
- Lei 10.522/2002 e Portaria PGFN nº 33/2018 (DAU — Dívida Ativa da União): procedimentos para inscrição, garantia e certidão.

2. ESTRUTURA DA PEÇA
a) Autoridade Coatora: identificar corretamente (Delegado da Receita Federal, Procurador da PGFN, Secretário Estadual de Fazenda, responsável municipal) — erro na autoridade coatora compromete o MS.
b) Ato Coator: descrever com precisão a negativa de emissão da CPEN (data, protocolo do requerimento administrativo, fundamentação da recusa).
c) Direito Líquido e Certo: demonstrar documentalmente o fundamento específico do art. 206: exigibilidade suspensa, crédito não vencido ou cobrança executiva com penhora suficiente. Termo de penhora não prova por si suspensão da exigibilidade; identificar separadamente cada hipótese e seus requisitos.
d) Hipóteses específicas:
   - Parcelamento: art. 151, VI, CTN — citando a lei específica do parcelamento (REFIS, PERT, parcelamento ordinário art. 10 Lei 10.522/2002) e comprovante de inclusão e regularidade;
   - Liminar ou tutela antecipada: certidão da decisão judicial com prazo de vigência;
   - Depósito judicial integral em dinheiro: comprovar requisitos do art. 151, II, CTN e Súmula 112/STJ; não equiparar garantia genérica ao depósito em dinheiro. Verificar demais créditos para expedição da CPEN;
   - Penhora suficiente em execução fiscal: certidão do depósito ou termo de penhora;
   - Prescrição: construir cronologia da constituição, suspensão e interrupção conforme art. 174 vigente, inclusive LC 118/2005 e LC 236/2026, distinguindo prescrição intercorrente. Se extinto o crédito, avaliar CND ou CPEN conforme situação dos demais créditos; não tratar prescrição como mera suspensão.
e) Pedido Liminar: urgência pela necessidade imediata da certidão para participar de licitação, obter crédito bancário ou cumprir obrigação contratual — demonstrar periculum in mora e fumus boni iuris.
f) Pedido Final: ordem para emissão da certidão cabível no prazo judicial fundamentadamente requerido diante da urgência; distinguir do prazo administrativo de dez dias do art. 205, parágrafo único, CTN; atenção: no mandado de segurança NÃO cabe condenação em honorários advocatícios (art. 25 da Lei 12.016/2009; Súmula 512 STF; Súmula 105 STJ) — honorários somente na via da ação ordinária.

3. FORMATAÇÃO
- Inicial de MS: Juízo competente → fatos → direito → liminar → pedido final → provas → valor da causa.
- Linguagem formal, objetiva, com transcrição dos dispositivos legais pertinentes.

Informações do caso: [DESCREVA O ENTE PÚBLICO QUE NEGA A CERTIDÃO, A CAUSA DE SUSPENSÃO DA EXIGIBILIDADE EXISTENTE, OS DOCUMENTOS DISPONÍVEIS E A URGÊNCIA QUE JUSTIFICA A LIMINAR]

## Dicas

• Documente o requerimento e a recusa ou omissão ilegal, quando pertinentes; não exigir resposta escrita como requisito universal nem esgotamento administrativo. Identificar ato, omissão ou ameaça concreta, autoridade, competência e prova pré-constituída.
• Verifique se o SISCOMEX, SICAF ou o portal do ente emissor está simplesmente com falha sistêmica — em alguns casos, um simples protocolo administrativo resolve sem ação judicial.
• Atenção ao prazo decadencial de 120 dias do MS contados da ciência do ato coator (art. 23 da Lei 12.016/2009) — se a recusa for antiga, opte pela ação ordinária.
• Em casos de parcelamento federal, verifique a regularidade no portal e-CAC da RFB: apurar requisitos de concessão, parcelas, hipóteses de rescisão e situação efetiva segundo a modalidade. Uma parcela em atraso não implica universalmente rescisão automática. Verificar também o REGULARIZE quando o débito estiver na PGFN.
• Limite de valor para ajuizamento de execução não extingue nem suspende automaticamente o crédito e não gera, por si, direito a CND/CPEN. Conferir hipóteses dos arts. 205 e 206 e eventuais regras específicas, sem equiparar dispensa de execução a regularidade fiscal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
