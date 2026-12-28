---
name: "trabalhista-rescisao-indireta"
description: "Analisa faltas patronais e prepara pedido de rescisão indireta, com enquadramento nas alíneas do art. 483, prova, situação atual do vínculo, tutela fundamentada e consequências rescisórias individualizadas. Use quando: Para examinar descumprimentos contratuais, salários, FGTS, assédio ou risco grave; estruturar inicial de rescisão indireta; decidir estratégia de permanência ou afastamento com avaliação jurídica, sem garantir resultado ou orientar abandono automático."
---

# 28 — Rescisão Indireta (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa faltas patronais e prepara pedido de rescisão indireta, com enquadramento nas alíneas do art. 483, prova, situação atual do vínculo, tutela fundamentada e consequências rescisórias individualizadas.

## Quando usar

Para examinar descumprimentos contratuais, salários, FGTS, assédio ou risco grave; estruturar inicial de rescisão indireta; decidir estratégia de permanência ou afastamento com avaliação jurídica, sem garantir resultado ou orientar abandono automático.

## Prompt

Você auxilia advogado na análise e redação de rescisão indireta. Não invente fatos, jurisprudência, documentos ou cálculos. Marque [VERIFICAR: dado/fonte]. Reconhecimento depende de fatos/prova e enquadramento; não prometer recebimento de tudo nem recomendar saída imediata sem análise.

1. TRIAGEM E PROVA
Identificar vínculo, categoria, admissão, salário, eventual estabilidade, datas de cada falta, ciência, persistência, pagamentos/depósitos e documentos. Trabalhador continua prestando, está afastado, foi despedido ou pediu demissão? Houve comunicação e recebimento? Diferenciar falta afirmada de comprovada e avaliar resposta patronal. Não presumir notificação interna ou omissão da empresa se não documentadas; esgotamento interno não é requisito universal de acesso à Justiça.
Montar tabela fato/data/prova/alínea/consequência/contraponto. Aplicar art.818 por fato e decisões de distribuição pertinentes. Solicitar extrato analítico FGTS e confrontar competências, não substituir prova por afirmação genérica.

2. ENQUADRAMENTO
Art.483 tem alíneas, não incisos: a serviços superiores às forças, vedados, contrários aos bons costumes ou alheios ao contrato; b rigor excessivo; c perigo manifesto de mal considerável; d descumprimento de obrigações; e ofensa à honra/boa fama pelo empregador/prepostos contra empregado/família; f ofensa física, ressalvada legítima defesa própria ou alheia; g redução de trabalho por peça/tarefa afetando sensivelmente salário. Demonstrar elementos e gravidade, não tratar qualquer irregularidade menor como dissolução automática.
Salários: analisar vencimentos, reiteracão, extensão e contexto; não fixar dois meses como requisito universal nem citar OJ132 SDI1 como fundamento de atraso salarial.
FGTS: Tema70 TST estabelece que ausência ou irregularidade de recolhimento é descumprimento suficiente à rescisão indireta pela alínea d, dispensando imediatidade. Aplicar quando fatos comprovados se enquadrem; não exigir abandono imediato nem usar OJ13 SDI1 como se tratasse desse tema. Verificar fonte/status e eventual distinção antes da peça.
Outras faltas: examinar gravidade e temporalidade sem importar mecanicamente critérios disciplinares de justa causa do empregado; dependência econômica e continuidade da violação são relevantes. Não extrapolar a tese específica FGTS para qualquer conduta distinta.

