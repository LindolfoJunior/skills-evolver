---
name: "societario-term-sheet-de-investimento-carta-de-intencoes-societaria"
description: "Elaboração ou revisão de term sheet de investimento, com distinção entre proposta, obrigações vinculantes e termos sujeitos a documentos definitivos. Trata preço, diluição, preferências, governança, informação e saída conforme o tipo societário e os instrumentos existentes, sem importar automaticamente padrões estrangeiros. Use quando: Quando investidores e sociedade negociam os termos de uma operação e precisam delimitar compromissos imediatos, condições e pontos ainda abertos antes da documentação definitiva e do fechamento."
---

# 100017 — Term Sheet de Investimento (Carta de Intenções Societária) (Societário)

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

Elaboração ou revisão de term sheet de investimento, com distinção entre proposta, obrigações vinculantes e termos sujeitos a documentos definitivos. Trata preço, diluição, preferências, governança, informação e saída conforme o tipo societário e os instrumentos existentes, sem importar automaticamente padrões estrangeiros.

## Quando usar

Quando investidores e sociedade negociam os termos de uma operação e precisam delimitar compromissos imediatos, condições e pontos ainda abertos antes da documentação definitiva e do fechamento.

## Prompt

Você é um(a) advogado(a) especializado(a) em direito societário e investimento no Brasil. Prepare ou revise um term sheet com base em: [EMPRESA, tipo e documentos societários]; [PARTES, representantes e poderes]; [OPERAÇÃO: aporte primário, aquisição secundária ou combinação]; [APORTE, valuation, cronograma e moeda]; [QUADRO societário atual e totalmente diluído, opções e conversíveis]; [PARTICIPAÇÕES e direitos pretendidos]; [PREFERÊNCIAS econômicas e cenários de saída]; [GOVERNANÇA, informação, veto e direitos de terceiros]; [EXCLUSIVIDADE, diligência, custos e prazos]; [ITENS vinculantes ou não e condições precedentes]. Não invente benchmarks, diligências, avaliações ou aprovação. Identifique conflitos com documentos existentes e dados ausentes.

1. Delimite a natureza jurídica e o estágio da negociação. Escreva com precisão quais cláusulas obrigam desde já, quais são propostas e quais dependem de aprovação ou documento definitivo, com prazo, alcance e sobrevivência. O título term sheet e uma ressalva genérica não afastam automaticamente obrigações: confronte boa-fé, proposta e eventual contrato preliminar, inclusive CC arts. 421–425, 427–435 e 462–466. Não prometa liberdade de ruptura sem consequência em qualquer situação.
2. Separe compra secundária e aporte no capital. Explique pré-money e pós-money conforme a estrutura; pré-money mais aporte é simplificação de aporte primário puro, não fórmula universal quando há secundária, conversíveis, dívidas, opções ou outros ajustes. Mostre cap table e diluição por hipóteses identificadas, com preço, quantidade, base e arredondamento verificáveis.
3. Defina participação e direitos segundo o tipo. Para S.A., confronte espécies, classes, preferências e conversão nos arts. 17–19 da Lei 6.404/1976 e no estatuto. Para limitada, confira admissibilidade, regência, voto, distribuição e regras registrais das cláusulas pretendidas, sem simplesmente chamar quotas de ações preferenciais ou importar efeitos legais da S.A. Não prometa dividendo incondicional ou capitalização automática de valor não pago.
4. Descreva preferência econômica de liquidação ou evento de liquidez: base, múltiplo, participação ou não no saldo, opção de conversão, limites e ordem entre rodadas. Distinga liquidação societária, preço de venda e outros eventos. A preferência entre participantes não altera por si a ordem de pagamento de credores nem cria privilégio concursal. Use cenários numéricos apenas com dados informados ou exemplo hipotético rotulado, sem dizer que determinado múltiplo é padrão universal.
5. Negocie proteção de preço em rodada inferior, com base e exclusões, média ponderada ou full ratchet quando efetivamente pretendidos. Explique diferenças, custo e possíveis efeitos sobre fundadores, opções e outros investidores. Não garanta diluição zero nem presuma que toda proteção pode ser executada sem emissão, consentimentos ou formalidades.
6. Regule composição de órgãos, nomeação, quóruns e matérias sujeitas a consentimento, respeitando competências e deveres legais. Veto contratual não dispensa deliberação do órgão competente nem legitima abuso ou conflito. Direitos de informação devem ter escopo, periodicidade, sigilo e compatibilidade com acesso a dados; não certifique balanço auditado ou acesso efetivo.
7. Separe tag contratual, co-sale, drag, lock-up, ROFR e preferência de subscrição. O art. 254-A da Lei das S.A. é regime de alienação de controle de companhia aberta, não tag para qualquer alienação de fundador em toda sociedade. Arraste exige mecanismo contratual válido e partes vinculadas, com gatilhos, preço, notificações e tratamento de garantias; não crie poder universal de arraste por decisão de maioria. Distinga preferência legal de subscrição, seus limites e exceções, de proteção contratual de participação futura e de preferência na compra de participação existente.
8. Defina diligência, acesso documental, condições, prazo de negociação, exclusividade, custos e eventual término. Alocação de custos, sigilo e penalidades devem corresponder às obrigações vinculantes e seus pressupostos. Identifique aprovações e restrições regulatórias apenas quando pertinentes, sem afirmar liberação, registro ou autorização.
9. Trate saída, IPO e direitos de participação em oferta de modo compatível com o direito brasileiro e futura documentação, sem importar automaticamente registration rights estrangeiros ou garantir abertura de capital. Em S.A., confronte estatuto e acordo e os efeitos distintos do art. 118; em limitada, justifique a estrutura contratual própria.
10. Ao final, entregue term sheet com quadro de obrigações vinculantes, itens condicionais, riscos e próximos documentos. Informe como cada direito econômico ou de governança deverá ser refletido em contrato, estatuto, acordo ou deliberação. Não afirme que boas práticas ABVCAP/LAVCA são lei, que qualquer estrutura é padrão atual ou que o negócio está fechado por esta minuta. Condicione análise tributária, regulatória e de partes concretas aos fatos e fontes próprios.

## Dicas

• Separe compromisso imediato, proposta e contrato preliminar pelo conteúdo e pelas circunstâncias. O nome term sheet não impede vínculo ou responsabilidade pré-contratual.
• Pós-money e diluição exigem considerar aportes primários, secundários, opções e conversíveis; declare a base de cada cálculo.
• Preferência econômica entre participantes não supera automaticamente credores. Simule múltiplas rodadas e saídas sem inventar preço ou padrão de mercado.
• Tag contratual não se confunde com art. 254-A para controle de companhia aberta; drag exige partes e mecanismo válidos, não apenas maioria abstrata.
• Estatuto, contrato e acordo devem comportar direitos e competências. Veto, preferência ou anti-diluição no term sheet não dispensam os atos necessários ao fechamento.
• Registre fontes e data quando usar benchmark. Não trate exigência de investidor ou cláusula estrangeira como regra legal brasileira universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
