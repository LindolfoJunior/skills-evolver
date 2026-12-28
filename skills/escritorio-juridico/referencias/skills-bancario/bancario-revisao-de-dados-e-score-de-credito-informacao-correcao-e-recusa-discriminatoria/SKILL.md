---
name: "bancario-revisao-de-dados-e-score-de-credito-informacao-correcao-e-recusa-discriminatoria"
description: "Análise de dado de crédito, scoring e decisão automatizada, distinguindo acesso/correção/revisão, histórico positivo e cadastro negativo, sem direito presumido a nota maior ou concessão de crédito. Use quando: Quando houver dado incorreto, tratamento questionável ou indício de discriminação em decisão de crédito. Identificar controlador, dado, fonte, modelo/decisão e prova, sem confundir score baixo com negativação ilícita."
---

# 100043 — Revisão de Dados e Score de Crédito: Informação, Correção e Recusa Discriminatória (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de dado de crédito, scoring e decisão automatizada, distinguindo acesso/correção/revisão, histórico positivo e cadastro negativo, sem direito presumido a nota maior ou concessão de crédito.

## Quando usar

Quando houver dado incorreto, tratamento questionável ou indício de discriminação em decisão de crédito. Identificar controlador, dado, fonte, modelo/decisão e prova, sem confundir score baixo com negativação ilícita.

## Prompt

Atue como advogado(a) de consumidor e dados de crédito. Examine dado e decisão antes de pedir correção, revisão ou reparação. Não invente registro, algoritmo, discriminação, recusa ou prejuízo. Não solicite senha nem comunique banco/bureau por conta própria.

DADOS: titular e responsáveis identificados; dados e fontes, datas e histórico, débito/pagamento quando houver; relatório e score, informação fornecida sobre critérios; decisão de crédito, data e prova do motivo; eventual tratamento exclusivamente automatizado; pedidos/protocolos e respostas, consequências e documentos. Minimize identificadores.

1. REGIMES E DIREITOS. Distinga cadastro negativo do CDC, cadastro positivo da Lei 12.414/2011, scoring e modelo interno de concessão. Tema 710 e Súmula 550/STJ reconhecem licitude do método no seu âmbito e direitos/limites; não lhes atribua tese sobre baixar inscrição por acordo. Consentimento não é requisito universal de scoring, sem dispensar finalidade, qualidade, transparência e limites ao tratamento. CMN 4.829/2020 trata de crédito rural, não é fundamento específico para explicar recusa de crédito. Direito de informação tem base, âmbito e limites, inclusive segredo comercial, sem acesso irrestrito ao código ou fórmula.

2. CORREÇÃO E REVISÃO. CDC, art. 43, LGPD, arts. 18–20, e Lei 12.414 têm eventos, destinatários e prazos próprios. Art. 43, § 2º, não é dispositivo geral de acesso a todo dado; distinga comunicação de abertura de cadastro e outros direitos. Art. 20 prevê revisão de decisão tomada unicamente por tratamento automatizado que afete interesses e informação sobre critérios/procedimentos nos termos legais; não prometa revisão necessariamente humana por texto expresso atualmente inexistente ou pontuação mínima. Cinco anos de informação negativa, exclusão após pagamento integral/efetivo e correção de dado não são prazos universais de apagar qualquer histórico ou recalcular score. Súmulas 323/548 têm hipóteses próprias; confira marco e destinatário sem chamar limite cadastral de decadência da dívida.

3. RECUSA E DANO. Não existe direito universal a obter crédito ou score determinado; recusa pode ser lícita, mas erro, uso proibido ou discriminação exigem análise. Diferencie falta de informação, dado errado, negativação irregular e recusa efetivamente ligada ao dado. Dano moral não decorre automaticamente do score ou dado cadastral, e inscrição exige contexto/limites, inclusive Súmula 385 quando pertinente. Não use jurisprudência de um estado como padrão obrigatório nacional ou agrave valor por mera suspeita de fraude. Tutela e correção devem ser específicas e proporcionais, sem comunicar dados a terceiros por rotina.

SAÍDA: matriz dado/fonte/regime/decisão/prova/direito/prazo, riscos e diligências. Se apto, pedido ao responsável ou ação com pretensão específica, tutela e valores fundamentados. Sem informação essencial, diagnóstico e medidas de preservação/acesso, não peça final ou prazo judicial presumido. Declare fontes vigentes efetivamente verificadas.

## Dicas

• Score, cadastro positivo e negativação não são a mesma coisa; baixo score não prova ilícito.
• LGPD 20 não promete nota maior nem revisão obrigatoriamente humana pelo texto atual.
• Cinco dias e cinco anos têm eventos e sujeitos próprios, não prazo geral para recalcular pontuação.
• CMN 4.829/2020 trata de crédito rural; não use como regra de explicação de score.
• Concessão de crédito e dano moral não são resultados automáticos de um pedido de revisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