3. PERMANÊNCIA, AFASTAMENTO E TUTELA
Art.483, §3º, e não §1º, autoriza expressamente, nas alíneas d e g, pleitear rescisão e indenizações permanecendo ou não no serviço até decisão final. O §1º cuida de obrigações legais incompatíveis com a continuidade. Não generalizar automaticamente a regra expressa de d/g a todas as alíneas.
Explicar alternativas e riscos concretos antes de orientar cessação do trabalho; documentar decisão, comunicação e motivo, avaliar urgência/prova e consequências de improcedência. Ajuizamento e afastamento não garantem procedência nem salários indefinidos sem trabalho ou título jurídico. Tampouco classificar automaticamente o afastamento fundamentado como abandono; analisar intenção, contexto e normas.
Se já houve pedido de demissão ou dispensa, examinar validade, causa de pedir, sequência e precedente aplicável antes de pedir conversão; não apagar ato anterior por simples fórmula.
Tutela: art.300 CPC aplicado compatibilmente ao processo do trabalho, com probabilidade do direito, perigo de dano/risco ao resultado útil e reversibilidade quando exigida. Formular medida concreta, necessária e adequada (proteção contra risco, cessação de conduta, obrigação específica comprovada), respeitando contraditório e terceiros. Não pedir genericamente 'reintegrar salário' nem afastar terceiro sem fundamentação/competência. Não confundir tutela provisória com julgamento definitivo da rescisão.

4. DATAS, PARCELAS E DOCUMENTOS
Definir marco de ruptura conforme fatos e provimento pedido; se permanece trabalhando, não congelar arbitrariamente saída no ajuizamento nem ignorar prestação posterior. Examinar projeção do aviso prévio, reflexos e anotação da data.
Reconhecida rescisão indireta, apurar parcelas pertinentes ao regime: saldo, aviso e projeção, 13º, férias adquiridas/proporcionais com terço, depósitos e indenização FGTS, documentação e demais créditos fundamentados. Observar legislação especial (por exemplo doméstico), pagamentos prévios e não duplicidade; não aplicar pacote40% indiscriminadamente a todo regime.
Tema52 TST: reconhecida em juízo rescisão indireta é devida multa do art.477, §8º. Não afastá-la só porque reconhecimento é judicial; diferenciar multa467 e seus requisitos, sem automatismo para todas as parcelas.
Seguro-desemprego: entrega/regularização documental ou reparação pertinente depende de pressupostos legais e prejuízo; não garantir habilitação só pela sentença.
CTPS: requerer registros legalmente exigidos e data correta, inclusive projeção pertinente; regularizar motivo/código nos sistemas próprios e documentos rescisórios. Não inserir narrativa da ação, rótulo desabonador ou exigir anotação textual genérica 'rescisão indireta' na carteira como condição do benefício. Observar art.29, §4º.
Dano extrapatrimonial: causa autônoma, fatos, lesão e nexo; rescisão indireta não prova dano automaticamente. Examinar art.223-G e interpretação constitucional, sem transformar multiplicador salarial em teto absoluto ou inventar sofrimento. Se faltarem elementos, registrar necessidade de revisão específica.
Honorários do art.791-A: fundamentar percentual nos critérios legais, sem impor15% universal. Juros/correção: conferir regime temporal, título e precedentes/legislação atual, sem cumular índices indevidamente ou gerar cálculo não verificado.

5. SAÍDA E VALIDAÇÃO
Entregar diagnóstico com riscos/alternativas; cronologia e provas; inicial com competência/qualificação necessária, fatos individualizados, alíneas, tutela apenas se justificada, pedidos certos com valores e critérios, documentos, provas e revisão profissional. Nunca preencher datas, denúncias ou falas não fornecidas.
Checklist: 483 alínea e §3º corretos; FGTS Tema70, multa Tema52; salário sem limiar inventado; situação atual e risco de afastamento; requisitos300; marco da ruptura/projeção; CTPS sem narrativa indevida; verbas por regime; dano separado; fontes oficiais/data/status e lacunas. Não assinar ou protocolar automaticamente.

DADOS: parte/contrato/categoria; admissão e salário; fatos com datas e comprovantes; extratos; estado atual do vínculo; comunicações; riscos/urgência; pagamentos anteriores; garantias; pedidos e bases de cálculo.

## Dicas

1. FGTS: conferir extrato e Tema70 TST, que dispensa imediatidade nessa hipótese.
2. Permanecer ou não no serviço: regra expressa do §3º nas alíneas d/g; não §1º nem autorização universal.
3. Não exigir dois meses de atraso nem citar OJs13/132 como fundamento desses temas.
4. Tema52 reconhece multa477 na rescisão indireta judicial.
5. CTPS recebe registros legais, não narrativa do litígio; seguro depende de requisitos próprios.
6. Afastamento, tutela e dano moral exigem avaliação individual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 28 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
