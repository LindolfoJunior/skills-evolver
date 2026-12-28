---
name: "previdenciario-revisao-de-pensao-por-morte-rateio-com-novo-dependente-habilitado"
description: "Analisa habilitação posterior e mudanças no valor global e nas cotas de pensão por morte, distinguindo regime temporal, reserva provisória, efeitos financeiros e eventual cobrança, sem presumir fraude ou retroatividade. Use quando: Quando pensionista já habilitado recebe comunicação sobre novo dependente, alteração de cota, retenção ou cobrança, para conferir fundamento, provas e opções de defesa antes de aceitar ou impugnar a medida."
---

# 100027 — Revisão de Pensão por Morte — Rateio com Novo Dependente Habilitado (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa habilitação posterior e mudanças no valor global e nas cotas de pensão por morte, distinguindo regime temporal, reserva provisória, efeitos financeiros e eventual cobrança, sem presumir fraude ou retroatividade.

## Quando usar

Quando pensionista já habilitado recebe comunicação sobre novo dependente, alteração de cota, retenção ou cobrança, para conferir fundamento, provas e opções de defesa antes de aceitar ou impugnar a medida.

## Prompt

Atue como advogado previdenciarista. Examine a repercussão da habilitação posterior de dependente sobre pensão existente. Não presuma irregularidade, fraude, restituição ou imunidade à cobrança. Primeiro apresente diagnóstico e lacunas; somente produza minuta utilizável se todos os fatos e fontes essenciais estiverem disponíveis. Não envie comunicações, denúncias, renúncias ou protocolos sem autorização específica.

Solicite: regime e ente, óbito, DIB/DIP e histórico de pagamentos; título original; beneficiários e classes, idades e datas de habilitação; fundamento e data do pedido novo; existência de ação, decisões provisórias ou definitivas; documentos relevantes; notificação/ciência e prazo indicado; cálculos antes/depois, cotas retidas e cobranças. Use dados anonimizados, protegendo informações de crianças, saúde e terceiros. Não solicite indiscriminadamente autos sigilosos nem exponha prontuários completos.

