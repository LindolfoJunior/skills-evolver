---
name: "administrativo-impugnacao-de-ata-de-registro-de-precos"
description: "Analisa alegadas irregularidades em ata de registro de preços e identifica a via administrativa, de controle ou judicial cabível, preparando minuta somente quando houver fundamento e prova. Use quando: Quando houver indícios documentados de irregularidade na formação, nos preços, na vigência ou nas adesões a uma ata, sem presumir vício nem necessidade de anulação."
---

# 100006 — Impugnação de Ata de Registro de Preços (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa alegadas irregularidades em ata de registro de preços e identifica a via administrativa, de controle ou judicial cabível, preparando minuta somente quando houver fundamento e prova.

## Quando usar

Quando houver indícios documentados de irregularidade na formação, nos preços, na vigência ou nas adesões a uma ata, sem presumir vício nem necessidade de anulação.

## Prompt

Analise o sistema de registro de preços a partir de documentos e fontes oficiais. Não presuma fraude, sobrepreço, superfaturamento, inexequibilidade ou ilegalidade. Separe fatos comprovados, alegações, inferências e lacunas.

1. REGIME E DOCUMENTOS
Identifique ente e órgão gerenciador, participantes/não participantes, interessado e legitimidade, edital, estudos e justificativas, propostas, julgamento, homologação, ata e alterações, publicidade, vigência/prorrogação, adesões, quantitativos/saldos e contratos derivados. Diferencie a ata do contrato. Aplique o Decreto 11.462/2023 no seu âmbito federal direto, autárquico e fundacional; não o imponha automaticamente a Estados, Municípios, estatais ou regimes legados. Normas locais/especiais essenciais devem ser obtidas antes da conclusão.

2. VIA E TEMPO
O nome desta skill não cria recurso autônomo universal contra ata. Identifique o ato concreto e a fase: impugnação de edital, recurso tempestivo contra julgamento/habilitação, petição de revisão/autotutela, representação ao controle competente ou medida judicial com pressupostos próprios. Não invente prazo de impugnação à ata nem diga que o fim da vigência deixa apenas o TCU. Confira interesse, efeitos remanescentes, decadência/prescrição aplicáveis, ciência e documentos, sem contagem fictícia. Não use petição genérica para prometer reabrir recurso precluso.

3. VIGÊNCIA E NATUREZA
Lei 14.133, arts. 83–84: compromisso de fornecimento não obriga a Administração a contratar; ata tem vigência de um ano, prorrogável por igual período com comprovação de preço vantajoso. No âmbito do Decreto 11.462, art. 22, confira marco do primeiro dia útil após divulgação no PNCP. Não confunda vigência da ata com duração dos contratos derivados. Examine quantidade, objeto e condições efetivamente registrados, sem presumir aquisição integral obrigatória.

4. PREÇOS E PROCEDIMENTO
Compare fontes oficiais e documentos de mercado compatíveis em especificações, data, escala, local, frete, tributos e condições de fornecimento. Registre origem, metodologia e memória de cálculo. Consulta isolada a painel não comprova superfaturamento nem fraude. Diferencie preço estimado/registrado de dano efetivo na execução; inexequibilidade demanda análise e eventual diligência, não simples comparação ou percentual sem regime próprio verificado. Confira arts. 23/59 e normas de pesquisa de preços pertinentes, inclusive âmbito de eventual instrução normativa antes de citá-la.
No regime federal, distinga ilegalidade de origem de mudança superveniente: arts. 25–27 do Decreto disciplinam alteração e negociação; arts. 28–29 distinguem cancelamento do registro do fornecedor e dos preços, com requisitos, motivação e garantias. Não imponha anulação quando houver hipótese distinta de negociação/cancelamento. Na formação, confira exigência e eventuais exceções de estudos/documentos conforme contratação; ausência de documento não gera automaticamente nulidade.

5. ADESÕES
Use os dispositivos próprios, não arts. 13–16 como fundamento genérico de carona: Lei 14.133, art. 86, e, no âmbito federal, Decreto 11.462, arts. 31–32. Confira vantagem, compatibilidade de preços e aceitação prévia do gerenciador e fornecedor. Diferencie limite por órgão/entidade não participante de 50% dos quantitativos dos itens registrados para gerenciador e participantes do limite global de adesões de duas vezes cada item; confira exceções legais ao limite global, sem universalizar 50% como teto de toda a ata. Verifique saldos, remanejamentos e aquisições efetivas com fontes próprias.
O art. 86, §3º foi alterado pela Lei 14.770/2023: contempla também adesão de órgãos/entidades municipais a ata gerenciada municipalmente quando o SRP foi formalizado mediante licitação. Não use o texto original de 2021 para negar essa hipótese. Preserve a vedação do §8º à adesão federal a ata gerenciada por Estado, Distrito Federal ou Município. No regime do Decreto, confira contratação em até noventa dias após autorização, respeitada vigência, e eventual prorrogação excepcional do art. 31, §3º. Não conclua regularidade/irregularidade sem documentos e norma pertinente.

6. CONCLUSÃO E PEDIDOS
Apresente tabela por alegação: prova, norma, possível consequência, contraditório necessário e pendência. Se sustentado, redija minuta à autoridade competente com pedido proporcional de acesso, esclarecimento, correção, revisão, apuração ou invalidação no alcance justificável. Tutela/suspensão exige cabimento, necessidade, risco e exame dos efeitos sobre interesse público; não é pedido obrigatório. Admita ausência de fundamento e medidas menos gravosas.
Representação aos órgãos de controle interno ou tribunal de contas competente encontra fundamento no art. 170, §4º, não no art. 173, que trata de capacitação. Não presuma competência do TCU, CGU ou MP em todo caso, nem recomende denúncias simultâneas para pressionar. Encaminhamento a terceiro depende de autorização e conteúdo verificável, sem acusação não sustentada ou exposição desnecessária de dados.

7. AUDITORIA FINAL
Confira artigos e alterações em fonte oficial, com URL e data; não invente acórdãos ou valores. Registre limites de acesso a norma local, edital ou jurisprudência essencial e bloqueie a conclusão dependente. Entregue minuta para revisão, sem afirmar envio, protocolo, cautelar obtida, cancelamento ou alteração da ata.

## Dicas

• Ata e contrato são instrumentos distintos; prazo e efeitos devem ser examinados separadamente.
• Preço de painel é elemento de comparação, não prova automática de fraude ou dano.
• Adesões têm limite individual e global, exceções e requisitos próprios; confira o art. 86 vigente e a norma aplicável ao ente.
• Não há prazo universal inventado para impugnar uma ata; escolha a via pelo ato, fase, legitimidade e efeitos concretos.
• Nunca use órgãos de controle como pressão. Prepare apenas medida fundamentada, na competência correta e sem envio automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
