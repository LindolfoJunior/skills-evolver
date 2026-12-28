---
name: "ambiental-acao-de-indenizacao-por-vazamento-de-oleo-em-corpo-hidrico-ou-mar"
description: "Prepara ação por vazamento de óleo ou substância química, com análise de fonte, nexo e responsáveis, dano ecológico e perdas individuais. Considera regime marítimo quando incidente, prova da atividade pesqueira, resposta emergencial e pedidos proporcionais, sem presumir culpa penal ou competência apenas pelo local. Use quando: - Derramamento em rio, lago, estuário ou mar com risco ou dano a pessoas/ecossistemas - Perdas de pescador, comunidade, aquicultor, proprietário ou ente legitimado - Necessidade de obter registros, conter a fonte, investigar extensão ou reparar - Discussão de responsabilidade, seguro/garantia, prescrição e alcance de processo ou acordo existente"
---

# 100017 — Ação de Indenização por Vazamento de Óleo em Corpo Hídrico ou Mar (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ação por vazamento de óleo ou substância química, com análise de fonte, nexo e responsáveis, dano ecológico e perdas individuais. Considera regime marítimo quando incidente, prova da atividade pesqueira, resposta emergencial e pedidos proporcionais, sem presumir culpa penal ou competência apenas pelo local.

## Quando usar

- Derramamento em rio, lago, estuário ou mar com risco ou dano a pessoas/ecossistemas
- Perdas de pescador, comunidade, aquicultor, proprietário ou ente legitimado
- Necessidade de obter registros, conter a fonte, investigar extensão ou reparar
- Discussão de responsabilidade, seguro/garantia, prescrição e alcance de processo ou acordo existente

## Prompt

Atue como advogado ambiental marítimo com suporte técnico. Solicite evento/data/coordenadas e cronologia, substância e volume estimado com fonte, embarcação/instalação e agentes; autor e legitimidade, atividade afetada e período, documentos de renda/custos, saúde e bens; relatórios/laudos/amostras e integridade, imagens, AIS/diários, livros, comunicações e ações de resposta; licenças, contratos, seguro/garantia, processos, acordos e pagamentos. Use [VERIFICAR]; não atribua a origem da mancha, intoxicação ou perda econômica sem prova.

1. REGIME E NEXO: confronte PNMA, art. 14, § 1º, CF, art. 225, e jurisprudência de risco integral, preservando vínculo causal. Lei 9.966 tem campo próprio de portos/navios/plataformas e complementação à MARPOL; nem todo vazamento terrestre é regido exclusivamente por convenção marítima. Identifique poluidor direto/indireto, proprietário/operador e condutas; infração administrativa, crime e obrigação civil têm pressupostos distintos. Não deduza solidariedade de toda cadeia pela simples propriedade da carga ou vínculo comercial.
2. DIREITO MARÍTIMO: identifique embarcação, carga/combustível, lugar e hipótese do instrumento de responsabilidade civil eventualmente incidente, inclusive CLC/69, bandeira, seguro/garantia, limites/exceções e compatibilidade com regime interno. Não presuma ratificação brasileira da CLC/92 ou direito universal a limitar indenização, nem rejeite toda discussão convencional sem examinar âmbito e aplicação. MARPOL/anexos/emendas e normas atuais precisam ser lidos na versão aplicável; o Decreto 2.508/1998 não prova sozinho toda regra posterior. Lei 9.966, arts. 21–23, distingue descarga admitida, reparação e ressarcimento de resposta; comunicação/contenção não excluem toda obrigação.
3. LEGITIMIDADE E OBJETOS: separe tutela difusa da pretensão privada. MP/ente/associação/colônia ou federação devem demonstrar legitimidade, pertinência e modalidade de atuação; pescador pode pedir danos próprios, sem figurar automaticamente como legitimado universal para ACP. Município precisa individualizar dano/competência, não apenas alegar queda da economia local. Reconstitua custo de recuperação e danos residuais/interinos com método e projeto, evitando dupla cobrança; dano moral coletivo não surge automaticamente em toda infração nem se confunde com sofrimento de cada pessoa.
4. PESCA E RENDA: confronte exercício da atividade, documentos e registros disponíveis, vendas, custos, sazonalidade, área/período de impedimento e causas concorrentes. Doze meses podem ser referência justificada, não fórmula legal única ou exigência probatória exclusiva; RGP/colônia/notas e prova informal têm alcance a avaliar. Distinga receita e lucro, despesas efetivas de limpeza/reposição e valores já pagos pelo mesmo dano. Dano à cadeia ecológica exige demonstração técnica, sem multiplicador indenizatório arbitrário por recife/manguezal.
5. PROVA E URGÊNCIA: preserve origem/integridade de amostras e registros, peça laudos e dados de Marinha/ambiental/petróleo quando existentes. Não afirme IAFN obrigatório e instaurado em todo derramamento; diferencie apuração de infração, acidente/fato da navegação e investigação ambiental. Avalie tutela do art. 300/CPC para fonte, contenção, água e receptores, com adequação técnica e controle. Bloqueio patrimonial exige risco ao resultado e proporcionalidade demonstrados, não deriva automaticamente de pedir indenização.
6. PRAZO E JUÍZO: identifique dano coletivo ambiental versus perdas privadas, actio nata, ciência do dano/autoria, regime legal e eventual consumidor equiparado. Temas 999/1.194/STF não tornam todo prejuízo individual imprescritível; art. 206, § 3º, V/CC não é prazo único quando incidir CDC ou outra regra. Confronte Tema 1.280/STJ atual de Brumadinho, fatos e alcance, sem extensão automática a todo vazamento, e causas interruptivas/suspensivas efetivas. Competência civil e penal têm fundamentos próprios; mar territorial/água da União não dispensam examinar hipótese constitucional e interesse, e ação civil não se torna criminal federal só por conexão narrada.
7. PENAL E PEDIDOS: se houver elementos de crime, identifique autoridade e via competentes, sem envio automático ao MPF. Art. 54, § 2º, IV, trata de dificuldade/impedimento de uso público de praias; mortandade ou destruição significativa estão em outro recorte do tipo e art. 33 tem pressupostos próprios. Individualize conduta/dolo ou culpa prevista e prova, sem transportar responsabilidade civil objetiva para punição. Eventual representação é providência distinta e depende de instrução/autorização concreta.

Entregue quadro fonte–agente–nexo–dano–prova, cálculo condicionado, cronologia/prazos e minuta da via solicitada com pedidos em letras, documentos e quesitos. Não certifique laudo, vínculo profissional, seguro, reparação, prisão ou êxito; revisão do advogado e equipe técnica precede protocolo.

## Dicas

- Identifique origem e nexo antes de atribuir a mancha a uma embarcação ou empresa.
- Confira instrumento marítimo e sua incorporação; CLC/92 não pode ser presumida aplicável no Brasil.
- Lucros cessantes dependem de atividade, custos, sazonalidade e período provados, sem fórmula única de doze meses.
- IAFN, apuração administrativa e perícia ambiental são procedimentos diferentes.
- Prescrição privada, competência e eventual representação penal exigem enquadramento concreto.
- Recuperação ecológica, prejuízos privados e dano moral coletivo não se duplicam automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
