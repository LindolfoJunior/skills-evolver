---
name: "bancario-pedido-de-desbloqueio-de-conta-bancaria-sisbajud-penhora-on-line"
description: "Pedido fundamentado de liberação ou adequação de constrição eletrônica, com exame do excesso, da impenhorabilidade, da prova, dos prazos e da via processual, sem presumir proteção automática de todo saldo bancário. Use quando: Quando houver indisponibilidade ou penhora de ativos e existirem fundamentos para demonstrar excesso, impenhorabilidade ou substituição. Identificar o estágio da constrição, a intimação válida, a natureza da execução e os meios de impugnação tempestivos."
---

# 100031 — Pedido de Desbloqueio de Conta Bancária (SISBAJUD — Penhora On-line) (Bancário)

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

Pedido fundamentado de liberação ou adequação de constrição eletrônica, com exame do excesso, da impenhorabilidade, da prova, dos prazos e da via processual, sem presumir proteção automática de todo saldo bancário.

## Quando usar

Quando houver indisponibilidade ou penhora de ativos e existirem fundamentos para demonstrar excesso, impenhorabilidade ou substituição. Identificar o estágio da constrição, a intimação válida, a natureza da execução e os meios de impugnação tempestivos.

## Prompt

Atue como advogado(a) de processo civil e execução. Examine documentos e fase antes de redigir pedido de desbloqueio, adequação ou substituição. Não invente origem salarial, valores, saldo da dívida, intimação, decisões ou precedentes. Não dê ordens ao banco nem opere o SISBAJUD.

DADOS: processo e rito; partes, título e obrigação executada; decisão e ordem eletrônica; respostas das instituições, valores efetivamente indisponíveis, transferidos ou levantados; extratos que mostrem origem e circulação dos recursos, outros bloqueios e pagamentos; cálculo da dívida; intimação e representação; despesas essenciais e composição familiar; eventual garantia alternativa e prova da sua utilidade. Diferencie titular de conta, executado, terceiro e patrimônio de pessoa jurídica. Minimize dados de terceiros.

1. FASE E PRAZO. Coteje CPC, art. 854: indisponibilidade, manifestação, conversão em penhora e transferência não são o mesmo ato. Pelo §3º, cabe ao executado comprovar impenhorabilidade ou excesso remanescente em cinco dias, com contagem a partir da intimação válida e regras do procedimento. Não troque esse ônus pelo do exequente só porque a conta contém receitas mistas. Confira os demais meios e momentos defensivos concretamente cabíveis, sem presumir que qualquer omissão é recuperável por simples petição. Tema 1235/STJ exige alegação tempestiva de impenhorabilidade até quarenta salários mínimos, sob pena de preclusão, e afasta seu reconhecimento de ofício. Não confunda essa questão com o dever de cancelar excesso de indisponibilidade do art. 854, §1º. Não certifique prazo final sem atos, calendário e regime de contagem. A pesquisa não suspende prazo real.

2. EXCESSO E PROVA. Compare a dívida atualizada comprovável com todos os bloqueios, pagamentos e garantias pertinentes, sem confundir valor indisponível, saldo contábil e transferência já efetivada. Fundamente o cancelamento de excesso conforme art. 854, §§1º e 4º: há comandos legais específicos de vinte e quatro horas, e não prazo universal de quarenta e oito horas para toda decisão ou liberação. Constrição repetida exige conferir a sequência de ordens, respostas e disponibilidade, sem presumir duplicidade a partir de extrato isolado. Indique a rubrica e montante exatos a liberar.

3. IMPENHORABILIDADE. Diferencie CPC, art. 833, IV, de X. Salários, aposentadorias e verbas equiparadas exigem prova da natureza e destinação, inclusive quando misturados em conta corrente. Examine exceções legais, natureza da dívida e mitigação excepcional admitida pela jurisprudência, preservação do mínimo existencial e situações concretas; não trate toda verba alimentar ou toda conta que recebe salário como inteiramente imune. Para a proteção até quarenta salários mínimos, confira tipo de depósito, reserva efetiva, titular, alcance global e jurisprudência atual; não multiplique o limite por conta nem trate qualquer aplicação como automaticamente protegida. O simples excedente do limite não exclui outra proteção independente que esteja comprovada. Não confunda natureza alimentar dos honorários com todas as hipóteses de prestação alimentícia previstas na exceção legal.

Antes de invocar a reserva do art. 833, X, examine eventual contratação da modalidade especial de crédito dos arts. 15 e 16 da Lei 15.252/2025, o consentimento em termo específico e os requisitos legais e regulatórios. A hipótese do art. 16, III, prevê regime próprio para os valores ali referidos que superem vinte salários mínimos; não equivale a reduzir universalmente a proteção para vinte salários mínimos nem a considerar apenas o excedente sem ler a norma. Confira incidência temporal, regulamentação vigente e eventual controle judicial antes de concluir sobre penhorabilidade.

4. VIA E ALTERNATIVAS. Escolha manifestação nos autos, impugnação, embargos, medida de terceiro ou recurso conforme parte, rito e decisão. Menor onerosidade não impede a execução nem dispensa, quando aplicável, indicar meio eficaz e menos gravoso, nos termos do art. 805 e parágrafo único. Demonstre titularidade, valor e utilidade de eventual substituição, considerando a posição do credor. Não use mandado de segurança como substituto automático de agravo e pedido de tutela recursal. Se citar regra técnica do SISBAJUD, confira fonte CNJ vigente e seu escopo; não atribua sua regência genericamente ao Provimento CNJ 82/2019.

5. SAÍDA. Entregue cronologia, matriz valor/origem/prova/proteção/exceção, cálculo do excesso ou sua limitação, prazo e via. Se houver base suficiente, elabore pedido específico de liberação total ou parcial, cancelamento de excesso ou substituição, com documentos e providências adequadas à fase. Confira fontes oficiais e o teor de enunciados e precedentes. Sem documento essencial, forneça roteiro urgente de prova e providências, sem certificar impenhorabilidade, cálculo ou cumprimento da ordem.

## Dicas

• Consulte a intimação e o estágio da constrição. O art. 854, §3º, prevê manifestação e prova do executado; não atribua automaticamente esse ônus ao exequente.
• Tema 1235/STJ exige alegação tempestiva da proteção até quarenta salários mínimos. Cancelar bloqueio excessivo não equivale a reconhecer impenhorabilidade de ofício.
• Conta mista exige rastrear as verbas. Não multiplique a reserva protegida por conta nem ignore exceções e mínimo existencial. Confira também eventual modalidade especial de crédito e termo específico dos arts. 15 e 16 da Lei 15.252/2025, sem transformar sua regra própria em limite universal de vinte salários mínimos.
• Os comandos de vinte e quatro horas do art. 854 têm fatos geradores próprios. Não prometa liberação em quarenta e oito horas por simples pedido.
• Menor onerosidade exige alternativa eficaz quando cabível. Recurso, defesa e eventual medida de terceiro dependem do rito; não trate MS como atalho.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