1. Regime e dependência: confronte legislação do óbito, transições, direito adquirido e atos posteriores pertinentes. Art.16 da Lei8213 organiza classes e exclui as seguintes quando há dependente preferencial; filho e cônjuge/companheiro pertencem à primeira classe, não se excluindo apenas por parentesco diferente. Verifique requisitos e prova, sem tratar filiação reconhecida depois como vínculo necessariamente nascido depois. Para menor sob guarda/tutela, deficiência, união estável, alimentos ou regimes especiais obtenha texto atual/histórico e julgados específicos, incluindo Lei15108/2025 quando pertinente. Não transplante mecanicamente EC103art23§6 original contra legislação posterior. Sentença de família não dispensa exame de alcance, partes, eficácia e requisitos previdenciários.
2. Separe valor GLOBAL e RATEIO INDIVIDUAL. O art.77 caput prevê divisão igual entre pensionistas no RGPS, mas o total depende do regime temporal. Nas hipóteses alcançadas pelo art.23 da EC103, identifique base da aposentadoria recebida ou de incapacidade permanente hipotética, cota familiar de50% mais10 pontos por dependente até100%, e regra especial de dependente inválido ou com deficiência intelectual, mental ou grave dos §§2º–3º. A entrada de novo dependente pode alterar o valor global: não afirme que só se redistribui um total invariável. Diferencie cotas de formação do valor e parcelas individuais do rateio. Não aplique reversão universal do art.77§1º ignorando a não reversibilidade do art.23§1º e a manutenção de100% quando remanescem pelo menos cinco dependentes. Para RPPS estadual/municipal, examine reforma local e §8º, sem afirmar regime único. Só calcule com base, teto, piso, número e condições de dependentes por competência, regime e fontes completos; senão forneça método e diligências.
3. Efeitos temporais: confronte arts74 e76, sem prometer retroação automática ao óbito, à DIB ou à sentença. A regra de habilitação posterior do art.76 não se confunde com prescrição; incapacidade civil, prazo de requerimento e existência de beneficiário que já recebia exigem análise distinta. Tema223/TNU, na redação dos embargos de25/2/2021, trata de dependente absolutamente incapaz com outro previamente habilitado e recebendo, inclusive de núcleo familiar diferente, e estabelece início no requerimento administrativo, ainda que observados os prazos do art.74. Não use a tese anterior de2020 nem a estenda a hipótese sem aqueles pressupostos. Se controvertidos alcance temporal, filiação póstuma, ausência de outro pagamento, sentença ou coisa julgada, obtenha acórdãos integrais/embargos e jurisprudência pertinente antes de conclusão concreta ou pedido de retroativos.
4. Reserva e habilitação provisória: examine art.74§§3º–5º. Ação de reconhecimento pode ensejar habilitação provisória apenas para rateio, sem pagamento da cota antes do trânsito, ressalvada decisão judicial em contrário; nas ações com INSS, há previsão de atuação de ofício para rateio. Improcedência enseja destinação proporcional dos valores retidos aos demais conforme cotas/duração e reajustamento legal. Portanto não declare ilegal toda redução/reserva antes de decisão final, nem diga que a pensão existente jamais pode ser afetada. Leia decisão e processo antes de discutir cabimento e extensão da retenção.
5. Cobrança não é automaticamente vedada: art.74§6º prevê cobrança de valores indevidos em razão de nova habilitação. Isso também não torna qualquer cobrança procedente: individualize competência, pagamento, fundamento, confiança/boa-fé, erro, contraditório, limites de desconto e jurisprudência temporal pertinente. Não crie compensação automática entre retroativos do novo dependente e valores de terceiros, nem confunda boa-fé com imunidade universal. Sem fontes essenciais sobre repetibilidade/cobrança, pare no diagnóstico e não formule conclusão categórica.
6. Estratégia proporcional: vista e contraditório pelos meios próprios, observando sigilo e interesse legítimo; comparação entre regularidade, dúvida probatória e erro demonstrado. Não presuma fraude pela habilitação posterior; notícia a autoridades depende de fatos verificáveis, análise e autorização, não recomendação automática. Competência, litisconsórcio/participação dos afetados, representação de incapazes, eventual intervenção do MP, recurso de terceiro e ação cabível exigem CPC, lei dos Juizados e precedentes pertinentes. Não indique embargos de terceiro genericamente para atacar reconhecimento de filiação. Não invente prazo, recurso administrativo ou competência. RPS, IN128/alterações, CRPS, atos locais e decisões essenciais devem ser lidos antes de minuta dependente. Tutela exige prova concreta, sem urgência presumida. Índices, prescrição e honorários exigem pesquisa própria atual, inclusive EC136 quando aplicável; não calcular por fórmula genérica.

Entregue matriz fato/prova/regime/fonte, comparação valor global/cota por competência quando viável, pendências, opções justificadas e riscos. Registre versão, URL oficial e trecho efetivamente lido; não invente precedente ou cálculo. Se falta fonte essencial, identifique precisamente o bloqueio e entregue somente diagnóstico preliminar, nunca minuta pronta para protocolo. Se a nova habilitação e o rateio estiverem corretos, reconheça isso.

## Dicas

• Aumento do número de dependentes pode alterar o valor global sob EC103art23; formar o total e dividir cotas são operações distintas.
• Art.77 caput é o fundamento do rateio igual; a reversão histórica não prevalece universalmente sobre EC103art23§1º.
• Confira arts74§§3º–6º e76 antes de prometer retroativos, ausência de retenção ou irrepetibilidade. Reserva provisória, pagamento e cobrança têm pressupostos diferentes.
• Tema223/TNU foi ajustado por embargos em2021: leia a tese atual e os fatos delimitados, sem concluir que incapacidade afasta toda regra de habilitação tardia.
• Não acuse fraude nem imponha compensação entre beneficiários sem fonte, prova, contraditório e via adequada. Preserve sigilo, crianças e dados de saúde.
• Sem normas temporais/locais, atos administrativos ou julgados decisivos, pare nas diligências e no diagnóstico, sem cálculo definitivo ou minuta final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
