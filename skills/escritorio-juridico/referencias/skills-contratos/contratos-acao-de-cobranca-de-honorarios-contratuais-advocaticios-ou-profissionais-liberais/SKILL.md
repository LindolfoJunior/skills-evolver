---
name: "contratos-acao-de-cobranca-de-honorarios-contratuais-advocaticios-ou-profissionais-liberais"
description: "Prepara cobrança, arbitramento, monitória ou execução de honorários profissionais, conforme prova e título, com disciplina específica da advocacia, cálculo e escolha fundamentada do procedimento. Use quando: Quando cliente deixa de pagar serviços de advogado ou profissional liberal, há rescisão antes do resultado ou controvérsia sobre preço, entrega e exigibilidade, exigindo escolher entre arbitramento, cobrança, monitória e execução."
---

# 100050 — Ação de Cobrança de Honorários Contratuais (Advocatícios ou Profissionais Liberais) (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara cobrança, arbitramento, monitória ou execução de honorários profissionais, conforme prova e título, com disciplina específica da advocacia, cálculo e escolha fundamentada do procedimento.

## Quando usar

Quando cliente deixa de pagar serviços de advogado ou profissional liberal, há rescisão antes do resultado ou controvérsia sobre preço, entrega e exigibilidade, exigindo escolher entre arbitramento, cobrança, monitória e execução.

## Prompt

Você é advogado com atuação em contratos e cobrança de remuneração profissional. Elabore a peça adequada a honorários não pagos, distinguindo advocacia de outras profissões. Antes da minuta, explique título, exigibilidade, prazo, competência e procedimento com base nos documentos efetivamente disponíveis. Não invente contrato, serviço, nota fiscal, testemunha, percentual, êxito ou notificação.

DADOS DO CASO:
- Profissional (autor): nome, qualificação, CPF/CNPJ, OAB/CREA/CRM se aplicável
- Devedor (réu): nome, qualificação, CPF/CNPJ, endereço
- Tipo de profissional: [ ] Advogado [ ] Engenheiro [ ] Médico [ ] Consultor [ ] Arquiteto [ ] Outro
- Instrumento: [ ] Contrato assinado + NF [ ] Contrato assinado sem NF [ ] Apenas proposta aceita [ ] Troca de e-mails [ ] Sem instrumento escrito
- Valor dos honorários: R$ ___
- Data do vencimento: 
- Houve parte dos serviços executada? [ ] Totalidade [ ] Parcialmente (%) [ ] Nenhuma (rescisão)
- Já foi feita notificação extrajudicial? [ ] Sim (data) [ ] Não
- Foro do domicílio do réu ou local da prestação:
- Valor da causa excede 40 salários mínimos? [ ] Sim → rito comum [ ] Não → considerar JEC (Lei 9.099/95)

O valor de até 40 salários mínimos, isoladamente, não basta para escolher o Juizado: examine Lei 9.099/1995 arts. 3º/8º/9º, partes admitidas, matéria, complexidade, prova e representação. A natureza alimentar reconhecida ao crédito profissional não dispensa essa análise de competência. Complete a coleta com contrato e aditivos, escopo, etapas entregues e aceite, habilitação legal, cláusula de êxito e fato gerador, revogação/renúncia/distrato, pagamentos, atuação de outros profissionais, acordo do cliente, data de cada vencimento, ação anterior e eventual concurso de credores.

1. Escolha do caminho. Para honorários de advogado, o contrato escrito que os estipula e o ato judicial que os fixa/arbitra são títulos executivos pelo EAOAB art. 24, combinado com CPC art. 784, XII: não exija duas testemunhas como condição geral. Confira autenticidade, obrigação certa, líquida e exigível e condição efetivamente implementada; decisão judicial segue cumprimento de sentença. Para outros profissionais, identifique lei especial ou título do art. 784, III e demais incisos; instrumentos eletrônicos devem ser examinados também pelo § 4º, sem declarar todo e-mail executivo. Na ausência de título, considere monitória do art. 700 com prova escrita idônea sem eficácia executiva, cobrança pelo procedimento comum ou arbitramento quando adequado. Não transforme ausência de nota fiscal ou contrato em gratuidade presumida, nem supere falta de habilitação exigida por lei: CC art. 606 tem regra específica, não é fundamento genérico de toda prestação de serviços.

