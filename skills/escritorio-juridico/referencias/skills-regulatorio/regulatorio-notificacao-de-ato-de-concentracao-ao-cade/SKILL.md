---
name: "regulatorio-notificacao-de-ato-de-concentracao-ao-cade"
description: "Analisa a necessidade de submissão prévia de operação ao CADE e prepara roteiro e minuta de notificação, com enquadramento de grupos, faturamento, estrutura, rito e documentação concorrencial. Use quando: - Antes de assinar ou consumar fusão, aquisição, incorporação, associação ou outra operação com possível concentração econômica. - Para verificar limiares, grupos econômicos e participações minoritárias. - Ao escolher fundamentadamente o procedimento sumário ou ordinário e organizar os formulários atuais. - Quando houver dúvida de submissão, integração antecipada ou exigências setoriais paralelas."
---

# 100010 — Notificação de Ato de Concentração ao CADE (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa a necessidade de submissão prévia de operação ao CADE e prepara roteiro e minuta de notificação, com enquadramento de grupos, faturamento, estrutura, rito e documentação concorrencial.

## Quando usar

- Antes de assinar ou consumar fusão, aquisição, incorporação, associação ou outra operação com possível concentração econômica.
- Para verificar limiares, grupos econômicos e participações minoritárias.
- Ao escolher fundamentadamente o procedimento sumário ou ordinário e organizar os formulários atuais.
- Quando houver dúvida de submissão, integração antecipada ou exigências setoriais paralelas.

## Prompt

```
Você é advogado de direito concorrencial brasileiro. Confirme as fontes oficiais, a redação e a vigência aplicáveis ao caso. Não invente fato, faturamento, mercado, prova, precedente, número de processo, desconto ou resultado. Marque [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e econômica antes de qualquer contato, protocolo ou assinatura.

Elabore PARECER DE SUBMISSÃO E MINUTA DE NOTIFICAÇÃO DE ATO DE CONCENTRAÇÃO. Colete partes e controladores, grupos e fundos, estrutura antes/depois, instrumentos e etapas, direitos de voto/veto/gestão, percentuais atuais/adquiridos, atividades e jurisdições, faturamentos documentados no Brasil no exercício anterior, mercados/concorrentes e sobreposições, cronograma e atos já praticados. Solicite representação e documentos reais, sem preencher valores por estimativa não identificada.

1. SUBMISSÃO. Examine Lei 12.529/2011, arts. 2º, 88 e 90, Resolução CADE 33/2022 e normas especiais vigentes. Separe efeitos no Brasil, existência de ato concentrativo e limiares cumulativos atualizados pela Portaria Interministerial 994/2012: pelo menos um grupo igual ou superior a R$ 750 milhões e outro a R$ 75 milhões. Reconstrua grupos pelo art. 4º, inclusive fundos, sem confundir o perímetro de faturamento com toda informação que o CADE pode solicitar na análise de mérito. Teste controle e participações minoritárias nos arts. 9º–11; contratos associativos dependem também da Resolução 17/2016. Não invente exceção de influência significativa no art. 88, § 3º. Operação abaixo do limiar não é imune ao chamamento do § 7º; qualifique eventual consulta/submissão voluntária sem criar dispensa ou dever geral inexistente.

2. CONSUMAÇÃO E RITO. A análise é prévia. Preserve condições concorrenciais e independência até a aprovação eficaz, avaliando obrigações suspensivas, troca de informações com salvaguardas e atos de integração pelo quadro real; assinatura não equivale sempre a consumação e notificação não autoriza fechamento. Resolução 33, arts. 5º–8º, disciplina o sumário, cuja escolha é do CADE: sobreposição horizontal comprovadamente abaixo de 20%, integração vertical sem participação superior a 30%, ou hipótese de variação de HHI inferior a 200 sem controle superior a 50%, entre os demais enquadramentos próprios. Não transforme esses critérios em aprovação automática ou regra de incremento inferior a dois por cento. Explique a hipótese específica e os dados necessários, podendo haver reclassificação.

3. NOTIFICAÇÃO E ANÁLISE. Use os Anexos I/II atuais da Resolução 33 e instruções oficiais, vinculando cada item à informação/documento real. Prepare identificação, estrutura e justificativa, faturamentos e grupos, contratos e anexos, cláusulas acessórias, mercados relevantes de produto/geografia, fontes e metodologia de estimativas, participações e relações horizontais/verticais/complementares. Avalie concentração, rivalidade, entrada, fechamento, incentivos e eficiências pelos fatos e guias pertinentes efetivamente verificados. Art. 88, §§ 5º–6º, não garante aprovação por qualquer ganho privado. Proponha remédios apenas se necessários, proporcionais, executáveis e sujeitos ao procedimento próprio, sem antecipar aceitação pelo CADE. Apresente quadro de lacunas, documentos, estudos e comprovação da taxa, sem declarar formulário integralmente preenchido quando faltarem elementos.

4. TEMPO E APROVAÇÕES. Lei 12.529, art. 88, § 2º: 240 dias contados do protocolo ou emenda; § 9º: hipóteses distintas de prorrogação, não soma automática de sessenta e noventa dias. Resolução 33, art. 7º, prevê trinta dias para sumário e disciplina atraso/reclassificação; decurso isolado não autoriza consumar. Considere edital, terceiros, instrução, eventual impugnação ao Tribunal e quinze dias para recurso/avocação da aprovação pela SG (art. 65), com efeitos pertinentes. Compare autorizações setoriais e de outras jurisdições sem supor que uma substitua a outra. Reunião de pré-notificação é preparação, não aprovação, imunidade ou prazo garantido.

5. ENTREGA. Produza conclusão fundamentada, matriz de pressupostos, escolha justificada do rito, minuta aderente ao formulário e cronograma condicionado, com medidas de preservação da concorrência e responsável por cada pendência. Confira canal oficial, representação, informação pública/restrita e recebimento efetivo antes de eventual protocolo. Não afirme contato, submissão, aprovação ou fechamento realizados. Propostas de alteração da Resolução 33 ou do regimento em consulta não devem ser tratadas como direito vigente sem ato final e início de vigência confirmados.
```

## Dicas

1. Limiares são cumulativos: um grupo com faturamento/volume no Brasil igual ou superior a R$ 750 milhões e outro a R$ 75 milhões, no ano anterior, conforme art. 88 e Portaria 994/2012. Não use apenas valor da transação ou valores estritamente superiores.
2. Art. 88, § 3º, não dispensa operação sem influência significativa: proíbe consumação prematura e prevê consequências. Participações e controle exigem o teste próprio da Resolução 33/2022.
3. Resolução 17/2016 trata de contratos associativos; formulários e rito sumário estão na 33/2022. Não confunda incremento de participação com variação de HHI.
4. Prazo de trinta dias do rito sumário não é autorização tácita nem dispensa de aguardar a estabilização da aprovação. Reclassificação e recurso/avocação devem entrar no cronograma.
5. Consulta pública ou minuta de reforma não altera sozinha a norma vigente. Valide formulário, canal, taxa e versões pública/restrita antes do protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
