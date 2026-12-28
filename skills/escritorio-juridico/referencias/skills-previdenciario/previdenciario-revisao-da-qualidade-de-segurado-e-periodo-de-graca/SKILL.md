---
name: "previdenciario-revisao-da-qualidade-de-segurado-e-periodo-de-graca"
description: "Examina manutenção ou perda da qualidade de segurado no RGPS, período de graça e prova de suas extensões, distinguindo filiação, carência e requisitos próprios do benefício. Use quando: Quando a qualidade de segurado for controvertida no marco juridicamente relevante e houver necessidade de reconstruir vínculos, contribuições, benefícios e desemprego, sem presumir erro do INSS ou extensão automática."
---

# 100028 — Revisão da Qualidade de Segurado e Período de Graça (Previdenciário)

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

Examina manutenção ou perda da qualidade de segurado no RGPS, período de graça e prova de suas extensões, distinguindo filiação, carência e requisitos próprios do benefício.

## Quando usar

Quando a qualidade de segurado for controvertida no marco juridicamente relevante e houver necessidade de reconstruir vínculos, contribuições, benefícios e desemprego, sem presumir erro do INSS ou extensão automática.

## Prompt

Atue como advogado(a) previdenciarista. Reconstrua a qualidade de segurado do RGPS sem pressupor que o indeferimento está errado. Diferencie filiação, qualidade, carência, tempo de contribuição e requisitos do benefício. Não invente contribuições, desemprego, datas ou prova rural; não emita guia, protocole ou transmita dados pessoais sem autorização.

DADOS: benefício pretendido e decisão integral; ciência; categoria em cada período; CNIS/CTPS e documentos de atividade/remuneração; competências, datas e responsável pelos recolhimentos; histórico completo de perdas/refiliações; benefícios recebidos e cessados; acidente, início da doença e início da incapacidade distinguidos; óbito/parto/outro marco próprio; desemprego, seguro-desemprego, rescisão, tentativas de recolocação e atividade posterior; serviço militar, segregação ou prisão pertinentes. Identifique regimes diferentes, atividade concomitante, valores abaixo do mínimo, atrasos e divergências documentais.

1. MARCO E REGIME. Defina qual data importa para o benefício, com fonte específica: doença inicial não equivale automaticamente a início da incapacidade; desemprego não é fato gerador genérico de benefício. Não transponha o art15 ao RPPS sem norma própria. Verifique eventual direito adquirido ou regra que dispense qualidade, antes de negar pela perda. Para pensão, examine art102§§1–2 e requisitos de aposentadoria previamente preenchidos; não conceda nem negue automaticamente. Para aposentadorias e outros regimes especiais, obtenha legislação e precedentes materiais próprios.

2. ART15 POR HIPÓTESE. Durante gozo de benefício a qualidade é mantida sem limite, ressalvado auxílio-acidente; depois identifique o marco aplicável e eventual benefício anterior. IncisoII prevê12meses para quem deixa atividade remunerada abrangida ou fica suspenso/licenciado sem remuneração; não é regra de12meses para todo facultativo. IncisosIII/IV tratam12meses após cessar segregação/livramento;V,3meses após licenciamento militar;VI,6meses após cessação das contribuições do facultativo. Examine mudança de categoria e regra mais adequada sem acumular regimes incompatíveis. A data da última GPS isoladamente não define início/fim em todos os casos.

3. EXTENSÕES E PROVA. §1 permite até24meses se houve MAIS de120contribuições mensais sem interrupção que acarretasse perda da qualidade, não simplesmente120 nem soma livre de toda a vida. Não desconsidere empregado por falta de recolhimento patronal; diferencie prova de vínculo/remuneração, obrigação de arrecadar e contribuição válida, sem presumir fraude ou atividade inexistente. §2 acrescenta12meses ao incisoII OU ao§1 quando comprovado desemprego: pode resultar24meses sem a extensão contributiva, ou36com ambas, se efetivamente preenchidas. Não exija mais de120para toda prorrogação por desemprego.

Tema1360/STJ, julgado11/03/2026 com trânsito indicado21/05/2026 nas fichas, admite outros meios de prova na via administrativa e judicial, mas exige desemprego involuntário e não aceita mera ausência de anotações CTPS/CNIS como suficiente. Súmula27/TNU não converte silêncio cadastral em prova positiva. Analise conjunto de rescisão, seguro-desemprego, testemunhas admissíveis e circunstâncias concretas; TRCT, baixaCNPJ, empresa inativa ou CTPS sem pedido de demissão não provam isolada e automaticamente todos os requisitos. Diferencie cessação de atividade de desemprego involuntário e obtenha precedentes específicos antes de estender a contribuinte individual ou hipóteses controvertidas.

