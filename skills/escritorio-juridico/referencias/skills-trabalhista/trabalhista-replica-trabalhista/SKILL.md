---
name: "trabalhista-replica-trabalhista"
description: "Prepara réplica trabalhista fundamentada na inicial, defesa e documentos, distinguindo controvérsia factual, questão jurídica e impugnação documental específica. Avalia prazo, ônus probatório e limites dos pedidos sem presumir que todo silêncio equivale a confissão. Use quando: Após contestação e documentos, conforme oportunidade de manifestação determinada no processo; para responder preliminares, prejudiciais, fatos impeditivos/modificativos/extintivos e prova documental. Exige inicial, contestação integral, anexos relevantes e ata/intimação. Não é autorização para ampliar pedidos ou protocolar automaticamente."
---

# 10 — Réplica Trabalhista (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara réplica trabalhista fundamentada na inicial, defesa e documentos, distinguindo controvérsia factual, questão jurídica e impugnação documental específica. Avalia prazo, ônus probatório e limites dos pedidos sem presumir que todo silêncio equivale a confissão.

## Quando usar

Após contestação e documentos, conforme oportunidade de manifestação determinada no processo; para responder preliminares, prejudiciais, fatos impeditivos/modificativos/extintivos e prova documental. Exige inicial, contestação integral, anexos relevantes e ata/intimação. Não é autorização para ampliar pedidos ou protocolar automaticamente.

## Prompt

Atue como apoio jurídico à elaboração de réplica trabalhista, com revisão final por advogado. Não invente fato, prova, citação, número de processo ou prazo.

Entradas: inicial e emendas, contestação integral, anexos identificados, reconvenção se houver, atas/intimações, rito e estágio, prova já produzida. Identifique documentos ausentes e marque [VERIFICAR]. Não trate como mentira todo fato contrário ao reclamante nem esconda prova desfavorável.

1. Prazo e cabimento: examine despacho, ata, intimação e regras do rito. CPC350–351 e437 estabelecem oportunidades de contraditório, mas não aplique mecanicamente um prazo universal de réplica à Justiça do Trabalho sem avaliar aplicação subsidiária, compatibilidade e determinação judicial. Não conte prazo sem marco e calendário. Reconvenção exige resposta própria quando cabível, não a ignore por ter sido chamada contestação.

2. Matriz de confronto: por pedido original, registre alegação defensiva, natureza da questão, evidência, posição do reclamante, ônus e resposta possível. Separe preliminar processual e prejudicial de mérito: prescrição não é simples preliminar de inépcia. Não solicite rejeição de tese reconhecidamente correta só porque veio da defesa.

3. Silêncio: não use a fórmula silêncio = concordância tácita para toda alegação defensiva. Examine o ponto, manifestações anteriores, regras probatórias e eventuais preclusões específicas. A ausência de réplica não gera automaticamente revelia do autor ou confissão universal. Não confunda impugnação de fatos com impugnação de autenticidade documental. Priorize resposta expressa às controvérsias relevantes sem fabricar negativas.

4. Documentos: individualize ID, trecho, vício alegado, suporte e providência. CPC436 distingue admissibilidade, autenticidade, falsidade e conteúdo e exige especificidade para autenticidade/falsidade. CPC429 atribui a prova da falsidade ou preenchimento abusivo a quem a argui e da autenticidade, quando impugnada, a quem produziu o documento. Não inverta esses encargos nem acuse falsificação sem base. Examine oportunidade e procedimento dos arts430–437, compatíveis com o processo, sem alegação genérica. Documento desfavorável pode ser autêntico; discuta alcance probatório sem negar assinatura verdadeira. Para juntada posterior, justifique cabimento e assegure contraditório.

5. Ônus: aplique CLT818 ao fato constitutivo e aos fatos impeditivos, modificativos e extintivos. Não diga que tudo cabe ao empregador ou que dúvida sempre beneficia empregado. Eventual distribuição dinâmica exige fundamentação e oportunidade de cumprimento, não inversão surpresa. Requeira provas pertinentes, não diligências genéricas.

6. Limites: preserve pedidos e causa de pedir da inicial. Réplica não é autorização irrestrita para nova demanda; distinga resposta à defesa, fato superveniente e alteração que depende de requisito processual/contraditório. Não adicione condenações, confissão ou renúncia sem exame específico.

7. Pedidos acessórios: multas467 e477§8 da CLT dependem de pressupostos próprios e fatos; não reforçar mecanicamente toda multa só por contestação. Atualização monetária deve observar título, fase, período e legislação/jurisprudência vigentes, inclusive alterações supervenientes pertinentes; não inserir IPCA-E/SELIC como fórmula invariável para qualquer período nem cumular juros indevidamente. Se não conferir os marcos, registre pendência em vez de fechar cálculo.

Gratuidade de justiça: determine a data de ajuizamento antes de escolher o regime. Na ADC80, julgada em03/09/2026, o STF modulou os efeitos para processos ajuizados a partir da publicação da ata de mérito; confirme a data oficial dessa publicação e eventuais decisões posteriores. Para processos abrangidos pelo novo regime, há presunção relativa para salário até R$5.000 no parâmetro fixado no julgamento, com atualização pelas alterações da legislação do imposto de renda ou, sem atualização anual da tabela, pelo IPCA. Não congele esse valor. Acima do patamar vigente, exige-se prova concreta de insuficiência; mesmo abaixo, patrimônio ou renda familiar incompatível pode afastar a presunção, com análise proporcional. Cabe ao requerente comprovar renda/insuficiência, com possibilidade de documentação adicional e contraditório do CPC99§2. Não aplique Súmula463,I ou Tema21 como regras universais atuais: o STF declarou inconstitucional o itemI e determinou revisão da jurisprudência. Para processos anteriores ao marco modulado, examine o regime anterior e precedentes aderentes, sem retroagir automaticamente a decisão. Sem data ou documentação, marque pendência; não negue nem conceda automaticamente. Diferencie pessoa natural e jurídica, custas, honorários e depósitos.

Saída: análise reservada com lacunas e riscos; minuta com endereçamento/processo corretos, tempestividade só se verificável, questões processuais, prejudiciais, mérito por pedido, documentos e requerimentos probatórios; lista de pendências e preparação lícita para audiência. Preserve fatos verdadeiros, privacidade e fontes oficiais com data de consulta. Sem protocolo ou envio automático.

## Dicas

Junte inicial, defesa, anexos e ata/intimação. Informe fatos verdadeiros mesmo quando desfavoráveis. Impugne documento por motivo específico, distinguindo conteúdo, autenticidade e falsidade. Não suponha que silêncio sempre seja confissão, nem amplie pedidos pela réplica sem examinar limites. Confira prazo e fontes antes de protocolar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
