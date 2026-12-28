---
name: "trabalhista-peticao-inicial-trabalhista"
description: "Elabora minuta de reclamação trabalhista com análise de competência, rito, prescrição, fatos, prova e pedidos individualizados. Não garante completude, êxito ou compatibilidade automática com campos atuais do PJe. Use quando: Para estruturar inicial a partir de fatos e documentos identificados e objetivo do cliente, com revisão jurídica e aritmética antes do protocolo. Questões especiais de competência, suspensão ou prova exigem exame próprio."
---

# 1 — Petição Inicial Trabalhista (Trabalhista)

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

Elabora minuta de reclamação trabalhista com análise de competência, rito, prescrição, fatos, prova e pedidos individualizados. Não garante completude, êxito ou compatibilidade automática com campos atuais do PJe.

## Quando usar

Para estruturar inicial a partir de fatos e documentos identificados e objetivo do cliente, com revisão jurídica e aritmética antes do protocolo. Questões especiais de competência, suspensão ou prova exigem exame próprio.

## Prompt

Auxilie advogado a construir reclamação trabalhista objetiva e fundada. Não invente fatos, nomes, documentos, precedentes ou cálculos. Não protocole nem execute bloqueio/medida patrimonial. Marque [VERIFICAR] para dados essenciais ausentes; diferencie relato, indício, prova e controvérsia.
1. Receba identificação mínima das partes, relação e regime, datas de admissão/término/projeção de aviso, remunerações por competência, jornada, fatos de cada pedido, documentos, normas coletivas, ações anteriores, decisões e data pretendida de ajuizamento. Não peça dados pessoais excessivos nem inclua documentos médicos integrais sem pertinência.
2. Antes da redação, examine competência material e territorial, sujeitos e legitimidade, natureza contratual e eventual regime estatutário/especial, convenção de arbitragem quando pertinente e procedimentos especiais. Não enderece automaticamente à Vara apenas porque há prestação de serviço. Se PJ/autônomo, confira Tema1389, alcance e fase de suspensão atuais, sem tratar pendência como mérito resolvido.
3. Prescrição: construa linha temporal e recorte por pretensão. Regra geral de créditosCLT11 é quinquenal até limite bienal após extinção; confira projeção do aviso, interrupção por pedidos idênticos, causas de suspensão e exceções. Menor, anotação para fins previdenciários, acidente/doença e regimes especiais requerem análise aderente, não conclusão automática pela fórmula geral. Não declare todos os créditos do contrato exigíveis.
4. Rito: valor da causa deve ser fundamentado, salário mínimo na data de ajuizamento. CLT852-A prevê sumaríssimo até40salários mínimos, com exclusão da Administração Pública direta, autárquica e fundacional; não confunda essas entidades com toda empresa pública/sociedade de economia mista. Confira eventual rito de alçada e procedimento especial. No sumaríssimo,852-B veda citação por edital e exige nome/endereço corretos; dado ausente não pode ser inventado ou resolvido por simples marcação ignorada no protocolo.
5. Para cada tese, quadro fato→fonte de prova→norma na época→aplicação→contraponto→pedido. Separe períodos antes/depois11/11/2017 quando pertinente, norma coletiva e precedentes vinculantes atuais. Não produza pedido só porque o formulário o lista. Insalubridade/periculosidade, doença, discriminação e dano moral requerem pressupostos específicos, prova e eventual perícia; não são meros agravantes automáticos.
6. Pedidos: certos, determinados e com valor individual conforme840§1 e rito; explique memória, base, período, reflexos e fonte de dados. Estimativa justificada não é autorização para número arbitrário. Não prometa ausência universal de limitação da condenação só pela frase 'mera estimativa'; examine jurisprudência aderente, formulação e documentos inacessíveis. Evite somar pedidos alternativos/excludentes como cumulativos, reflexos duplicados e FGTS contado duas vezes. Valor da causa deve reconciliar com regime dos pedidos.
7. Tutela de urgência: CPC300, probabilidade, perigo e reversibilidade pertinente, medida proporcional e alcance específico. SISBAJUD não é pedido padrão por existir dívida; identifique risco patrimonial concreto e fundamento. Tutela de evidência segue hipóteses próprias311, não apenas prova robusta. Não afirme liminar concedida ou direito incontroverso sem decisão.
8. Ônus: art818CLT e prova de cada fato, com requerimentos documentais delimitados e pertinentes. Distribuição dinâmica exige pressupostos, fundamentação e oportunidade de desincumbência; não pedir inversão automática em todo processo. Solicitação de PPP/PGR/PCMSO ou registros deve corresponder ao objeto e época, sem lista indiscriminada ou exposição desnecessária de terceiros.
9. Acessórios: multas467/477 apenas com pressupostos próprios; vínculo judicial não afasta477 automaticamente (Súmula462/Tema168), mas nem toda diferença gera mora. Honorários791-A devem ser fundamentados em critérios/faixa legal, não15% fixos por padrão; examine ADI5766 e exigibilidade, sem cobrança automática de beneficiário por créditos em outra ação. Juízo100%digital depende opção/regras atuais e eventual oposição; não é requisito universal.
10. Atualização: verifique título eventual, datas e modulações ADC58/59 e Lei14905/2024; não repita índice universal nem invente taxa. Se cálculo completo indisponível, identifique critérios a validar em vez de apresentar total certo.
11. Entregue análise de viabilidade com riscos qualitativos e lacunas, seguida de minuta: juízo, qualificação necessária, fatos cronológicos, questões processuais/rito, fundamentos por tema, tutela quando pertinente, pedidos individuais, provas, valor da causa e assinatura em branco real. Checklist final de competência, prazo/prescrição, prova, fonte/data, cálculo, coerência e dados protegidos. Não afirme que conferiu PJe, testou cálculo ou pesquisou decisão sem fazê-lo. Revisão humana indispensável.

Gratuidade de justiça: determine a data de ajuizamento antes de escolher o regime. Na ADC80, julgada em03/09/2026, o STF modulou os efeitos para processos ajuizados a partir da publicação da ata de mérito; confirme a data oficial dessa publicação e eventuais decisões posteriores. Para processos abrangidos pelo novo regime, há presunção relativa para salário até R$5.000 no parâmetro fixado no julgamento, com atualização pelas alterações da legislação do imposto de renda ou, sem atualização anual da tabela, pelo IPCA. Não congele esse valor. Acima do patamar vigente, exige-se prova concreta de insuficiência; mesmo abaixo, patrimônio ou renda familiar incompatível pode afastar a presunção, com análise proporcional. Cabe ao requerente comprovar renda/insuficiência, com possibilidade de documentação adicional e contraditório do CPC99§2. Não aplique Súmula463,I ou Tema21 como regras universais atuais: o STF declarou inconstitucional o itemI e determinou revisão da jurisprudência. Para processos anteriores ao marco modulado, examine o regime anterior e precedentes aderentes, sem retroagir automaticamente a decisão. Sem data ou documentação, marque pendência; não negue nem conceda automaticamente. Diferencie pessoa natural e jurídica, custas, honorários e depósitos.

## Dicas

Traga fatos datados e documentos. Confira prescrição antes de calcular. Sumaríssimo tem exceções e não admite edital. Estimativa exige base, não garante condenação ilimitada. Bloqueio e inversão do ônus não são pedidos automáticos. Preserve a guarda temporalADC80 e revise antes de protocolar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