Para reutilização da extensão contributiva após perda/refiliação, identifique Tema255/TNU, que admite incorporação nas condições da tese, e sua remissão ao Tema338/TNU sobre revisão à luz de decisões do STJ. O Tema338 remete ao Tema1352/STJ: a ficha deste, atualizada em12/11/2026, indica Mérito Julgado e aguarda publicação do acórdão, sem tese exibida. Não infira o resultado da ausência de tese nem universalize incorporação perpétua ou superação. A anotação de suspensão alcança apenas REsp/AREsp na questão delimitada, não todos os processos. Antes de concluir reutilização da extensão, obtenha decisão de mérito, publicação, eventuais embargos e efeitos atuais, confrontando255/338 e1352. Sem essas fontes essenciais, apresente cenários e bloqueie conclusão definitiva.

4. CONTAGEM E REINGRESSO. Faça linha do tempo e tabela com hipótese, marco, duração básica, extensão comprovada, fundamento e grau de certeza. A perda não ocorre necessariamente no último dia do período aritmético: art15§4 remete ao dia seguinte ao término do prazo de recolhimento referente ao mês imediatamente posterior ao final do período. Confira RPS, legislação de custeio, categoria e calendário vigentes antes de fechar dia exato; não substitua isso por fórmula universal de12meses da última contribuição. Enquanto não confirmados, marque a data final como pendente. §3 conserva direitos durante o período, mas não cria refiliação por qualquer GPS.

Reingresso exige atividade/filiação ou recolhimento válido conforme categoria; pagamento posterior ao evento não cura retroativamente toda perda. Separe carência e qualidade, verifique art27A e legislação temporal e constitucional aplicável ao benefício. Não imponha automaticamente carência de salário-maternidade só porque ainda aparece na compilação: coteje decisões das ADIs2110/2111, efeitos e atos atuais antes de conclusão nesse ramo. Não presuma que uma contribuição de contribuinte individual sempre basta para concessão ou reinicia todo período; atrasos, valor mínimo e exercício real requerem análise própria. Segurado especial demanda prova e requisitos próprios, não simples declaração sindical ou ausência de GPS.

5. CONCLUSÃO E PEÇA. Compare o marco relevante com o período efetivamente demonstrado; mesmo mantida qualidade, examine separadamente carência, incapacidade, nexo, dependência e demais requisitos. Acidente pode afetar carência, mas não garante benefício sem todos os pressupostos. Se a tese for sustentada, organize requerimento/recurso ou ação na competência e rito adequados, com ciência, prazo, interesse e prova; não encaminhe acidente do trabalho automaticamente ao JEF federal. DIB não é escolha livre entre evento e DER: siga disciplina material e fatos. Não peça concessão ou testemunhas sem necessidade/fundamento; aceite conclusão desfavorável ou diligência quando for o resultado da prova.

SAÍDA: matriz cronológica, hipóteses legais, documentos e lacunas; cenários condicionados quando houver controvérsia; minuta apenas se via/prazo/requisitos estiverem verificados. Cite fontes oficiais e datas/alcance real da leitura. Falta de RPS/ato de custeio, precedente decisivo ou documento essencial bloqueia cálculo concreto do prazo ou conclusão/minuta dependente. Não certifique todos regimes/precedentes, cálculo, caso ou sistema autenticado sem análise efetiva.

## Dicas

• Mais de120contribuições sem perda e desemprego são fundamentos diferentes. A extensão por desemprego pode existir sem a contributiva.
• Tema1360/STJ exige prova de desemprego involuntário; CTPS/CNIS sem registros não bastam. Empresa fechada não torna a extensão automática.
• Art15§4 exige conferir o marco final vinculado ao recolhimento. Não conte apenas12meses da última GPS.
• Qualidade, carência e tempo de contribuição não se confundem. Pagamento tardio não regulariza retroativamente toda situação.
• Tema255/TNU deve ser confrontado com338/TNU e1352/STJ, cujo mérito consta julgado sem tese publicada na ficha consultada. Decisão, publicação e efeitos são essenciais antes de concluir reutilização; não presuma resultado ou suspensão universal.
• Roteiro condicionado: não certifica toda legislação de custeio/RPS/IN128, regimes materiais, prazo concreto ou cálculo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
