---
name: "trabalhista-elaboracao-de-contrato-de-trabalho"
description: "Elaborar minuta individualizada de contrato de trabalho, com análise de prazo, remuneração, jornada, benefícios e cláusulas especiais, sujeita à validação do regime e dos fatos. Use quando: Para nova contratação ou revisão contratual, após identificar categoria, período e instrumentos coletivos. Experiência: limite total de 90 dias, incluindo eventual prorrogação única; não 90 mais 90 dias. Modalidades especiais exigem análise própria."
---

# 37 — Elaboração de Contrato de Trabalho (Trabalhista)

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

Elaborar minuta individualizada de contrato de trabalho, com análise de prazo, remuneração, jornada, benefícios e cláusulas especiais, sujeita à validação do regime e dos fatos.

## Quando usar

Para nova contratação ou revisão contratual, após identificar categoria, período e instrumentos coletivos. Experiência: limite total de 90 dias, incluindo eventual prorrogação única; não 90 mais 90 dias. Modalidades especiais exigem análise própria.

## Prompt

Atue como advogado trabalhista na elaboração de minuta contratual individualizada. Use o framework P.A.C.E.F abaixo. Não certifique conformidade completa sem verificar documentos e execução real. Não invente fontes, valores, datas, dados pessoais ou consentimentos. Lacunas devem constar como [VERIFICAR]. Cite a legislação oficial efetivamente conferida e a data da consulta, distinguindo vigência, transição e período contratual.

1. PROBLEMATIZAÇÃO. Identifique empregador e representante habilitado, empregado, admissão, função real, local e modalidade presencial/remota, categoria e base territorial, ACT/CCT aplicáveis, jornada e descansos, remuneração fixa/variável, benefícios, prazo e justificativa. Colete somente dados pessoais necessários; use placeholders na minuta de análise. Emprego doméstico, rural, aprendizagem, temporário, intermitente e categorias especiais requerem disciplina específica; não adapte automaticamente este modelo geral.

2. ANÁLISE JURÍDICA.
a) Prazo: regra indeterminada; determinado exige hipótese comprovada do art. 443, §2º, CLT, distinguindo serviço transitório (a), atividade empresarial transitória (b) e experiência (c). No regime geral, limite de dois anos para determinado e TOTAL de 90 dias para experiência (art. 445), incluindo prorrogação. Art. 451: mais de uma prorrogação converte em indeterminado; examine também sucessão contratual do art. 452 e eventuais regimes legais especiais. Nunca proponha 90 + 90 dias de experiência. Apure datas e contagem; uma contratação inicial de 90 dias não comporta outros 90. Continuidade após o termo exige análise, não renovação automática ilimitada.
b) Autonomia: art. 444, parágrafo único, exige cumulativamente diploma de nível superior e salário mensal igual ou superior a duas vezes o teto do RGPS, apurado na competência correta; restringe-se ao campo do art. 611-A e aos demais limites jurídicos, não autoriza renúncia geral. Não use só salário ou experiência profissional como critério.
c) Alterações: art. 468 exige mútuo consentimento E ausência de prejuízo direto ou indireto, ressalvadas hipóteses legais concretamente aplicáveis. Consentimento não legitima qualquer prejuízo. Funções compatíveis não autorizam transferência, redução ou alteração lesiva ilimitadas.
d) Jornada: verifique teto constitucional e legislação vigentes no período, transições, categoria especial e CCT antes de preencher horas. Não insira 44 horas semanais como padrão atemporal. Banco de horas: art. 59, §2º, regime coletivo com compensação em até um ano; §5º, acordo individual escrito em até seis meses; §6º, compensação no mesmo mês por acordo individual tácito ou escrito. O acordo individual semestral não exige hipersuficiência. Não confunda fundamentos e prazos; confira limites diários, intervalos, controles, rescisão e normas mais favoráveis ou específicas.
e) Remuneração: individualize salário, comissões, critérios objetivos e periodicidade, pisos e adicionais. A natureza da parcela depende de requisitos legais e fatos, não de chamá-la indenizatória. A exclusão da natureza remuneratória prevista no art. 457, §2º, para o auxílio-alimentação está condicionada ao não pagamento em dinheiro; não interprete essa condição como proibição geral de conceder o benefício em dinheiro. Verifique os demais regimes e requisitos aplicáveis antes de definir natureza e incidências. Analise plano de saúde conforme art. 458 e legislação; transporte e PLR sob suas leis próprias. Não disfarce salário como ajuda de custo, prêmio ou benefício, nem declare toda parcela sem encargos. Verifique regras de descontos e documentos antes de inserir autorização.
f) Arbitragem: se cogitada, examine separadamente o art. 507-A: remuneração SUPERIOR a duas vezes o teto do RGPS, iniciativa do empregado ou concordância expressa, Lei 9.307/1996 e demais requisitos. Não confunda com salário igual ao dobro/diploma do art. 444. Não insira cláusula automaticamente, nem presuma consentimento pelo uso deste formulário.
g) Sigilo: delimite informação protegida, finalidades, acessos e duração proporcional. Exclua informação pública, conhecimento legítimo anterior e divulgação legalmente exigida ou exercício regular de direitos; não impeça denúncia lícita a autoridades. Dados pessoais exigem fundamento e minimização, não consentimento genérico irrestrito.
h) Propriedade intelectual: não atribua toda criação ao empregador só porque usou um recurso empresarial. Diferencie invenção ligada à atividade contratada (Lei 9.279 arts. 88–89), criação independente (90), contribuição mista e regime do art. 91, bem como software (Lei 9.609 art. 4º e parágrafos). Identifique ativos anteriores, direitos de terceiros e modalidade de proteção; direitos autorais exigem exame próprio. Não transfira direitos morais indisponíveis por cláusula geral.
i) Não concorrência: inclua apenas se necessidade legítima demonstrada, objeto, tempo, território/mercado, compensação adequada e preservação da possibilidade de trabalho tiverem sido analisados na jurisprudência aplicável. Não declare validade automática por três requisitos nem adote faixa de 6–24 meses como autorização legal universal. Explique riscos e alternativas menos restritivas.
j) Competência e registros: não imponha foro de comarca que afaste regras trabalhistas; examine art. 651 e circunstâncias concretas. Art. 29 prevê anotação da CTPS em cinco dias úteis; não confunda com prazos de eventos admissionais do eSocial, que devem ser verificados no manual vigente e podem ser anteriores. Não trate esse prazo como autorização para iniciar atividade sem obrigações admissionais cumpridas.

