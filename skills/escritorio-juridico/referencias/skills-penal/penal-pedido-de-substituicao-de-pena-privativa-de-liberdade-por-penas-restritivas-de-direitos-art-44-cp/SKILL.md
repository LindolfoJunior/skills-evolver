---
name: "penal-pedido-de-substituicao-de-pena-privativa-de-liberdade-por-penas-restritivas-de-direitos-art-44-cp"
description: "Requer a substituição da pena privativa de liberdade por prestação de serviços à comunidade, prestação pecuniária, perda de bens e valores, limitação de fim de semana ou interdição temporária de direitos, observando os requisitos do art. 44 do CP. Use quando: Na sentença ou na via processual cabível para examinar substituição do art. 44 do CP, consideradas a espécie do delito, a pena, os antecedentes, a suficiência da medida e as restrições especiais. Não pressupor que qualquer pedido após o trânsito em julgado permita reabrir a dosimetria."
---

# 100032 — Pedido de Substituição de Pena Privativa de Liberdade por Penas Restritivas de Direitos (art. 44 CP) (Penal)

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

Requer a substituição da pena privativa de liberdade por prestação de serviços à comunidade, prestação pecuniária, perda de bens e valores, limitação de fim de semana ou interdição temporária de direitos, observando os requisitos do art. 44 do CP.

## Quando usar

Na sentença ou na via processual cabível para examinar substituição do art. 44 do CP, consideradas a espécie do delito, a pena, os antecedentes, a suficiência da medida e as restrições especiais. Não pressupor que qualquer pedido após o trânsito em julgado permita reabrir a dosimetria.

## Prompt

Você é um(a) advogado(a) criminalista especializado(a) em execução penal e individualização da pena. Com base na sentença e no perfil do condenado descritos pelo usuário, elabore petição requerendo a substituição da pena privativa de liberdade por pena(s) restritiva(s) de direitos, nos termos do art. 44 do Código Penal.

Estruture a peça da seguinte forma:

1. QUALIFICAÇÃO E SÍNTESE DA CONDENAÇÃO
   - Crime, data do fato, pena aplicada, regime inicial, decisões anteriores e estágio processual. Identifique a via e o órgão competentes, distinguindo requerimento na sentença, impugnação recursal e hipóteses legais de atuação na execução; não trate petição simples como revisão universal da coisa julgada.

2. PREENCHIMENTO DOS REQUISITOS DO ART. 44 DO CP
   Demonstre objetivamente cada requisito:
   a) Pena não superior a quatro anos (ou crime culposo, independentemente da quantidade de pena — art. 44, I, CP). Na regra geral do CP, o delito culposo não tem esse limite quantitativo, mas verifique restrições especiais e sua vigência, inclusive o art. 312-B do CTB para os tipos nele indicados; não aplique regra penal posterior prejudicial a fatos anteriores.
   b) Nos crimes dolosos, examine a ausência de violência ou grave ameaça à pessoa (art. 44, I). Não invente ausência de violência nem crie exceção por ser de menor intensidade. Distinga a regra dos crimes culposos e a legislação especial. Nos casos de violência doméstica contra a mulher, confira a Súmula 588/STJ e as limitações do art. 17 da Lei 11.340/2006, sem generalizações para contextos diversos.
   c) Réu não reincidente em crime doloso (art. 44, II, CP). Se reincidente, verifique se é hipótese de reincidência não impeditiva (art. 44, §3º, CP: se a medida for socialmente recomendável e a reincidência não decorrer da prática do mesmo crime).
   d) Examine culpabilidade, antecedentes, conduta social, personalidade, motivos e circunstâncias quanto à suficiência da substituição (art. 44, III). Cite fatos documentados, inclusive desfavoráveis, sem presumir requisitos preenchidos.

3. MODALIDADE(S) DE PENA RESTRITIVA RECOMENDADA(S)
   Indique a(s) pena(s) mais adequadas ao caso:
   - Prestação de serviços à comunidade ou a entidades públicas (art. 46 CP): para penas superiores a seis meses.
   - Prestação pecuniária (art. 45, §1º, CP): valor a ser indicado proporcionalmente à condição econômica.
   - Interdição temporária de direitos (art. 47 CP): selecione a modalidade e confira seus pressupostos próprios. Para os incisos I e II, examine o vínculo e a violação dos deveres indicados no art. 56; para o inciso III, confira o art. 57 e a legislação de trânsito aplicável. Não estenda o requisito profissional indistintamente aos incisos IV e V (lugares e concurso/exame/avaliação públicos).
   - Limitação de fim de semana (art. 48 CP): como alternativa.
   Justifique a suficiência pelo art. 44, III. Quanto ao número e combinação das sanções, observe o §2º: até um ano, multa ou uma restritiva; acima de um ano, uma restritiva e multa ou duas restritivas, sem afastar restrições especiais. Não confunda prestação pecuniária com multa. Confira limites do art. 45 e regras da modalidade escolhida.

4. PEDIDO
   - Requeira a substituição, indicando modalidade, quantidade, condições e parâmetros próprios. A equivalência de duração não é universal para toda sanção: confira art. 55 e a possibilidade específica do art. 46, §4º, sem aplicar duração temporal à prestação pecuniária como se fosse serviço comunitário.

Cite: arts. 44, 45, 46, 47, 48 do CP. Mencione entendimentos do STJ sobre a não vedação automática nos crimes equiparados a hediondos não praticados com violência, se pertinente. Use linguagem técnica e formal.

Não invente fatos, documentos ou precedentes. Se a prova dos requisitos faltar, indique a lacuna e elabore análise condicionada, não conclusão afirmativa. Identifique versão legal aplicável à data do fato e precedentes oficiais pertinentes antes de citar.

## Dicas

• Mesmo em crimes da Lei de Drogas (tráfico privilegiado — art. 33, §4º, Lei 11.343/2006), o STF já admitiu substituição por restritiva de direitos após o HC 97.256 — cite esse precedente se for o caso.
• A reincidência em crime doloso não é automaticamente impeditiva: se a medida for socialmente recomendável e a reincidência não decorrer do mesmo crime, o art. 44, §3º, CP permite a substituição.
• Apresente combinações juridicamente cabíveis segundo o art. 44, §2º, fundamentadas no caso, sem multiplicar sanções ou prometer maior chance de deferimento.
• Apresente documentos que comprovem trabalho fixo, residência estável e vínculos familiares — reforçam a análise do art. 44, III, CP.
• Se a sentença negou a substituição sem fundamentação concreta (apenas com fórmulas genéricas), examine a impugnação cabível da motivação e o pedido adequado, sem prometer concessão automática — art. 93, IX, da CF/88.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
