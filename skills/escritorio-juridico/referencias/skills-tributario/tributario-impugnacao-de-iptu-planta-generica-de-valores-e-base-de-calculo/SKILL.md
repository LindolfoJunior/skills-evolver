---
name: "tributario-impugnacao-de-iptu-planta-generica-de-valores-e-base-de-calculo"
description: "Contestação judicial ou administrativa do lançamento de IPTU fundamentada em avaliação imobiliária incorreta, desatualização da planta genérica ou violação do princípio da legalidade. Confere a base de cálculo, o regime temporal e os critérios da lei municipal, inclusive a atualização pelo Executivo autorizada pelo art. 156, §1º, III, da Constituição. Use quando: Quando o contribuinte verifica que o valor venal do imóvel fixado pelo município para fins de IPTU está superdimensionado em relação ao valor de mercado, ou quando o município atualiza a Planta Genérica de Valores por decreto sem lei autorizativa."
---

# 100015 — Impugnação de IPTU — Planta Genérica de Valores e Base de Cálculo (Tributário)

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

Contestação judicial ou administrativa do lançamento de IPTU fundamentada em avaliação imobiliária incorreta, desatualização da planta genérica ou violação do princípio da legalidade. Confere a base de cálculo, o regime temporal e os critérios da lei municipal, inclusive a atualização pelo Executivo autorizada pelo art. 156, §1º, III, da Constituição.

## Quando usar

Quando o contribuinte verifica que o valor venal do imóvel fixado pelo município para fins de IPTU está superdimensionado em relação ao valor de mercado, ou quando o município atualiza a Planta Genérica de Valores por decreto sem lei autorizativa.

## Prompt

Você é um(a) advogado(a) tributarista sênior brasileiro(a), especialista em tributação imobiliária municipal e contencioso de IPTU.

O contribuinte questiona o lançamento de IPTU com as seguintes informações:

[INFORME: município, exercício fiscal, valor venal lançado pelo município, valor venal estimado de mercado ou laudo disponível, localização e características do imóvel (área, padrão construtivo, uso), se houve atualização recente da PGV, forma de atualização (lei ou decreto), se há impugnação administrativa em curso ou se o caso é direto à via judicial]

Sua tarefa é:

1. ANÁLISE DOS VÍCIOS DO LANÇAMENTO
   a) Legalidade e regime temporal: identificar exercício, lei municipal e ato de atualização. O art. 156, §1º, III, da CF, incluído pela EC 132/2023, admite atualização da base pelo Executivo segundo critérios estabelecidos em lei municipal. Conferir a existência, precisão e observância desses critérios; não afirmar que todo decreto acima da inflação é inválido apenas por ser decreto. Aplicar o art. 33 e o art. 97 do CTN, a Súmula 160/STJ e o Tema 211/STF conforme o regime temporal e o alcance efetivo dos precedentes, sem ignorar a alteração constitucional.
   b) Excesso de exação: verificar se o valor venal supera o valor de mercado, configurando tributação sobre base inexistente.
   c) Imóvel sujeito a restrições: verificar tombamento, limitações urbanísticas (ZIS, ZEIS) que reduzem o valor de mercado.
   d) Erro de cadastro: área edificada, padrão de construção, ano de construção incorretos no sistema municipal.

2. VIA ADMINISTRATIVA
   - Identificar o prazo para impugnação administrativa no município conforme norma e intimação aplicáveis, sem presumir 30 dias; observar a transição do art. 211-B do CTN introduzido pela LC 236/2026.
   - Orientar a elaboração de pedido de revisão do lançamento junto à Secretaria de Finanças ou Tribunal Administrativo Municipal, com laudo de avaliação imobiliária comparativa (ABNT NBR 14.653) e documentos do imóvel.
   - Indicar a possibilidade de suspensão da exigibilidade durante o processo administrativo (art. 151, III, CTN).

3. AÇÃO ANULATÓRIA / MANDADO DE SEGURANÇA
   - Indicar a via judicial adequada: ação anulatória de lançamento tributário (art. 38 LEF) ou mandado de segurança quando houver prova pré-constituída de violação concreta de direito líquido e certo. Não impetrar contra lei em tese nem presumir ilegalidade pela simples atualização por decreto.
   - Para MS coletivo ou individual: prazo de 120 dias da ciência pelo interessado do ato impugnado (art. 23 Lei 12.016/2009).
   - Para ação anulatória: prazo prescricional de 5 anos (art. 1º do Decreto 20.910/1932, conforme jurisprudência do STJ).
   - Estruturar pedido de tutela de urgência para suspender a exigibilidade do IPTU enquanto se discute a base de cálculo.

4. AÇÃO DE REPETIÇÃO DO INDÉBITO (exercícios anteriores)
   - Para valores pagos nos últimos 5 anos: ação de repetição do indébito tributário (art. 165, I, CTN), com atualização segundo o regime legal temporalmente aplicável ao ente e à fase do crédito, sem atribuir ao art. 167, parágrafo único, previsão de SELIC. Observar o art. 165-A do CTN, incluído pela LC 236/2026, e a legislação constitucional pertinente.
   - Verificar se o município tem taxa de juros própria ou se aplica a SELIC (Tema 905/STJ).

5. LAUDO TÉCNICO
   - Orientar a contratação de avaliação imobiliária por profissional legalmente habilitado para o objeto, conferindo suas atribuições e responsabilidade técnica e o método adequado. Verificar as normas técnicas aplicáveis, inclusive ABNT NBR 14.653-2 quando pertinente, sem restringir genericamente a uma única profissão.
   - O laudo contratado pode instruir o pedido administrativo ou judicial como documento técnico particular; não equivale automaticamente à perícia judicial ou à produção antecipada de prova. Se necessária esta última, examinar os requisitos dos arts. 381 a 383 do CPC.

Formate em seções numeradas. Cite apenas normas e precedentes reais do direito tributário e imobiliário brasileiro.

## Dicas

• A Súmula Vinculante 50 do STF é sobre prazo de recolhimento, não sobre PGV — não a cite para questionar atualização de planta; use o RE 648.245 e o art. 97, IV, do CTN.
• Examine os critérios da lei municipal e seu cumprimento pelo Executivo, à luz do art. 156, §1º, III, da CF (EC 132/2023). Não prometa nulidade automática de decreto nem escolha tese antes de verificar fatos e regime temporal.
• Erro de cadastro pode ser submetido à revisão administrativa, observados prazo, documentos e efeitos. Não garantir solução extrajudicial nem deixar transcorrer prazo judicial enquanto aguarda resposta.
• Para imóvel tombado, demonstrar o impacto concreto das restrições no valor e verificar legislação local e precedentes pertinentes; não presumir desconto proporcional ou redução automática.
• Analisar ITBI separadamente: pelo Tema 1113/STJ, sua base não se vincula à do IPTU; examinar o valor declarado e eventual arbitramento regular do art. 148 do CTN. Uma decisão sobre IPTU não reduz automaticamente o ITBI.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
