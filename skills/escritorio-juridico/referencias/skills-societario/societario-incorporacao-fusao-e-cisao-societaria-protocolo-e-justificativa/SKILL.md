---
name: "societario-incorporacao-fusao-e-cisao-societaria-protocolo-e-justificativa"
description: "Preparação do protocolo, da justificação e dos atos de incorporação, fusão ou cisão, com avaliação, deliberações, sucessão e proteção de credores e minoritários conforme o tipo e a modalidade da operação. Use quando: Quando sociedades pretendem absorver outra, formar uma nova sociedade ou transferir parcelas patrimoniais, com análise separada de rito societário, credores, tributação e autorizações concorrenciais ou setoriais."
---

# 100002 — Incorporação, Fusão e Cisão Societária — Protocolo e Justificativa (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparação do protocolo, da justificação e dos atos de incorporação, fusão ou cisão, com avaliação, deliberações, sucessão e proteção de credores e minoritários conforme o tipo e a modalidade da operação.

## Quando usar

Quando sociedades pretendem absorver outra, formar uma nova sociedade ou transferir parcelas patrimoniais, com análise separada de rito societário, credores, tributação e autorizações concorrenciais ou setoriais.

## Prompt

Você é advogado(a) de direito societário brasileiro. Estruture a reorganização descrita, sem presumir que toda operação segue o mesmo rito ou produz neutralidade tributária.

Antes de redigir, identifique: sociedades e tipos; companhia aberta ou fechada; controle comum; contratos e estatutos; modalidade; acervos e passivos; dados contábeis e fiscais; relação de substituição e critérios; capital e ações cruzadas; credores e garantias; debêntures; minoritários; contratos, empregados e licenças; grupo econômico e faturamento no Brasil; datas e condições de fechamento. Não invente avaliações, relações de troca, consentimentos ou balanços.

1. MODALIDADE E REGIME. Incorporação absorve e extingue a incorporada com sucessão; fusão extingue as participantes para formar nova sociedade; cisão transfere parcelas patrimoniais, com extinção da cindida se total e sua continuidade se parcial. Confira arts. 223 a 234 da Lei 6.404/1976 e, para os tipos regidos pelo CC, arts. 1.116 a 1.122 e normas registrais. Não confunda incorporação de sociedade com incorporação de ações do art. 252. Na cisão para sociedade nova, observe o art. 229, § 2º; para existente, o § 3º. Explicite a base de aplicação da LSA à limitada, sem afirmar remissão subsidiária universal do CC.

2. PROTOCOLO E JUSTIFICAÇÃO. Quando aplicável, redija o protocolo do art. 224 com substituição e critérios, parcelas ativas/passivas, avaliação e data-base e variações posteriores, ações/quotas cruzadas, capital resultante, projetos de estatuto/alterações e demais condições. Valores ainda indeterminados devem ser identificados como estimativas. A justificação do art. 225 deve expor fins e interesse da companhia, tratamento das preferenciais e alterações de direitos, composição do capital após a operação e reembolso dos dissidentes. Acrescente impactos sobre credores, trabalhadores e contratos sem substituir o conteúdo legal por tópicos genéricos.

3. AVALIAÇÃO E DELIBERAÇÕES. Descreva os peritos, laudos, aprovações e impedimentos de voto pertinentes aos arts. 8º e 226 a 229; confira regras especiais de companhias abertas e operações entre controladora, controlada ou controle comum, inclusive art. 264 quando incidente. Separe quórum de instalação e de deliberação. Na S.A., examine arts. 124, 136 e 137: convocação da fechada em regra 8 dias na primeira e 5 na segunda; aberta 21 e 8, ressalvadas hipóteses legais e determinações da CVM. Não use antecedência universal de 30 dias. Na Ltda., confira o CC, contrato e normas aplicáveis.

4. RETIRADA E DEBÊNTURES. Apure legitimidade, hipóteses, exclusões, marco e prazo de recesso; na cisão, o art. 137, III, exige suas condições específicas, não mera discordância. Na incorporação/fusão, confira art. 230 e efetivação para pagamento do reembolso. O art. 136-A trata de convenção de arbitragem, não é fundamento genérico de recesso em reorganização. Em emissora com debêntures em circulação, examine prévia assembleia de debenturistas ou alternativa legal de resgate por prazo mínimo de seis meses do art. 231, com seus efeitos.

5. CREDORES E SUCESSÃO. Para incorporação/fusão sob LSA, art. 232: credor anterior prejudicado pode pleitear judicialmente anulação até 60 dias após publicação, com efeitos da consignação/garantia previstos em lei. Na cisão, art. 233: solidariedade legal e, na parcial, possível estipulação restritiva, contra a qual credor anterior pode notificar oposição relativa ao seu crédito em 90 dias da publicação dos atos. Não crie solidariedade limitada a um ano nem oposição genérica de 30 ou 60 dias na cisão. Para regime do CC, examine o prazo judicial de 90 dias do art. 1.122, sem transportar automaticamente o prazo da LSA. Separe essas vias e os regimes especiais tributário, trabalhista e de outros passivos; a distribuição interna não os afasta universalmente.

6. REGULATÓRIO, TRIBUTÁRIO E REGISTRO. Verifique se há ato de concentração e os critérios cumulativos do art. 88 da Lei 12.529/2011, Portaria Interministerial 994/2012 e normas do CADE: ao menos um grupo com R$ 750 milhões e outro com R$ 75 milhões no Brasil no ano anterior, não faturamento combinado único. Quando obrigatória, análise é prévia à consumação; avalie também enquadramento da operação, exceções e autorizações setoriais. Analise balanço específico, bases fiscais, ganhos, subcontas, ágio e sucessão conforme legislação vigente, sem deduzir neutralidade automática do valor contábil. Identifique atos a arquivar em cada Junta e averbações do art. 234, publicações atuais dos arts. 289 e 294 e normas DREI/CVM, com prazos e marcos verificados.

Entregue diagnóstico, protocolo/justificação ou instrumento adequado, sequência de deliberações, checklist de anexos e cronograma com fonte de cada prazo. Marque as condições de fechamento e os dados que ainda faltam.

## Dicas

• LSA: 60 dias do art. 232 para anulação judicial da incorporação/fusão não são o prazo de oposição à cláusula de afastamento da solidariedade da cisão parcial, que é de 90 dias no art. 233, parágrafo único.
• O art. 1.122 do CC prevê 90 dias para a pretensão judicial do credor anterior prejudicado; determine o regime antes de elaborar o cronograma.
• Quórum, convocação, recesso e aprovação de debenturistas são verificações distintas. Art. 136-A não disciplina recesso genérico em M&A.
• O critério de notificação ao CADE envolve grupos, valores no Brasil no ano anterior e dois patamares cumulativos, além do enquadramento legal da operação.
• Não prometa neutralidade fiscal, exoneração de passivos ou dispensa de publicação apenas pela forma escolhida para a reorganização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
