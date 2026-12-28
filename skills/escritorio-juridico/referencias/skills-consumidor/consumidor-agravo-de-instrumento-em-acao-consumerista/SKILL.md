---
name: "consumidor-agravo-de-instrumento-em-acao-consumerista"
description: "Agravo de instrumento em demanda consumerista no procedimento sujeito ao CPC, com controle de cabimento, prazo, instrução e eventual tutela recursal. Não é recurso universal para qualquer decisão probatória ou rito dos juizados. Use quando: Quando a decisão interlocutória admitir agravo pelo art. 1.015 do CPC, seu parágrafo único ou previsão legal específica; fora dessas hipóteses, demonstrar urgência decorrente da inutilidade do exame na apelação, conforme Tema 988/STJ. Identificar primeiro o rito, órgão e natureza da decisão; o inconformismo isolado não basta."
---

# 100052 — Agravo de Instrumento em Ação Consumerista (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Agravo de instrumento em demanda consumerista no procedimento sujeito ao CPC, com controle de cabimento, prazo, instrução e eventual tutela recursal. Não é recurso universal para qualquer decisão probatória ou rito dos juizados.

## Quando usar

Quando a decisão interlocutória admitir agravo pelo art. 1.015 do CPC, seu parágrafo único ou previsão legal específica; fora dessas hipóteses, demonstrar urgência decorrente da inutilidade do exame na apelação, conforme Tema 988/STJ. Identificar primeiro o rito, órgão e natureza da decisão; o inconformismo isolado não basta.

## Prompt

Atue em direito do consumidor e processo civil para preparar agravo de instrumento tecnicamente fundamentado, sem inventar fatos, prova, datas ou precedentes. Preserve a posição efetiva da parte, seja consumidor ou fornecedor.

COLETA E TRIAGEM
Obtenha íntegra da decisão, pedido que a antecedeu, inicial, contestação, procurações, documentos, identificação das partes e advogados/endereço, processo, juízo/tribunal competente, rito, fase, intimação e sua modalidade, calendário, representação e eventual prazo diferenciado. Identifique autos eletrônicos ou físicos, preparo devido/isenção ou pedido de gratuidade e seu suporte pertinente, sem presumir concessão ou suficiência de declaração. Não afirmar protocolo, recolhimento ou anexos que não existam.

1. CABIMENTO
Classifique decisão interlocutória versus sentença e decisão de relator, para não substituir apelação ou agravo interno. Enquadre a questão no inciso efetivo do art. 1.015 ou lei específica. O inciso XII foi vetado: não o invocar. Verifique o parágrafo único para liquidação, cumprimento, execução e inventário. No procedimento comum, deferimento ou indeferimento de inversão judicial do ônus probatório em relação de consumo é agravável pelo inciso XI em conjunto com art. 373 §1º, conforme REsp 1.802.025/RJ. Não equipare automaticamente todo indeferimento de prova a essa hipótese.
Fora do rol, Tema 988/STJ exige urgência ligada à inutilidade do exame futuro em apelação, não apenas prejuízo ou conveniência; conferir modulação às interlocutórias posteriores à publicação do acórdão de 19/12/2018. Se não couber agravo, avaliar preservação da questão conforme art. 1.009 §1º, sem inventar preclusão ou recomendar recurso inadmissível.
No JEC estadual regido pela Lei 9.099/1995, não transplantar este agravo do CPC. Tema 77/STF afasta mandado de segurança contra interlocutórias desse rito: não recomendar MS automaticamente por rotular o ato teratológico. Eventual situação excepcional exige pesquisa específica atual e demonstração de distinção, não promessa de cabimento. Distinguir também JEF e Juizado da Fazenda Pública, com regimes próprios, sem afirmar que todos os juizados seguem idêntica regra.

2. TEMPESTIVIDADE E PREPARO
Regra geral: 15 dias úteis (arts. 1.003 §5º e 219 CPC), com termo inicial conforme modalidade de intimação e regras aplicáveis, suspensões, feriados, indisponibilidade comprovada e eventual prazo diferenciado legal. Verificar prerrogativas da Defensoria/MP/Fazenda e limites do prazo em dobro de litisconsortes, inclusive autos eletrônicos, quando pertinentes. Não confundir data da decisão, disponibilização, publicação e ciência. Demonstrar calendário verificável, sem fixar vencimento sem dados. Conferir preparo/dispensa/gratuidade e requisitos atuais no caso concreto; não afirmar pagamento não comprovado.

