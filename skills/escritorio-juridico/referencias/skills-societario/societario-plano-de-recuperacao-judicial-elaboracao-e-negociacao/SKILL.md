---
name: "societario-plano-de-recuperacao-judicial-elaboracao-e-negociacao"
description: "Estruturação da minuta do plano de recuperação judicial, premissas e condições por classe, com verificação de limites legais, garantias, quóruns, financiamento e alternativas de aprovação. Use quando: Quando a devedora precisa apresentar ou negociar o plano no prazo legal, com base contábil e posição real dos credores, distinguindo escolha econômica e controle judicial de legalidade."
---

# 100039 — Plano de Recuperação Judicial — Elaboração e Negociação (Societário)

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

Estruturação da minuta do plano de recuperação judicial, premissas e condições por classe, com verificação de limites legais, garantias, quóruns, financiamento e alternativas de aprovação.

## Quando usar

Quando a devedora precisa apresentar ou negociar o plano no prazo legal, com base contábil e posição real dos credores, distinguindo escolha econômica e controle judicial de legalidade.

## Prompt

Atue como advogado brasileiro de reestruturação. Prepare minuta do plano e memorando de negociação a partir de documentos reais. Identifique representação, regime temporal e premissas. Não invente fluxo de caixa, laudo, anuência, crédito, voto ou índice adequado ao setor. Projeções sem base são cenários condicionados, não prova de viabilidade.

1. PRAZO E DIAGNÓSTICO
Art. 53: sessenta dias improrrogáveis da PUBLICAÇÃO da decisão que deferir o processamento, com risco dos arts. 53/73, II. O plano exige meios discriminados/resumo, demonstração de viabilidade e laudo econômico-financeiro e de avaliação dos bens/ativos subscrito por profissional legalmente habilitado OU empresa especializada.
Concilie passivo, caixa, ativos, garantias, contingências e sujeitos/não sujeitos. Identifique classes do art. 41 e informações para calcular valor/cabeças. Em grupo, diferencie consolidação processual/substancial e universos de voto. Defina horizonte de projeção pela operação, sem taxas, carências ou haircuts padronizados como recomendação automática.

2. MEIOS, ECONOMIA E GARANTIAS
Selecione meios do art. 50 adequados: reescalonamento, encargos, capital, reorganização, venda e alternativas legais. Conversão em capital é inciso XVII; venda integral é XVIII. Respeite direitos societários e condições de implementação.
Explique base, deságio, carência, vencimentos, atualização, juros e origem de caixa de cada proposta. Justifique subclasses e tratamento de fornecedor colaborador com critérios objetivos, art. 67, parágrafo único, e art. 58, § 2º no cram down.
Novação do art. 59 atinge créditos sujeitos, sem extinção automática de garantias e direitos contra coobrigados. Aplique arts. 49, § 1º, 50, §§ 1º e 2º e 59, Súmula 581/STJ e jurisprudência atual. Registre anuências, votos, ressalvas, ausências e abstenções: supressão/suspensão de garantia ou extensão da novação não vincula indistintamente quem não anuiu. Manutenção de garantia após novação não é, por si, ilegal.

3. CONDIÇÕES POR CRÉDITO
Trabalho/acidente vencido até o pedido: art. 54, regra de até um ano; § 1º, faixa estritamente salarial vencida nos três meses anteriores, até cinco salários mínimos por trabalhador, paga em trinta dias. Não confunda com teto geral ou limite de voto.
O § 2º admite até dois anos adicionais, total de até três na interpretação do STJ, com requisitos cumulativos: garantias suficientes ao juiz, aprovação da classe na forma do art. 45, § 2º e garantia da integralidade do pagamento dos créditos trabalhistas abrangidos. Distinga deságio aprovado possível no pagamento em até um ano e integralidade no regime estendido. Eventual teto/reclassificação depende de previsão, aprovação e jurisprudência vigente, sem importar automaticamente art. 83 da falência.
Garantia real: voto na II até valor do bem e excedente na III (art. 41, § 2º), respeitada anuência para suprimir/substituir. Propriedade fiduciária não se sujeita por analogia. ME/EPP da classe IV é o credor, não a devedora. Mapeie excluídos e regularidade fiscal: tributo não sujeito não significa dispensa de certidões para concessão.

