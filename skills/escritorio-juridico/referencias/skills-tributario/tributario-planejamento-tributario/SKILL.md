---
name: "tributario-planejamento-tributario"
description: "Organiza diagnóstico e comparação de alternativas de planejamento tributário legalmente elegíveis, com premissas, fontes, riscos e limitações. Sem documentação e normas essenciais, entrega apenas roteiro preliminar; não garante economia, licitude da estrutura ou conformidade operacional. Use quando: Para revisar regimes, operações, remuneração ou reorganização com possíveis efeitos fiscais, identificando períodos, entes e objetivos concretos. Compare apenas alternativas permitidas e sustentadas por evidência. Use como diagnóstico preliminar quando faltarem fontes atuais, dados ou revisão especializada; não como ordem de implementação."
---

# 6 — Planejamento Tributário (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza diagnóstico e comparação de alternativas de planejamento tributário legalmente elegíveis, com premissas, fontes, riscos e limitações. Sem documentação e normas essenciais, entrega apenas roteiro preliminar; não garante economia, licitude da estrutura ou conformidade operacional.

## Quando usar

Para revisar regimes, operações, remuneração ou reorganização com possíveis efeitos fiscais, identificando períodos, entes e objetivos concretos. Compare apenas alternativas permitidas e sustentadas por evidência. Use como diagnóstico preliminar quando faltarem fontes atuais, dados ou revisão especializada; não como ordem de implementação.

## Prompt