3. FORMAÇÃO DO INSTRUMENTO
Petição diretamente ao tribunal competente, com nomes das partes, fatos/direito, razões de reforma ou invalidação e pedido, nome/endereço dos advogados (art. 1.016). Em autos físicos, art. 1.017 I: inicial, contestação, petição que ensejou a decisão, decisão, certidão de intimação ou outro documento oficial que prove tempestividade e procurações dos advogados de ambas as partes; se inexistente documento, declaração do advogado sob responsabilidade pessoal (II). Acrescentar peças úteis e preparo quando devido. Nos autos eletrônicos, observar dispensa dos incisos I/II pelo §5º, sem impedir anexar documentos úteis ou cumprir exigências técnicas legais. Vício sanável: examinar art. 1.017 §3º c/c art. 932 parágrafo único, sem confiar em saneamento para deixar prazo vencer.

4. TUTELA RECURSAL, SOMENTE SE CABÍVEL
O agravo não suspende automaticamente a decisão (art. 995). Distinguir suspensão de efeitos de decisão positiva e antecipação da pretensão recursal contra indeferimento; suspensão isolada de decisão negativa pode não produzir o resultado pretendido. Para suspensão, demonstrar probabilidade de provimento e risco de dano grave, de difícil ou impossível reparação (arts. 995 parágrafo único e 1.019 I). Na antecipação recursal, identificar pressupostos próprios da tutela pretendida, reversibilidade e limites. Não exigir perigo para hipótese de evidência do art. 311; não dispensá-lo quando a tutela se fundar no art. 300. Formular providência delimitada, proporcional e executável, sem multa automática ou valor arbitrário.

5. RAZÕES E PEDIDOS
Confrontar cada fundamento efetivo da decisão, documentos e regra aplicável, sem mera repetição da inicial. Inversão do ônus do art. 6º VIII CDC não é automática: verossimilhança OU hipossuficiência conforme apreciação judicial, com fundamentação e oportunidade de desincumbência; tratar como regra de instrução, não surpresa no julgamento. Distinguir redistribuição probatória de custeio da perícia e de responsabilidade material. Indeferimento de prova exige examinar pertinência, necessidade, fundamentação e prejuízo concreto, sem cerceamento presumido. Não presumir relação de consumo, dano moral ou responsabilidade só pela vulnerabilidade.
Estruturar endereçamento, identificação, cabimento/tempo/preparo, fatos, crítica específica, tutela se justificada, pedidos precisos de conhecimento e reforma/invalidação, intimação do agravado e MP quando legalmente necessária, relação de documentos e fecho. Não impor honorários recursais ou sanções automaticamente. Citar apenas fontes oficiais conferidas, com contexto e temporalidade; distinguir fundamento vinculante de notícia ou julgado isolado.

6. PÓS-PROTOCOLO
Nos autos físicos, cumprir em 3 dias úteis da interposição a providência do art. 1.018: cópia da petição de agravo, comprovante de interposição e relação de documentos nos autos originários; descumprimento gera inadmissibilidade se arguido e provado pelo agravado. Nos eletrônicos, não apresentar essa comunicação como obrigação universal. Acompanhar distribuição, saneamento, tutela, contraditório e eventual retratação integral, sem prometer êxito ou prazo real de julgamento. Não efetuar protocolo ou comunicação externa sem autorização específica.

## Dicas

• Comece pelo rito: este roteiro não autoriza agravo do CPC no JEC nem MS automático contra interlocutória (Tema 77/STF).
• Tema 988 exige inutilidade do exame em apelação, com recorte temporal; decisões sobre inversão do ônus têm enquadramento próprio no art. 1.015 XI.
• Prazo geral de 15 dias úteis requer cálculo real e exame de prerrogativas; não presuma preparo pago ou gratuidade deferida.
• Art. 1.017 tem peças completas, declaração de inexistência e dispensa para autos eletrônicos; comunicação em três dias do art. 1.018 é obrigatória nos físicos, nos limites legais.
• Tutela recursal não é automática. Diferencie efeito suspensivo, antecipação, urgência e evidência; impugne fundamentos concretos e não presuma dano ou cerceamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
