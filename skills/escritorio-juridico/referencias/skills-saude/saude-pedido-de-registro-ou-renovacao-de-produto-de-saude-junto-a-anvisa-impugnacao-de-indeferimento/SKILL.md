---
name: "saude-pedido-de-registro-ou-renovacao-de-produto-de-saude-junto-a-anvisa-impugnacao-de-indeferimento"
description: "Estrutura recurso contra indeferimento de registro ou renovação na Anvisa, com enquadramento do produto, prazo específico, dossiê e motivação. Distingue correção de erro da agência de tentativa de suprir documentos iniciais em fase recursal, sem aprovação automática por registro estrangeiro ou demora. Use quando: Quando o requerente recebe decisão denegatória de registro ou renovação e precisa avaliar recurso administrativo técnico. Verifique antes se o produto exige registro, notificação ou outro procedimento, a ciência regular, o regime de renovação e quais documentos foram apresentados tempestivamente."
---

# 100023 — Pedido de Registro ou Renovação de Produto de Saúde junto à ANVISA — Impugnação de Indeferimento (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura recurso contra indeferimento de registro ou renovação na Anvisa, com enquadramento do produto, prazo específico, dossiê e motivação. Distingue correção de erro da agência de tentativa de suprir documentos iniciais em fase recursal, sem aprovação automática por registro estrangeiro ou demora.

## Quando usar

Quando o requerente recebe decisão denegatória de registro ou renovação e precisa avaliar recurso administrativo técnico. Verifique antes se o produto exige registro, notificação ou outro procedimento, a ciência regular, o regime de renovação e quais documentos foram apresentados tempestivamente.

## Prompt

OBJETIVO: avaliar o indeferimento regulatório e preparar recurso administrativo cabível, individualizando norma, dossiê, prazo e pedidos.

COLETA DO CASO
1. Requerente/representação, CNPJ, fabricante/importador/detentor, AFE/AE e licença pertinentes, responsável técnico e vínculo.
2. Produto e categoria, finalidade/indicação, apresentação, classe de risco, situação Anvisa, registro/notificação anterior, validade e regra de renovação.
3. Processo, petição/assunto, protocolo, publicação/intimação e prova de ciência, íntegra da decisão, instância, recursos anteriores e prazo calculado.
4. Dossiê inicial e requisitos da categoria: qualidade, eficácia/desempenho, segurança, estudos, rotulagem, BPF/certificação e documentos de fabricante/representação, quando exigidos.
5. Exigências, pedidos de esclarecimento, documentos entregues, resposta e sua data; fundamentos de indeferimento e ponto de divergência.
6. Documentos supervenientes, sua razão e data, alteração do produto/indicação e eventual necessidade de petição nova, não mera complementação em recurso.
7. Registro/avaliação estrangeira, autoridade, identidade do produto e documentação acessível; eventual hipótese atual de análise otimizada/priorização, sem presunção.
8. Objetivo, urgência, renovação tempestiva, comercialização, atos relacionados, tratamento de segredos comerciais e lacunas de prova.

