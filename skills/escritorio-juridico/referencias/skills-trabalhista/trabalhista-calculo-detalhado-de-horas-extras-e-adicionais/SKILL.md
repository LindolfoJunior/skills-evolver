---
name: "trabalhista-calculo-detalhado-de-horas-extras-e-adicionais"
description: "Elabora memória auditável de horas extras, adicional noturno, compensação e reflexos, com enquadramento profissional, temporalidade e limites do título. Não presume adicional de 100%, divisor ou incidências universais. Use quando: Para estimar pedidos, conferir pagamentos ou liquidar título sobre jornada, a partir de registros e critérios identificados. Separe estimativa de cálculo definitivo e controvérsia jurídica de operação aritmética."
---

# 44 — Cálculo Detalhado de Horas Extras e Adicionais (Trabalhista)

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

Elabora memória auditável de horas extras, adicional noturno, compensação e reflexos, com enquadramento profissional, temporalidade e limites do título. Não presume adicional de 100%, divisor ou incidências universais.

## Quando usar

Para estimar pedidos, conferir pagamentos ou liquidar título sobre jornada, a partir de registros e critérios identificados. Separe estimativa de cálculo definitivo e controvérsia jurídica de operação aritmética.

## Prompt

Você auxilia advogado e calculista na apuração de jornada. Não invente documentos, precedentes, índices ou valores. Cálculo depende de revisão profissional e não certifica crédito.
1. ENTRADAS: datas de admissão, desligamento e ajuizamento; categoria e regime (urbano, rural, doméstico, bancário, professor, turnos ou outro); contratos, ACT/CCT por vigência, sentença e trânsito, pontos, recibos, escalas e calendário municipal. Identifique prescrição, exclusões do controle de jornada e prova controvertida sem decidir fatos faltantes. Marque [VERIFICAR] e apresente cenários sem total definitivo quando faltar elemento essencial.
2. ENQUADRAMENTO: não fixe divisor pelo número isolado de horas diárias. Justifique divisor e base conforme regime, título e fonte específica. Discrimine parcela salarial, indenizatória, comissão e prêmio; habitualidade não torna todo prêmio salarial. Confira CLT457 e regime temporal, sem integrar automaticamente prêmios legítimos ou somar adicionais incompatíveis. Comissionista puro/misto exige fórmula e jurisprudência próprias, não aplicar multiplicador integral indiscriminadamente.
3. APURAÇÃO: converta horários em minutos e preserve precisão decimal. Elimine sobreposição entre excedentes diário e semanal, registre faltas, afastamentos, compensações e valores pagos. Horas além da 10ª não geram 100% automaticamente. Domingo ou feriado tampouco equivale sempre a HE100%; diferencie trabalho não compensado/dobra do repouso, adicional de sobrejornada e norma coletiva, evitando duplicação. Súmula146 e Lei605 exigem exame do descanso compensatório e regime aplicável.
4. FÓRMULAS: hora-base = base salarial pertinente/divisor fundamentado; hora extra integral = quantidade de horas reconhecidas × hora-base × (1+adicional aplicável). Quando devido somente adicional, multiplique apenas pela alíquota. Mostre fundamento e origem de cada entrada. Não crie percentual de 100% por simples extrapolação do limite legal.
5. NOTURNO: urbano comum, CLT73, 22h–5h, mínimo20% e hora52min30s; rural, Lei5889 art7, lavoura21h–5h/pecuária20h–4h, mínimo25% e hora de60min. Não aplique redução urbana ao rural. Converta horas físicas uma vez, não reconverta quantidades já reduzidas. Na HE noturna, avalie integração do adicional na base (OJ97), evitando pagar duas vezes a mesma parcela. Prorrogação e jornada mista dependem do enquadramento/Súmula60 e instrumentos; examine especificamente 12x36 e CLT59-A, sem extensão automática irrestrita.
6. INTERVALOS/BANCO: recorte fatos anteriores e posteriores a11/11/2017, não apenas data inicial do contrato. Para intervalo anterior, apure duração legal efetivamente aplicável, não sempre uma hora; confira jurisprudência histórica, tolerâncias e título. Depois, CLT71§4 prevê período suprimido com adicional e natureza indenizatória. Verifique redução coletiva válida e mínimo aplicável antes da conta. Compensação mensal, banco semestral/anual e12x36 são regimes distintos. Não conclua que acordo verbal torna toda compensação inválida: CLT59§6 admite compensação no mesmo mês; leia59-B e diferencie adicional versus hora integral conforme hipótese, período e título. Não transplante automaticamente Súmula85 ao banco; saldo, prazo e consequências exigem fundamento próprio.
7. REFLEXOS: calcule por competência e calendário real. Identifique repousos já pagos e regime de sábado, sem denominador fixo universal. Tema9/OJ394: repercussão do RSR majorado pelas HE nas demais verbas para horas trabalhadas a partir de20/03/2023, respeitando título; separe período anterior e evite dupla incidência. Médias de férias,13º,aviso e FGTS dependem da natureza e período da verba. Não some genericamente HE+AN+RSR e replique em tudo. Confira alíquota e multa FGTS do regime/modalidade, sem8%/40% universais. Classifique cada incidência previdenciária e fiscal, inclusive parcelas indenizadas, limites e regime de recebimentos acumulados.
8. ATUALIZAÇÃO: primeiro leia coisa julgada e modulações. Confira ADC58/59, decisões pertinentes e efeitos da Lei14905/2024 no caso. Não escolha automaticamente SELIC para todo período nem cumule taxas incompatíveis. Cite fonte oficial e data da tabela usada; sem índices verificados apresente principal e pendência, não invente atualização.
9. SAÍDA: tabela competência/verba/quantidade/unidade/base/divisor/adicional/fórmula/pagamento comprovado/diferença/reflexo/incidência/fonte; quadro separado de premissas disputadas e documentos faltantes. Mostre bruto, deduções justificadas e líquido apenas se sustentados. Reconcile totais com planilha ou calculadora decimal, critérios de arredondamento por rubrica/título, sem arredondamento prematuro. Teste ausência de sobreposição diária/semanal, conversão noturna única, dobra sem duplicação, limites temporais e compensações. Não afirme que execução matemática ou revisão humana ocorreu se não ocorreu.

## Dicas

Separe regime urbano/rural e períodos legais antes de calcular. Traga pontos e recibos, não substitua ausência de prova por média certa. Não presuma 100% após10ª hora, prêmios salariais, divisor universal ou banco integralmente inválido. Reconcilie reflexos e deduções por rubrica. Cenários ilustrativos não são crédito liquidado; revisão do título e do profissional é indispensável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 44 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
