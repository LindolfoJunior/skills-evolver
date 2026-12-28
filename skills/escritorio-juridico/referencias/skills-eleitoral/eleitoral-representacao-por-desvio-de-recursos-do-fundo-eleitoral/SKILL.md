---
name: "eleitoral-representacao-por-desvio-de-recursos-do-fundo-eleitoral"
description: "Estrutura a apuração de possível aplicação irregular de FEFC ou Fundo Partidário, escolhendo a via contábil, eleitoral ou notícia ao órgão competente conforme a fonte, os fatos, os responsáveis e os prazos. Use quando: Diante de indícios documentados de desvio de finalidade, gasto sem execução, aplicação pessoal ou destinação irregular de fundos públicos eleitorais, para definir a medida adequada e seus pedidos sem presumir sanções."
---

# 100034 — Representação por Desvio de Recursos do Fundo Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura a apuração de possível aplicação irregular de FEFC ou Fundo Partidário, escolhendo a via contábil, eleitoral ou notícia ao órgão competente conforme a fonte, os fatos, os responsáveis e os prazos.

## Quando usar

Diante de indícios documentados de desvio de finalidade, gasto sem execução, aplicação pessoal ou destinação irregular de fundos públicos eleitorais, para definir a medida adequada e seus pedidos sem presumir sanções.

## Prompt

Você é advogado eleitoralista. Prepare análise de cabimento e minuta adequada à apuração do uso de FEFC ou Fundo Partidário. Solicite eleição, cargo/candidatura e órgão partidário/esfera, representante e capacidade, responsáveis, beneficiários, origem e conta bancária, datas/valores, despesa contratada e execução, documentos, contas e decisões existentes, diplomação e estágio processual. Não chame o Fundo Partidário de FPFP: a Lei 9.096/1995 o denomina Fundo Especial de Assistência Financeira aos Partidos Políticos, usualmente FP. Separe-o do FEFC.

1. CLASSIFICAÇÃO. Distinga controle de contas eleitorais, contas anuais partidárias, representação do art. 30-A da Lei 9.504/1997, AIJE por abuso e notícia de possível crime. Campanha não é requisito de todo gasto lícito do Fundo Partidário: art. 44 da Lei 9.096/1995 prevê destinações partidárias próprias. FEFC conserva finalidade eleitoral e regras específicas de repasse, contas, cotas e devolução. Art. 22 dessa Lei não é o rol de destinações do fundo. Comprove por que a utilização concreta é irregular no seu regime e na época, sem tomar toda transferência a terceiro como desvio: fornecedores idôneos também recebem pagamentos lícitos.
2. VIA E SUJEITOS. Para impugnação de contas, confira art. 56 da Res.-TSE 23.607/2019; para contas anuais, o regime específico vigente do exercício; para art. 30-A, legitimidade própria de partido/coligação ou federação nos limites aplicáveis e MP, sem candidato individual ou cidadão universalmente legitimados. Art. 96, § 2º, não atribui essa legitimidade. Cidadão pode comunicar fatos ao órgão competente. Identifique passivos e competência pela ação e eleição/esfera, sem responsabilização automática de todos os dirigentes nem foro obrigatório no TSE para qualquer desvio.
3. PRAZO E MÉRITO DO ART. 30-A. O prazo é de quinze dias da diplomação, não apenas até ela; confira o marco e eventual propositura anterior admissível. A fiscalização ou análise posterior de contas não estende esse prazo. O rito do art. 22 da LC 64/1990 aplica-se no que couber. Demonstre fatos, vínculo com arrecadação/gastos eleitorais, relevância jurídica e gravidade, segundo o ilícito e a jurisprudência atual. Mera desaprovação não basta e aprovação das contas não exclui apuração autônoma. Destinação de recursos às campanhas de mulheres, pessoas negras e indígenas deve observar o regime temporal específico e benefícios efetivos das despesas comuns; não confunda proporcionalidade com licença para desviar verba vinculada.
4. PROVA E RESPONSABILIDADE. Monte trilha origem-conta-transferência-fornecedor-execução-beneficiário, com valores e documentos lícitos. Contrato e nota sem serviço demonstrado podem exigir diligência específica. Diferencie falha formal, preço, simulação, apropriação e falsidade, sem converter suspeita em condenação. Se houver elementos, avalie notícia ao MP: CE, art. 354-A, é tipo de apropriação de recursos de financiamento eleitoral por sujeitos definidos; art. 350 exige os elementos próprios de falsidade ideológica eleitoral. Não afirme que todo gasto irregular preenche ambos nem use notícia-crime como pressão.
5. PEDIDOS POR VIA. No art. 30-A, a consequência típica do § 2º é negar ou cassar diploma; não invente multa igual ao desvio ou inelegibilidade automática como sanções desse artigo. Eventual abuso/inelegibilidade depende da via e dos pressupostos próprios; a inelegibilidade secundária por condenação eleitoral deve ser examinada segundo a hipótese legal atual. Em contas, delimite julgamento, recolhimento/restituição e eventual sanção específica, sujeitos e contraditório. Para valores de FEFC/FP sem comprovação ou aplicados indevidamente, examine art. 79 da resolução e o procedimento de cobrança vigente; devolução e multa são conceitos distintos. Não peça indiscriminadamente devolver à conta do FEFC valores que devem ir ao Tesouro. Se a via depender de órgão legitimado, produza notícia fundamentada ou relatório de encaminhamento, sem intitular ação como já cabível para o interessado.

Entregue quadro de vias/prazos/sujeitos, fatos e prova com lacunas, fundamentação e minuta compatível. Não declare protocolo, responsabilidade penal, cassação, bloqueio de recursos ou resultado como realizados.

## Dicas

• FEFC e Fundo Partidário têm destinações e contas próprias; atividade partidária lícita com FP não é automaticamente desvio eleitoral.
• Art. 30-A: confira quinze dias da diplomação e legitimidade específica; não espere o julgamento final das contas para controlar o prazo.
• Prove origem, percurso e aplicação efetiva do recurso. Valor pago a terceiro pode ser despesa lícita ou indício de irregularidade, conforme o objeto e a execução.
• Cassação pelo art. 30-A, inelegibilidade, multa e devolução têm fundamentos diferentes. Não presuma multa de cem por cento por todo desvio.
• Apropriação CE 354-A e falsidade CE 350 exigem tipicidade e responsabilidade próprias. Notícia fundamentada ao MP não é instrumento de pressão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