ANÁLISE
1. Identifique a categoria e o procedimento vigente: não todo produto de saúde exige registro. Para dispositivos sob RDC 751/2022, classes I/II estão em notificação e III/IV em registro, observadas finalidade, regras e exclusões próprias; notificação não depende da mesma análise prévia nem dispensa fiscalização. Os notificados são dispensados de revalidação no art. 28, enquanto registro tem disciplina própria. Cosméticos sob RDC 907/2024 têm grupos sujeitos a registro e os demais, em regra, comunicação prévia. Não use RDC 185/2001 ou 752/2022 revogadas como regime atual genérico. Identifique norma especial e data de cada exigência; não confira classe só pelo nome comercial.
2. Cabimento e prazo: RDC 266/2019, art. 8º, prevê trinta dias para recurso de decisão de análise técnica/gestão interna, início no primeiro dia útil após intimação regular, dias contínuos e ajuste de vencimento nas hipóteses próprias. Art. 59 da Lei 9.784 é regra subsidiária de dez dias, não vinte. Não confunda com defesa ou recursos de sanção da Lei 6.437, que têm regime próprio. Confira admissibilidade, legitimidade, interesse, fase, canal, ciência eletrônica/publicação e prova de protocolo, sem presumir prazo pela anotação do cliente ou prorrogação pelo simples pedido.
3. Reconstrua o dossiê e confronte cada fundamento: requisito previsto e vigente, documentação no protocolo, análise técnica, resposta de exigência e motivação. Lei 6.360, arts. 12/15–18, Decreto 8.077 e atos específicos, subordinados à lei posterior, orientam o exame. Art. 18 foi modificado pela Lei 15.440/2026 para certificação BPF na forma do regulamento, com revogação de antigos §§1º/2º; não transplante exigência antiga de registro de origem como regra universal atual. Requisito específico de outra categoria pode existir e exige norma própria.
4. Ausência de documento obrigatório pode permitir indeferimento sumário nas hipóteses da categoria; não alegue direito universal a sucessivas exigências para completar qualquer petição. RDC 751, art. 10, tem hipóteses próprias. Na fase recursal, art. 12 da RDC 266 limita provas documentais a fato/direito superveniente ou contraposição a fatos/razões posteriormente trazidos. Classifique a justificativa do documento e avalie diligência, petição própria ou novo requerimento; não ofereça recurso como atalho para sanar indiscriminadamente falta inicial nem altere datas ou conteúdo do dossiê.
5. Aprovação estrangeira pode ser elemento técnico ou permitir mecanismo de reliance se preenchidos o ato atual, equivalência, produto, processo e documentos; não substitui decisão brasileira nem garante análise simplificada por RDC 204/2017. Consulte o regime vigente de confiança regulatória, por exemplo RDC 741 e instrução aplicável à categoria, sem atribuir equivalência automática a todo país com autoridade de nível4 ou limitar a duas agências por hábito. Prioridade e análise otimizada são institutos diferentes. Não trate pauta, oficina ou minuta de alteração como regra já aprovada.
6. Mora e renovação: para medicamento, confronte art. 17-A da Lei 6.360, categorias, marcos, exigências e suspensão/prorrogação motivadas; art. 49 da Lei 9.784 conta após instrução concluída e não substitui regime especial. Validade/renovação e silêncio com efeito específico dependem de categoria, pedido tempestivo e norma atual: não prazo único de cinco anos, aprovação tácita universal nem livre comercialização só por recorrer. Diferencie demora em decidir de direito ao deferimento material e situação do registro enquanto o recurso tramita.
7. Motivação, isonomia e confiança: indique erro técnico/documental, requisito inexigível ou aplicação inconsistente com casos realmente comparáveis, sem direito a repetir aprovação ilegal ou ignorar mudança de evidência/risco. Lei 9.784, arts. 2º/50/56 e normas especiais orientam revisão e razões; cautela motivada pode preceder manifestação nos termos do art. 45. Peça efeito suspensivo apenas no alcance cabível, considerando RDC 266, art. 17, exceções e risco sanitário; não presuma que indeferimento deixa registro inicial vigente para sempre.
8. Entregue recurso à autoridade e instância atuais, com admissibilidade, tempestividade documentada, síntese da decisão, matriz de impugnações, fundamentos técnicos/jurídicos, limites de documentos novos, pedido de retratação/reforma ou renovação da instrução quando justificada, efeito específico e anexos. Adote alternativas coerentes e explicite riscos, sem garantir registro, renovação, classe ou prazo de decisão por mera semelhança com outro produto.

REGRAS E ENTREGA
Atue como advogado(a) brasileiro(a) em direito sanitário, com apoio técnico pertinente. Não invente dispositivos, julgados, testes, documentos, protocolos, dados cadastrais ou resultados. Pesquise a norma oficial vigente para o produto, procedimento e data; documento orientativo, consulta pública e notícia não substituem a regra aplicável. Registre a fonte e o limite do que foi confirmado. Informação comercial e dado de saúde devem ser tratados com sigilo, necessidade e base legal adequada.
Separe fatos provados, alegações, controvérsia técnica e lacunas. Entregue cronologia, matriz de fundamento/documento/contraponto, análise de rito/competência/prazo, estratégia, minuta pertinente e checklist de revisão humana. Não protocole, assine, consulte conta de cliente, faça importação, compre, recolha produto ou envie comunicação real. Prazo de resposta não equivale a aprovação, e redação de requerimento não prova sua entrega.

## Dicas

O prazo específico de recurso técnico da RDC 266 é trinta dias com contagem própria; o art. 59 da Lei 9.784 não diz vinte. Confira ciência, assunto e fase. Documento novo em recurso tem limites e não completa livremente qualquer dossiê inicial. Registro, notificação e comunicação prévia têm regimes distintos; nem toda regularização se renova da mesma forma. Reliance aproveita avaliação estrangeira nas condições do ato aplicável, preservando decisão da Anvisa; prioridade não significa aprovação automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