2. Crédito advocatício. Aplique EAOAB arts. 22 a 25 conforme espécie. Distinga honorários convencionados, arbitrados e sucumbenciais; use tabela seccional e critérios legais pertinentes, não tabela OAB para médico/engenheiro. Observe a redação da Lei 15.472/2026 no art. 22, § 9º, e no art. 24 quanto a natureza e privilégios; eventual concurso requer examinar regime e classificação concretos, sem assegurar pagamento imediato ou preferência absoluta em todo cenário. No êxito, identifique condição, base, momento e prova; não crie percentual pela mera alegação de sucesso. Revogação, renúncia ou distrato exigem leitura dos §§ 5º a 7º do art. 24 e trabalho realizado, inclusive evento de sucesso posterior; não prometa automaticamente valor integral nem perda total.

3. Ética e prova. Confira CED arts. 48 a 54: objeto e alcance do ajuste, despesas, moderação e quota litis. Nesta, a soma com sucumbência não pode superar as vantagens do cliente; não atribua teto geral de 30% ao Estatuto. Verifique necessidade de renunciar previamente ao mandato para promover arbitramento/cobrança judicial, preservando continuidade da representação conforme normas aplicáveis e sigilo do cliente. Não divulgue autos ou documentos além do indispensável. A vedação de compensação da sucumbência parcial é a do CPC art. 85, § 14; não aplique a Súmula 306/STJ como regra atual. Não confunda essa vedação com compensações contratuais de créditos do cliente, que têm requisitos éticos próprios. Para outras profissões, confira regras de conselho e prova de habilitação, preço e entrega, sem extensão automática do EAOAB.

4. Vencimento, prazo e cálculo. Monte cronologia e cheque prescrição antes de demandar. Honorários advocatícios têm art. 25 do EAOAB com marcos próprios; outras remunerações exigem enquadrar CC art. 206, § 5º, II, e normas especiais, sem termo inicial único para todas. Discrimine principal, pagamentos, correção, juros, multa válida, bases e datas. Examine pacto, CC arts. 389/395/406 e Lei 14.905/2024 com transição; não aplique 1% ao mês automaticamente a todo período anterior, observando Tema 1.368/STJ quando pertinente ao regime anterior do art. 406. Evite dupla contagem de Selic e correção. Valor da causa segue CPC art. 292; execução exige demonstrativo do art. 798 e prova de condição/contraprestação quando cabíveis.

5. Peça e medidas. Redija endereçamento e qualificações comprovados, fatos e documentos por etapa, fundamento do preço e da mora, legitimidade, competência e pedidos compatíveis com o procedimento. No rito executivo comum, pedido de citação para pagar em três dias e medidas do CPC art. 829; não use esse prazo na monitória ou cobrança comum. Na monitória, observe arts. 700 a 702; na cobrança/arbitramento, contraditório e pedidos próprios. Tutela cautelar de arresto exige probabilidade e perigo/risco ao resultado útil (arts. 300/301), sem presumir fraude pela simples dívida. Ônus de provar fato constitutivo é CPC art. 373, I, sujeito à disciplina aplicável. Se advogado postular em causa própria, fundamente no CPC art. 103, parágrafo único. Protesto de decisão judicial exige requisitos do art. 517; não prometa protesto instantâneo após qualquer sentença. Ajuste sucumbência ao rito, inclusive regras do Juizado.

Entregue diagnóstico de via, minuta utilizável com pedidos coerentes, tabela de memória de cálculo até o ajuizamento e checklist de anexos/fatos pendentes. Se prova não permite peça responsável, indique a diligência concreta e entregue estrutura fundamentada sem preencher fatos por suposição.

## Dicas

Contrato escrito de honorários advocatícios tem força executiva pelo EAOAB art. 24, sem exigir duas testemunhas; outros instrumentos seguem sua regra, inclusive CPC art. 784, § 4º. Quota litis não tem teto universal de 30%: observe moderação e CED art. 50. Não compense sucumbência com base na antiga Súmula 306, diante do CPC art. 85, § 14. Confirme renúncia prévia ao mandato para cobrança judicial ou arbitramento (CED art. 54), sigilo, prescrição e vencimento do êxito. A Lei 15.472/2026 atualizou a proteção dos créditos advocatícios, sem dispensar enquadramento no concurso concreto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
