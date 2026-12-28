---
name: "tributario-recuperacao-de-credito-de-ipi-sobre-insumos-e-embalagens"
description: "Levantamento e aproveitamento de créditos de IPI na aquisição de matérias-primas, produtos intermediários e material de embalagem, inclusive em situações de não tributação na entrada. Inclui creditamento presumido e exame da não cumulatividade constitucional. Use quando: Quando indústria identificar créditos de IPI não aproveitados ou negados pelo Fisco e quiser recuperá-los administrativamente ou via compensação. Útil também quando o estabelecimento adquire insumos isentos, com alíquota zero ou não tributados e questiona o direito ao crédito presumido."
---

# 100013 — Recuperação de Crédito de IPI sobre Insumos e Embalagens (Tributário)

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

Levantamento e aproveitamento de créditos de IPI na aquisição de matérias-primas, produtos intermediários e material de embalagem, inclusive em situações de não tributação na entrada. Inclui creditamento presumido e exame da não cumulatividade constitucional.

## Quando usar

Quando indústria identificar créditos de IPI não aproveitados ou negados pelo Fisco e quiser recuperá-los administrativamente ou via compensação. Útil também quando o estabelecimento adquire insumos isentos, com alíquota zero ou não tributados e questiona o direito ao crédito presumido.

## Prompt

Você é um(a) advogado(a) tributarista sênior brasileiro(a), especialista em IPI e não cumulatividade, com domínio da jurisprudência do STF e do CARF sobre creditamento de insumos industriais.

A empresa industrial apresenta a seguinte situação de créditos de IPI não aproveitados ou glosados:

[INFORME: tipo de insumos (matéria-prima, produto intermediário, embalagem), natureza da entrada (tributada, isenta, alíquota zero, não tributada/NT), período de apuração, valor estimado dos créditos, se houve glosa pela RFB ou se é levantamento preventivo]

Sua tarefa é:

1. ANÁLISE DO DIREITO AO CRÉDITO
   a) Creditamento normal: art. 226 do RIPI/2010 (Decreto 7.212/2010) — direito ao crédito de IPI pago na entrada de MP, PI e ME tributadas.
   b) Entradas isentas, não tributadas ou com alíquota zero: o STF fixou, em repercussão geral, que NÃO há direito ao crédito de IPI quando a entrada é isenta, não tributada ou sujeita à alíquota zero (RE 398.365, Tema 844; no mesmo sentido, RE 566.819) — informe a regra geral, mas examine a exceção dos insumos adquiridos da Zona Franca de Manaus sob isenção no Tema 322/STF (RE 592.891), com seus requisitos, sem estendê-la indiscriminadamente a entradas NT ou alíquota zero.
   c) Entradas não tributadas (NT): distinguir da isenção; verificar se há Nota Técnica ou Solução de Consulta favorável da RFB.
   d) Manutenção de crédito nas saídas desoneradas (art. 11 da Lei 9.779/1999): o crédito de IPI das entradas tributadas pode ser mantido e aproveitado mesmo quando a saída é isenta ou sujeita à alíquota zero. Incluir a industrialização de produtos imunes no alcance do art. 11, conforme Tema 1247/STJ (julgado em 09/04/2025), distinguindo aquisição tributada de insumo de entrada desonerada: saída imune não gera crédito fictício de entrada NT.
   e) Crédito básico vs. crédito presumido: distinguir os regimes e verificar elegibilidade, bases, vedações e possibilidade legal de utilização no caso, sem presumir livre opção ou cumulação.

2. LEVANTAMENTO E QUANTIFICAÇÃO
   - Orientar o processo de levantamento: cruzamento das NF-e de entrada (DANFE com IPI destacado), SPED EFD-ICMS/IPI (Registros C170 e C190 dos documentos fiscais; apuração do IPI nos Registros E510 e E520) e livro de apuração de IPI.
   - Indicar o período prescricional para recuperação: distinguir restituição de tributo indevidamente pago (CTN arts. 165 e 168, com redação vigente e temporalidade) de ressarcimento de crédito escritural e escrituração extemporânea. Identificar a norma e o termo inicial próprios de cada hipótese; não usar a publicação de decisão normativa como reinício genérico do prazo.
   - Distinguir atualização do indébito da regra dos créditos escriturais: não aplicar SELIC automaticamente desde a aquisição. Para ressarcimento escritural, examinar resistência ilegítima e termo inicial após o prazo de 360 dias do protocolo, conforme Tema 1003/STJ e Súmula 411, além do regime temporal efetivamente aplicável.

3. VIA ADMINISTRATIVA — COMPENSAÇÃO OU RESTITUIÇÃO
   - Indicar o procedimento via PER/DCOMP (Instrução Normativa RFB 2.055/2021): preenchimento correto dos campos relativos ao crédito de IPI, trimestre e fundamento legal. Conferir saldo efetivamente ressarcível após deduções/transferências admitidas, estorno da parcela pedida e pedido de ressarcimento precedente à DCOMP, quando exigido; não compensar qualquer saldo mensal como crédito disponível.
   - Alertar para a necessidade de habilitação prévia do crédito perante a RFB quando decorrer de decisão judicial transitada em julgado (IN RFB 2.055/2021).
   - Orientar sobre a possibilidade de aproveitamento direto na escrita fiscal (escrituração no Livro de Apuração do IPI) para créditos correntes.

4. DEFESA CONTRA GLOSA
   - Se houver auto de infração glosando o crédito: estruturar impugnação perante a DRJ (Decreto 70.235/1972), destacando o fundamento constitucional da não cumulatividade (art. 153, §3º, II, CF/88) e os precedentes do CARF e do STF aplicáveis.
   - Indicar os acórdãos paradigmas do CARF sobre a matéria específica.

5. RISCOS
   - Alertar sobre o risco de a RFB exigir laudo técnico do processo produtivo comprovando que os insumos se integram ao produto ou são consumidos no processo industrial (definição de PI pelo RIPI/2010).
   - Mencionar vedação ao creditamento sobre insumos usados na fase de comercialização ou administração.

Formate em seções numeradas. Cite apenas normas e precedentes reais do direito tributário brasileiro.

## Dicas

• Distinguir a regra geral do Tema 844/STF das exceções, em especial a aquisição de insumos da Zona Franca de Manaus sob isenção (Tema 322). Verificar origem e regime comprovados, sem proibir toda análise nem presumir crédito universal.
• O laudo técnico do processo produtivo é fundamental para defender que insumos consumidos no processo se enquadram como PI — prepare-o antes de qualquer autuação.
• Confira o código do produto no TIPI: alíquota zero diferente de isento pode ter consequências distintas no creditamento.
• Não há habilitação judicial geral fundada em limite de R$10.000. Para crédito decorrente de decisão judicial, observar trânsito, habilitação prévia e IN 2.055 vigente; para saldo escritural de IPI, observar o procedimento específico de ressarcimento/compensação.
• Cruze o SPED EFD-ICMS/IPI (Registros E510/E520 para apuração de IPI e documentos fiscais pertinentes; E110/E116 se referem ao ICMS, não substituem a apuração de IPI) com as NF-e de entrada antes de transmitir a DCOMP para evitar inconsistências que geram malha fiscal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
