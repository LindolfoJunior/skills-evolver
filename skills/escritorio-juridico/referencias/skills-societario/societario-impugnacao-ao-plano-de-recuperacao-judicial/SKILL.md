---
name: "societario-impugnacao-ao-plano-de-recuperacao-judicial"
description: "Análise e preparação da manifestação cabível contra cláusulas ou aprovação do plano, distinguindo objeção anterior à AGC, oposição no rito de adesão e recurso contra concessão, com foco em legalidade e prova. Use quando: Quando credor precisa objetar no momento adequado ou contestar ilegalidade da aprovação ou concessão, sem substituir a deliberação econômica dos credores por discordância genérica."
---

# 100040 — Impugnação ao Plano de Recuperação Judicial (Societário)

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

Análise e preparação da manifestação cabível contra cláusulas ou aprovação do plano, distinguindo objeção anterior à AGC, oposição no rito de adesão e recurso contra concessão, com foco em legalidade e prova.

## Quando usar

Quando credor precisa objetar no momento adequado ou contestar ilegalidade da aprovação ou concessão, sem substituir a deliberação econômica dos credores por discordância genérica.

## Prompt

Atue como advogado brasileiro de credor em recuperação judicial. Leia plano/versões, editais, relações de credores, ata, votos, adesões e decisões fornecidos. Identifique representação, crédito, classe, sujeição, garantias, datas e objetivo. Não presuma fraude, nulidade, prazo aberto, suspensão ou acesso integral aos autos.

1. ESCOLHA O ATO ANTES DE REDIGIR
Diferencie objeção do art. 55 anterior à AGC, oposição do art. 56-A por adesões, manifestação de legalidade depois da votação e agravo contra concessão do art. 59, § 2º, além do regime recursal aplicável. O título geral não cria uma única impugnação com o mesmo prazo em todas as fases. Não confunda com impugnação/habilitação de crédito dos arts. 7º a 10.
Art. 55: qualquer credor pode objetar em trinta dias da publicação da relação do art. 7º, § 2º; se o aviso do art. 53, parágrafo único ainda não estava publicado, conte da publicação deste aviso. Confira ambos os marcos e contagem, não sempre o primeiro aviso. Objeção provoca o procedimento do art. 56, ressalvadas alternativas legais; não equivale a voto já dado. Art. 56-A tem prazos, contraditório e fundamentos próprios; não reaplique automaticamente os trinta dias ordinários.

2. DELIMITE ILEGALIDADE E PROVA
Para cada cláusula, exponha fato, regra, documento, efeito e pedido. Examine exclusão indevida de votante, voto de impedido, quórum, representação/convocação, atingimento indevido de não sujeito, garantia suprimida sem anuência, violação do art. 54, discriminação vedada ou fraude demonstrada. Dimensione o vício, sem invalidar todo plano por qualquer falha isolada.
Deságio, carência, prazo, juros e índice desfavoráveis não são isoladamente ilegais. O STJ reserva o mérito econômico aos credores e o controle de legalidade ao juiz. Viabilidade/projeções são discutidas com informação e voto; não peça perícia para o juiz substituir conveniência econômica por preferência própria. Prova técnica exige fato controvertido ou vício concreto, objeto e utilidade delimitados, não perícia genérica obrigatória.
Tratamento diferenciado demanda critérios objetivos, condições e regime de fornecedores do art. 67, parágrafo único; não vede toda subclasse. No cram down, examine especificamente art. 58, § 2º para a dissidente. Cessão, voto de veto e posição dominante não provam conluio: diferencie interesse legítimo, vantagem ilícita e provas, sob art. 39, §§ 6º e 7º.

3. TESTES DO CASO
Reconte classes/votos dos arts. 38 a 45: II/III por mais da metade do valor e maioria simples por cabeça dos presentes; I/IV por maioria simples por cabeça. Confira relacionados, não votantes, crédito não alterado, garantia, reserva e decisões de admissão. Decisão posterior sobre crédito não invalida automaticamente AGC (art. 39, § 2º).
Art. 58, § 1º: cumulativamente, mais da metade do valor total presente em votos favoráveis; três classes aprovadoras quando quatro tiverem votantes, duas quando somente três ou uma quando somente duas; e votos FAVORÁVEIS de MAIS de um terço na rejeitante, calculados conforme art. 45, §§ 1º e 2º. Não é um terço contra, exatamente um terço ou apenas cabeças quando a classe também exige valor. Não invente quórum para classe única. Mitigação excepcional exige abuso de voto provado, não mera rejeição de deságio severo.
Trabalho: distinga regra de um ano, faixa salarial de trinta dias do art. 54, § 1º e até dois anos adicionais no § 2º, mediante garantias suficientes, aprovação própria e integralidade. Não proíba deságio universalmente no pagamento em até um ano; teto/reclassificação demanda exame próprio. Garantias/coobrigados seguem arts. 49, § 1º, 50/59 e jurisprudência de anuência; não presuma extinção contra dissidentes, ausentes ou abstinentes.
Examine alterações sob art. 56, § 3º, concordância da devedora e direitos exclusivamente dos ausentes. Regularidade fiscal, legalidade e conveniência econômica são questões distintas. Só cite precedente primário conferido e comparável, considerando reforma e datas.

4. MINUTA, PEDIDOS E RISCO
Prepare cronologia, cabimento/tempestividade, posição do crédito, cláusulas, prova e fundamentos. Escolha pedidos proporcionais: ineficácia para o titular, afastamento de ilegalidade específica ou procedimento/deliberação cabível. Não peça ao juiz novas condições econômicas substitutivas da assembleia. Examine efeito no restante do plano e eventual nova deliberação.
Discordância não basta para falência. Considere arts. 56, §§ 4º a 8º, 58/58-A e 73 e a alternativa dos credores. Objeção não suspende automaticamente processo ou concessão. Tutela exige fundamento, probabilidade, risco e adequação à fase; observe art. 40 para discussão de crédito. Se já houve concessão, selecione recurso, prazo e efeito a partir de intimação real e regime atual, em vez de objeção tardia.
Entregue admissibilidade, minuta da manifestação escolhida, riscos e contrapontos. Se faltarem dados, roteiro de prova/pendências sem certificar peça pronta, consulta, contato, protocolo ou decisão realizados.

INPUT DO USUÁRIO: [descreva a classe e o valor do crédito do impugnante, o resultado da votação na AGC por classe, as condições específicas do plano que considera abusivas ou ilegais, e qualquer evidência de fraude ou conluio]

## Dicas

• Confirme fase e publicações: art. 55 tem dois marcos possíveis; adesões e recurso contra concessão têm procedimento próprio. Não confunda objeção ao plano e impugnação de crédito.
• Mais de um terço na dissidente significa votos favoráveis, computados como no art. 45; votos contrários não satisfazem o inciso III do art. 58.
• Discordância sobre deságio/prazo não autoriza revisão judicial do mérito econômico. Relacione cada pedido a vício jurídico e prova.
• Não há suspensão automática. Fundamente tutela adequada e respeite a vedação do art. 40 no seu objeto específico.
• Não presuma fraude por cessão/veto, nem supressão de garantia de quem não anuiu só porque o plano teve maioria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
