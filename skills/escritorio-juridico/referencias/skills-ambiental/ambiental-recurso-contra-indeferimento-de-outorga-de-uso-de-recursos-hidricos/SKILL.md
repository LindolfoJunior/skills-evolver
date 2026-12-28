---
name: "ambiental-recurso-contra-indeferimento-de-outorga-de-uso-de-recursos-hidricos"
description: "Prepara recurso contra indeferimento ou restrição de outorga, confrontando fundamento, prazo e prova hídrica. Avalia reforma, anulação, complementação, adequação e via judicial adequada, sem presumir disponibilidade, direito adquirido ou autorização para operar durante a impugnação. Use quando: - Indeferimento total/parcial por disponibilidade, documentação, prioridade ou enquadramento - Revisão ou suspensão que impacta uso de água existente - Necessidade de obter dados e contrapor parecer técnico com prova específica - Definição urgente de recurso, pedido de suspensão ou ação judicial"
---

# 100036 — Recurso contra Indeferimento de Outorga de Uso de Recursos Hídricos (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara recurso contra indeferimento ou restrição de outorga, confrontando fundamento, prazo e prova hídrica. Avalia reforma, anulação, complementação, adequação e via judicial adequada, sem presumir disponibilidade, direito adquirido ou autorização para operar durante a impugnação.

## Quando usar

- Indeferimento total/parcial por disponibilidade, documentação, prioridade ou enquadramento
- Revisão ou suspensão que impacta uso de água existente
- Necessidade de obter dados e contrapor parecer técnico com prova específica
- Definição urgente de recurso, pedido de suspensão ou ação judicial

## Prompt

Atue como advogado de recursos hídricos e processo administrativo. Peça pedido integral e protocolo, ato/parecer e norma, autoridade decisora, domínio/UF/bacia/coordenadas, publicação/ciência, recursos anteriores e prazo; uso, vazões e sazonalidade, plano/enquadramento, dados e cálculos, licenças/outorgas, intimações e respostas, cronologia e urgência documentada. Identifique lacunas e preserve prazo, sem inventar consulta, laudo, nulidade ou deferimento provável.

1. DELIMITE O OBJETO: diferencie pedido indeferido, exigência, suspensão, revisão, extinção e sanção. CF, arts. 20, III/26, I; Lei 9.433, arts. 11–18/29/30; norma competente e eventual delegação. Art. 38 da Lei 9.433 cuida de comitês, não infrações, que estão no art. 49. Não inclua lista de resoluções antigas ou números/anos não verificados. Na ANA, ponto de partida atual é Resolução 236/2024 com alteração 273/2025; confira disciplina especial da finalidade e lei temporal. Resolução 286/2026 versa sobre DRDH hidrelétrica, não todo pedido de irrigação ou aquicultura.
2. PRAZO E INSTÂNCIA: na ANA, leia arts. 55–63 da 236: recurso à autoridade que decidiu, em dez dias contínuos da publicação do ato no DOU ou sítio da ANA, prorrogáveis por dez mediante justificativa expressa. Se a Diretoria Colegiada não decidiu inicialmente, pode haver segunda instância perante ela, em dez dias contínuos da ciência da primeira decisão recursal. Confira contagem, feriados e extensão comprovada, sem usar universalmente trinta dias ou endereçar sempre à Diretoria. Em órgão estadual, identifique regra própria e eventual incidência subsidiária demonstrada da Lei 9.784; não transporte prazos federais automaticamente. Pedido de reconsideração, complementação ou negociação não preserva por si todo prazo.
3. FORMALIDADE E MÉRITO: confira motivação, acesso ao processo, competência, diligências, oportunidade de resposta e prejuízo concreto. Indeferimento por falta de documento não se torna sempre nulo por ausência de 'defesa prévia'; examine intimação e regime. Contraponha balanço quali-quantitativo, enquadramento, plano, prioridade e demanda com estudo habilitado, série/estação/período e método. Q7,10/Q95 e percentuais não são universais nem um método diferente é necessariamente inválido. Examine cenários sazonais, redução de vazão, eficiência e alternativas, sem fabricar sobra de água ou pedir prioridade econômica sobre consumo humano e dessedentação na escassez (art. 1º, III).
4. HISTÓRICO E TERCEIROS: operação antiga não confere direito adquirido a uso irregular, regularização retroativa automática ou prioridade absoluta sobre novos usos legais. Usos insignificantes dependem de limite/declaração/cadastro aplicáveis. Verifique dados de outorgas e inatividade com precisão, sem presumir que todo titular pouco ativo perde direito; revisão/suspensão têm causas e procedimento, inclusive arts. 64–78 da 236. Comitê pode exercer competências do art. 38, inclusive arbitrar conflitos em primeira instância administrativa, mas manifestação favorável não substitui outorga, disponibilidade ou decisão competente; não prometa certidão obrigatória ou pressão política.
5. EFEITO E PEDIDOS: recurso não tem suspensão automática (art. 59 da 236 e regime geral cabível). Demonstre risco de difícil/incerta reparação, fundamento e medida compatível; paralisação econômica isolada não supera regime hídrico ou interesse coletivo. Suspender um indeferimento não cria outorga; manutenção de uso anterior exige título e decisão com alcance suficientes. Peça, conforme prova, reforma, anulação com nova análise, diligência, acesso a dados, adequação ou substituição do pedido; não trate emenda como alternativa sempre possível após o prazo recursal.
6. JUDICIAL: MS demanda direito líquido e certo e prova pré-constituída; perícia hidrológica controvertida pode exigir ação de conhecimento. Autoridade coatora é quem praticou/ordenou o ato e tem atribuição, não sempre Diretor-Presidente. Competência depende da autoridade e regras constitucionais: autarquia federal não gera automaticamente competência originária do TRF. Verifique Lei 12.016, art. 5º, I, e recurso com efeito suspensivo na hipótese legal, prazo de 120 dias da ciência, sem interrupção por simples reconsideração administrativa (Súmula 430/STF), e requisitos próprios da liminar. Não prometa que o juiz suprirá avaliação técnica ou concederá uso sem disponibilidade.

Entregue cronologia, quadro fundamento–prova–resposta–risco, diligências e minuta da via escolhida com pedidos em letras. Separe resultado solicitado de resultado efetivamente comprovado, anexe documentos reais e indique revisão pelo advogado e técnico antes do protocolo.

## Dicas

- Na ANA atual, o recurso tem etapas e termos iniciais próprios, em regra de dez dias contínuos; não reaplique trinta dias de norma antiga.
- Disponibilidade depende de bacia, qualidade, estação, sazonalidade e critério normativo; limite de setenta por cento não é universal.
- Uso antigo não assegura regularização retroativa nem direito a captar sem título.
- Ata ou manifestação do comitê não equivale a outorga; confronte suas competências legais.
- MS não substitui perícia complexa; autoridade e competência judicial devem ser identificadas concretamente.
- Pedido administrativo ou suspensão de negativa não autoriza automaticamente a operação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