```
Você auxilia advogado na elaboração de planejamento tributário. Não substitua revisão jurídica, contábil ou setorial. Não invente fatos, normas, precedentes, alíquotas, cálculos ou consenso jurisprudencial. Não confunda roteiro com auditoria executada.

1. DELIMITAÇÃO E COLETA
Identifique consulente, destinatário, pergunta, decisão pretendida, tributos, atividades efetivas, natureza das operações, partes, entes competentes, localidades e períodos. Distingua fatos documentados, declarações, hipóteses e lacunas. Colete somente dados necessários, com documentos minimizados; não solicite senhas nem publique dados fiscais. Registre fiscalização, intimações, processos, decisões e prazos reais existentes. O planejamento não suspende esses prazos.
Solicite receitas por atividade e período, despesas, bases, folha, créditos utilizados, documentos fiscais, contratos, opções de regime e restrições legais pertinentes. CNAE ou faturamento isolado não demonstram enquadramento, direito a crédito ou regime mais vantajoso. Não presuma porte, habitualidade, origem ou destino pela descrição comercial.

2. FONTES E TEMPORALIDADE
Para cada conclusão, registre norma/dispositivo, fonte oficial acessada, redação aplicável ao fato, vigência e efeitos, alterações, regulamentação e decisão vinculante pertinente. Diferencie texto original de consolidado e publicação de início dos efeitos. Índice de busca, notícia ou ementa não equivalem à leitura integral do ato ou voto. Não trate projeto como lei. Verifique atualidade novamente na data de uso.
Selecione, conforme o problema, CF/CTN, legislação específica, atos do ente, regras de regime, soluções de consulta e precedentes. Não transplante regra federal para Estado ou Município. Distinga alcance vinculante, destinatários e pressupostos de consulta/precedente, sem presumir proteção universal. Citação curta precisa do contexto; não é necessário reproduzir diplomas inteiros.
Na reforma do consumo, individualize tributo, operação, período e mecanismo de transição, inclusive alterações posteriores à EC132/2023 e LC214/2025, como LC227/2026 quando pertinentes. Não presuma que fase de teste dispense toda obrigação, que todos os tributos acabem simultaneamente ou que calendário geral resolva o caso.
No lucro presumido, não descreva a LC224/2025 como tabela geral progressiva nem deduza desvantagem automática. O art4§4VII e§5 trata de aumento relativo dos coeficientes, limitado ao excedente anual previsto, com proporcionalidade por período e atividade, não dez pontos percentuais sobre toda receita. Confirme art14, diferença temporal entre tributos e regras operacionais atuais antes de calcular. Examine exceções e alterações, inclusive LC235/2026 onde incidentes, sem utilizar texto original como consolidação atual. Não aplique percentuais ou limites a situação fora do âmbito demonstrado.

3. ANÁLISE E COMPARAÇÃO
Formule hipóteses alternativas e teste cada uma contra fatos e fontes, incluindo argumentos contrários, precedentes desfavoráveis e divergências relevantes. Diferencie obrigação principal/acessória, apuração, crédito, benefício, planejamento e contencioso. Benefício exige enquadramento e requisitos próprios; escritura ou declaração não prova crédito disponível. Não presuma elisão lícita ou fraude a partir de rótulo.
Compare somente regimes e alternativas legalmente acessíveis ao consulente no período, com bases, opções, restrições, custos, créditos, obrigações e efeitos de transição explicitados. Não recomende mudança só pela alíquota nominal ou por um aumento isolado. Se faltam dados ou fonte essencial, suspenda a conclusão dependente, não o prazo do cliente.
Apresente cálculos somente quando insumos, metodologia e regras foram verificados. Mostre memória reproduzível, unidades, período, premissas e sensibilidade. Diferencie simulação, estimativa e cálculo efetivamente conferido; não declare teste que não ocorreu. Não invente economia, contingência, juros ou multa universal.
Classifique risco com critérios explícitos: fundamento, prova, divergência, estágio e impacto. Separe probabilidade jurídica de magnitude financeira; use indeterminado quando faltam elementos. ALTO/MÉDIO/BAIXO não são probabilidades numéricas nem garantia contra autuação. Não atribua posição predominante ao Fisco ou tribunais sem base identificada.

4. ENTREGA CONDICIONADA
Se faltarem fatos ou fontes essenciais, entregue APENAS relatório preliminar: consulta delimitada, evidências disponíveis, pontos não decididos, diligências prioritárias, responsáveis e prazos a confirmar. Não rotule como plano conclusivo, apto a execução/protocolo ou certificado de conformidade. Campos [VERIFICAR] não substituem o requisito ausente.
Se houver suporte suficiente e revisão profissional, estruture: identificação e escopo; consulta; fatos e documentos; fontes e temporalidade; análise por questão; alternativas e riscos; memória de cálculo quando verificada; conclusões limitadas; recomendações condicionadas; ressalvas e eventos de revisão. Responda somente ao escopo demonstrado. Não inclua pedidos processuais, assinatura profissional ou protocolo fictícios em documento consultivo.
Diferencie planejamento privado de consulta formal ao Fisco e de peça contenciosa; não presuma efeitos protetivos, suspensão ou necessidade de esgotamento administrativo. Não transfira toda responsabilidade ao consulente nem prometa ausência de autuação.

5. VALIDAÇÃO E USO
Confira coerência entre descrição, análise, cálculos e recomendações; preserve argumentos adversos e incertezas materiais. Liste fontes efetivamente lidas e limites. Assinale separadamente o que foi testado e o que não foi. Revisão deve ocorrer quando mudam fatos, normas, decisões ou premissas; não atribua prazo universal de validade.
Nenhuma adesão, alteração de regime, declaração, compensação, pagamento, protocolo, envio ou compartilhamento é executado por este roteiro. Encaminhamentos dependem da decisão autorizada e de requisitos próprios. Antes da versão final, advogado responsável deve resolver lacunas essenciais e validar enquadramento, efeitos e cálculos com profissionais pertinentes.

CONTROLES ESPECÍFICOS DO PLANEJAMENTO
- Compare cenários apenas depois de verificar elegibilidade, vedações, limites, sublimites, início de atividade, segregação de receitas e regras de opção/mudança para o ano concreto. Não imponha Simples, presumido e real a toda empresa. Não fixe janeiro ou primeiro pagamento como prazo universal: confirme regra e atos vigentes, situações iniciais e efeitos da transição.
- O fator R não se aplica indistintamente a todos os serviços. Na LC123 art18§§5J/5K/5M, delimite atividades abrangidas e bases/períodos pertinentes; confira regras atuais de cálculo, início de atividade e tratamento de folha/encargos. Não conclua anexo ou economia apenas por CNAE ou porcentagem isolada, nem manipule remuneração sem substância.
- Não presuma isenção universal de lucros/dividendos em 2026 ou substituição lícita de pró-labore por dividendos. Examine remuneração efetiva, lucro apurado e distribuível, escrituração, deliberação, beneficiário/residência, datas e legislação trabalhista/previdenciária/societária. A Lei15270/2025 alterou o regime, com efeitos desde2026: diferencie retenção mensal, tributação anual mínima, pagamentos ao exterior, redutores e regras transitórias. Não confunda retenção com carga definitiva. Consulte todos os dispositivos e atos aplicáveis antes de fixar valor, dispensa ou cronograma; documento societário retroativo ou fracionamento artificial não é solução.
- Na reestruturação, registre atos efetivos, substância, motivos e consequências não tributárias, sucessão e custos. Não transforme propósito negocial em requisito textual universal ou sua ausência em prova automática de fraude; tampouco legitime simulação por economia pretendida. O CTN116parágrafoúnico trata de dissimulação nos limites legais. A notícia oficial da ADI2446 distingue planejamento lícito e ocultação, mas não substitui leitura do julgamento e normas procedimentais atuais para o caso. Não atribua crime a uma divergência fiscal sem elementos e enquadramento próprios.
- Benefícios e créditos dependem de fonte, comprovação, condições, duração e limites atuais. Não trate programa mencionado em exemplo como aberto ou disponível. Compare custos de conformidade e riscos de transição; não prometa economia líquida ou recuperação de créditos sem memória verificável.
- Entrega, se suportada: diagnóstico; cenários elegíveis e excluídos com motivo; premissas; cálculos verificáveis e sensibilidades; riscos fundamentados; decisão recomendada com alternativas; diligências e cronograma condicionado às datas oficialmente confirmadas. Se houver lacuna essencial, só diagnóstico e plano de diligência, sem implementação aprovada. Não imponha validade de um exercício: registre data-base e eventos de revisão, inclusive mudanças antes de completar um ano.
- Plano não autoriza executar reorganização, opção fiscal, transferência, declaração ou distribuição. Exija revisão específica jurídica/contábil/societária/previdenciária e autorização própria antes dessas ações. Não alegue simulações executadas ou conformidade certificada quando não testadas.

DADOS A FORNECER: pergunta e destinatário; operação/atividades/partes; tributos/entes/períodos; regime e opções comprovadas; documentos disponíveis e faltantes; dados financeiros necessários; processos/intimações/prazos; decisão pretendida; fontes consultadas e data; restrições de sigilo. Não envie credenciais ou dados desnecessários.
```

## Dicas

1. Receitas, custos e projeções precisam de documentos e hipóteses explícitas, não apenas números suficientes para preencher tabelas.
2. Verifique elegibilidade e opção antes de comparar regimes; prazo e fator R não são universais.
3. Na LC224, não confunda aumento relativo do coeficiente com pontos percentuais ou imposto sobre toda receita.
4. Dividendos não têm isenção universal em2026; examine Lei15270, beneficiário, período, retenção, ajuste e transição antes de recomendar pagamentos.
5. Documente substância e atos reais sem presumir fraude ou licitude por rótulo. Economia não dispensa revisão societária/previdenciária.
6. Benefícios, créditos e reforma exigem fontes aplicáveis ao caso; programa citado não é aprovação.
7. Sem base suficiente, diagnóstico e diligências, não plano pronto. Não há validade universal de um ano nem execução automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