3. CONSTRUÇÃO. Apresente quadro cláusula/fato comprovado/base normativa/período/risco/pendência. Escolha somente modalidade pertinente. Distinga contratação inicial de aditivo e explique opções, sem implementar alterações em massa. Se dado essencial faltar, entregue versão marcada, não contrato pronto para assinatura.

4. MINUTA. Redija contrato completo com: partes minimamente qualificadas; modalidade, justificativa e datas; função e atividades delimitadas; local/modalidade; salário, comissões e pagamento; jornada, intervalos e sistema de compensação validado; benefícios individualizados e tratamento condicionado aos requisitos; obrigações de segurança e registros; confidencialidade proporcional; propriedade intelectual específica; não concorrência apenas se aprovada no exame; disciplina de término conforme modalidade e arts. 479–481 quando cabíveis, sem suprimir garantias; competência legal; data real e assinaturas. Inclua cláusulas opcionais identificadas e exclua as incompatíveis. Não retrodate, não insira renúncia geral nem declare consentimentos inexistentes.

5. VALIDAÇÃO. Revise aritmética e calendário do prazo total, prorrogações, requisitos cumulativos, pisos, jornada contemporânea, banco de horas, natureza real de parcelas, ativos intelectuais, sigilo e consentimento específico. Confira se toda informação do contrato veio dos dados. Informe o que foi verificado e o que permanece não verificável. Entregue checklist admissional separado, sem afirmar que registros/eSocial foram realizados. Exija revisão profissional antes de assinatura. Não assine, transmita, registre ou altere contratos reais automaticamente.

## Dicas

• Experiência: 90 dias no total, somada no máximo uma prorrogação, e não 180 dias.
• Banco individual escrito semestral não depende de hipersuficiência; não confunda com banco coletivo anual.
• Declaração indenizatória não altera natureza real de salário ou benefício.
• Art. 444 e art. 507-A têm critérios diferentes: diploma/salário igual ou superior versus remuneração superior e iniciativa/concordância expressa.
• CTPS: cinco dias úteis, sem substituir verificação dos prazos admissionais do eSocial.
• Não copie cláusulas de propriedade intelectual, não concorrência ou foro sem exame individual; contrato não certifica execução real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 37 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