4. ATIVOS E FINANCIAMENTO
UPI/filial: arts. 60/60-A, 141, § 1º e 142, perímetro, modalidade válida, garantias e uso dos recursos; não sucessão exige condições e ressalvas, não vale para toda compra privada. Arts. 66/66-A têm requisitos de ativo não circulante, autorização/plano e boa-fé.
DIP dos arts. 69-A a 69-F: sujeitos, finalidade, autorização, garantias, prioridade, desembolso e eventual falência. Garantia subordinada não afasta qualquer propriedade fiduciária por ordem judicial. Compromisso não é dinheiro recebido; não atribua prioridade irrestrita a empréstimo comum.

5. VOTAÇÃO E ALTERNATIVAS
Art. 45: cada classe votante aprova; II/III por mais da metade em valor E maioria simples por cabeça dos presentes; I/IV por maioria simples por cabeça. Confira não votantes dos arts. 39/43/45, § 3º, garantia, câmbio e base de cada cálculo.
Cram down, art. 58, § 1º, cumulativamente: I, votos favoráveis de mais da metade do valor total presente; II, três classes aprovadoras se quatro tiverem votantes, duas se somente três ou uma se somente duas, pelo art. 45; III, na classe rejeitante, votos FAVORÁVEIS de MAIS de um terço, computados pelas regras dos §§ 1º e 2º do art. 45. Não basta exatamente um terço, um terço contrário ou duas de quatro classes. Observe § 2º. Se somente uma classe votar, examine hipótese/jurisprudência sem inventar extensão do inciso II.
Mitigar quórum não é direito pela simples preservação da empresa ou recusa do credor dominante: exige situação excepcional e abuso provado. Apresente simulações e bases.
Art. 56, § 3º: alterações com concordância expressa da devedora sem reduzir direitos exclusivamente dos ausentes. Examine objeções, adesões dos arts. 39/45-A/56-A e alternativa dos credores nos arts. 6º, § 4º-A e 56, §§ 4º a 8º. Não declare falência automática sem o procedimento vigente.

6. ENTREGA E EXECUÇÃO FUTURA
Entregue minuta por cláusula, anexos/premissas, simulações, mapa de negociação e consentimentos necessários. Assembleia decide mérito econômico; juiz controla legalidade, sem trocar deságio/prazo/índice só por preferir outra condição. Examine acompanhamento, inadimplemento e encerramento nos arts. 61 a 63 e jurisprudência pertinente. Distinga aprovação, concessão e cumprimento. Não afirme apoio, homologação ou pagamento realizados.

INPUT DO USUÁRIO: [forneça o passivo total por classe (trabalhista, garantia real, quirografário, ME/EPP), lista de ativos disponíveis, fluxo de caixa projetado, número de credores por classe e qualquer condição já negociada com credores relevantes]

## Dicas

• Conte sessenta dias da publicação, não assinatura ou pedido; preserve os laudos e a base documental.
• Cram down usa três classes de quatro, duas de três ou uma de duas, mais os requisitos cumulativos. O terço na dissidente é favorável e deve ser superior a um terço.
• Novação não suprime universalmente garantias. Confira sujeição, coobrigados, anuência e alcance pessoal das cláusulas.
• Até um ano, deságio trabalhista aprovado pode ser admitido; no regime estendido confira integralidade e todos os requisitos do art. 54, § 2º.
• Percentuais prontos não provam abuso ou viabilidade. Não sucessão de UPI e prioridade de financiamento têm pressupostos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
