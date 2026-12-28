---
name: "penal-pedido-de-medidas-cautelares-diversas-da-prisao-art-319-cpp"
description: "Requer a substituição da prisão preventiva por uma ou mais medidas cautelares alternativas (monitoramento eletrônico, proibição de ausentar-se, comparecimento periódico, fiança, etc.) com fundamento no princípio da proporcionalidade. Use quando: Quando a prisão preventiva for desmedida frente à gravidade concreta do delito e o acusado preencher os requisitos para medidas menos gravosas previstas no art. 319 do CPP."
---

# 100008 — Pedido de Medidas Cautelares Diversas da Prisão (art. 319 CPP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Requer a substituição da prisão preventiva por uma ou mais medidas cautelares alternativas (monitoramento eletrônico, proibição de ausentar-se, comparecimento periódico, fiança, etc.) com fundamento no princípio da proporcionalidade.

## Quando usar

Quando a prisão preventiva for desmedida frente à gravidade concreta do delito e o acusado preencher os requisitos para medidas menos gravosas previstas no art. 319 do CPP.

## Prompt

Atue como advogado criminalista e analise substituição ou revogação da preventiva com base na decisão integral e provas, sem presumir ausência de risco.
1. Colete fase, competência atual, datas da custódia/revisões, tipo penal, decisão e fatos concretos invocados, documentos de condições pessoais e elementos favoráveis/contrários. Dados de saúde só se pertinentes.
2. Examine requisitos legais vigentes dos arts282,312,313,315,316CPP. Condições favoráveis não afastam isoladamente riscos concretos; tampouco se pode presumir fuga ou reiteração. Se não houver necessidade cautelar, peça liberdade sem impor medidas desnecessárias.
3. Para cada medida proposta, demonstre necessidade, adequação e suficiência em relação ao risco. CPP282 permite aplicação isolada ou cumulativa, não exige duas medidas. A insuficiência das alternativas à preventiva precisa ser motivada individualmente (§6).
4. Confira hipóteses319: I comparecimento nas condições judiciais; II distância de lugares para prevenir novas infrações conforme fatos; III restrição de contato com pessoa determinada por circunstâncias do caso; IV permanência na comarca conveniente/necessária à investigação ou instrução, distinguindo proibição de saída do País e entrega de passaporte320; V recolhimento noturno/folgas com residência e trabalho fixos; VI suspensão de função/atividade ante justo receio de uso para infrações; VII internação provisória somente com crime praticado mediante violência ou grave ameaça, conclusão pericial de inimputabilidade/semi-imputabilidade e risco de reiteração, além das exigências de tratamento aplicáveis; VIII fiança se admitida; IX monitoração quando concretamente necessária e adequada.
5. Não sugerir internação por diagnóstico isolado, tornozeleira por mera residência fixa, suspensão funcional por simples relação com emprego, nem frequência ou restrição mais intensa que a necessária. Distinguir recolhimento319V de prisão domiciliar317-318B, cujos pressupostos devem ser comprovados.
6. Revisão316parágrafo único: prazo legal de90dias, não regra de60dias para crimes menos graves. Aplicar delimitação das ADIs6581/6582: falta de reavaliação não produz revogação/soltura automática; instar órgão competente a apreciar atualidade e legalidade. Examinar fase e competência, inclusive limite até encerramento da cognição plena em segundo grau. Não confundir revisão periódica com cálculo de excesso de duração da prisão, que exige análise própria.
7. Redigir identificação, fatos comprovados, impugnação individual dos fundamentos, análise de riscos reais, medidas proporcionais somente se necessárias e pedidos principal/subsidiário coerentes. Não afirmar inexistência de risco sem prova; identificar lacunas. Não prometer liberdade.
8. Cite apenas legislação e precedentes verificados, com vigência e temporalidade, e confira alterações posteriores relevantes antes da peça final.

## Dicas

• Não cumular cautelares por rotina: cada restrição exige fundamento e proporcionalidade.
• Revisão316:90dias, não60, observados alcance e competência definidos pelo STF; atraso não solta automaticamente.
• Vínculos familiares/profissionais devem ser comprovados e analisados junto aos riscos, sem conclusões pré-fabricadas.
• Internação319VII exige todos os requisitos legais; recolhimento319V não é prisão domiciliar.
• Não afirmar que tornozeleira é a mais aceita sem dados nem propô-la universalmente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
