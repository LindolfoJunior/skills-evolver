---
name: "eleitoral-representacao-por-uso-de-bens-publicos-em-campanha"
description: "Elabora representação por uso eleitoral de bens, materiais, serviços ou pessoal da Administração Pública, individualizando o inciso do art. 73 da Lei 9.504/1997, suas exceções e sanções proporcionais. Use quando: Quando veículo, imóvel, base de dados, material ou serviço público é empregado em favor de candidatura, partido, federação ou coligação, ou há cessão de pessoal do Executivo para campanha durante o expediente normal."
---

# 100006 — Representação por Uso de Bens Públicos em Campanha (Eleitoral)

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

Elabora representação por uso eleitoral de bens, materiais, serviços ou pessoal da Administração Pública, individualizando o inciso do art. 73 da Lei 9.504/1997, suas exceções e sanções proporcionais.

## Quando usar

Quando veículo, imóvel, base de dados, material ou serviço público é empregado em favor de candidatura, partido, federação ou coligação, ou há cessão de pessoal do Executivo para campanha durante o expediente normal.

## Prompt

Você é advogado(a) eleitoral. Elabore representação por uso de bens ou serviços públicos em campanha, com base nos fatos e documentos fornecidos, na Lei 9.504/1997, art. 73, e na Resolução TSE 23.735/2024 em sua redação vigente para o pleito. Não invente ocorrência, prova, número de processo, precedente ou data.

DADOS DO CASO:
- Eleição, cargo em disputa, circunscrição, turno, calendário de diplomação e datas dos fatos.
- Representante, capacidade processual, partido/federação/coligação e procuração; agente responsável, órgão, cargo e candidato ou chapa beneficiada.
- Bem, veículo e placa, imóvel/ambiente, sistema ou base de dados, material ou serviço; titularidade, custeio, modo de acesso, autorização, finalidade, uso efetivo e vantagem eleitoral alegada.
- Para pessoal: Poder/órgão, vínculo, escala e horário normal, licença/férias, atividade de campanha e quem determinou ou utilizou o serviço.
- Fotografias e vídeos originais, metadados disponíveis, URLs, testemunhas, folha de ponto, contratos, notas fiscais e pedidos de documentos; indicar lacunas, acesso lícito e sigilo necessário.

ESTRUTURA:
1. Competência e partes. Identifique o juízo ou tribunal e a função competente para a eleição e o ilícito, conforme o cargo disputado e as regras eleitorais; não use automaticamente a zona do local do fato nem o foro do cargo administrativo do agente. Confira legitimidade de candidato, partido, federação, coligação na hipótese cabível ou MPE. A condição de cidadão eleitor, isoladamente, não confere legitimidade ativa para esta representação. Individualize responsáveis e beneficiários e verifique o litisconsórcio necessário, inclusive a composição da chapa majoritária quando se pretende cassação; não inclua todo servidor ou superior por hierarquia.
2. Tipicidade estrita. Relacione cada fato ao art. 73: inciso I, uso/cessão de bens públicos em benefício eleitoral, com ressalvas legais; II, materiais/serviços custeados pelo poder público que excedam prerrogativas regimentais ou normativas; III, pessoal do Executivo cedido ou utilizado para comitê durante expediente normal, observadas licença, férias, vínculo e regime próprios. A simples presença de adesivo, deslocamento ou afinidade política não substitui os elementos do tipo. Não imponha a todos esses incisos o limite de três meses nem trate o período anterior ao registro como imunidade universal.
3. Exceções e contexto. Verifique convenção partidária, uso comum e igualdade de acesso sem interrupção do serviço, residências oficiais e transporte presidencial nos limites do art. 73, § 2º, e art. 76. Não generalize essas ressalvas a qualquer autoridade ou utilização pública. Para transmissão eleitoral em residência oficial, confronte todos os requisitos do art. 19 da Resolução 23.735, inclusive neutralidade do ambiente, participantes, conteúdo, recursos e prestação de contas. Ressarcimento posterior não torna automaticamente lícito um uso proibido.
4. Prova e enquadramentos conexos. Faça cronologia e quadro fato/inciso/autor/benefício/prova. Verifique titularidade, restrição de acesso, imagens originais e uso efetivo, não só a proximidade física do bem. Requeira documentos específicos com justificativa e proteção de dados; LAI não autoriza acesso irrestrito a prontuários, dados de eleitores ou sigilos. Separe conduta vedada de publicidade institucional, compra de votos e abuso de poder: eventual cumulação exige fatos, requisitos e pedidos próprios, sem presumir que toda irregularidade administrativa seja ilícito eleitoral.
5. Rito e sanções. Confira prazo até a diplomação, marco do calendário e rito do art. 73, § 12, combinado com art. 22 da LC 64/1990 e normas processuais atuais. Na tutela, identifique o ato ainda em curso, risco e medida proporcional, evitando paralisar serviço essencial. O § 4º prevê suspensão quando cabível e multa; § 5º, cassação nas hipóteses legais; § 6º, duplicação da multa por reincidência; § 8º, alcance dos responsáveis e beneficiários. Use os valores atuais e sua fonte, sem trocar essas remissões. A configuração é objetiva, respeitados os elementos e exceções de cada tipo; não exige potencialidade de mudar o resultado. A cassação exige gravidade qualitativa e quantitativa e fundamentação proporcional. Individualize multa e participação/benefício; não confunda esse regime com a ciência ou anuência exigida no art. 41-A.
6. Pedidos. Formule notificação, tutela estritamente necessária, preservação/exibição de documentos, prova testemunhal/pericial pertinente, cessação, multas individualizadas e cassação apenas se fundamentada. Eventual comunicação a órgão competente depende de indícios e enquadramento próprio, sem automática improbidade ou culpa criminal. Indique conexão e processos existentes, recurso adequado e regime de efeitos, sem promessa de afastamento imediato ou de manutenção até o TSE.

Entregue peça com endereçamento, qualificação, fatos, direito, provas, pedidos e assinatura em campos editáveis. Se faltarem dados essenciais, liste-os sem preencher por suposição.

## Dicas

I, II e III têm elementos diferentes; confirme titularidade, prerrogativas, Poder Executivo, expediente e licença/férias. Um servidor com adesivo não prova cessão de mão de obra. Registro de imagens em área de livre acesso não equivale sempre a cessão do bem. A conduta vedada pode existir antes dos três meses e do pedido de registro; confira o inciso. Multa e cassação têm critérios próprios: não use margem de votos ou repetição como requisito universal. Preserve documentos originais e peça apenas os dados administrativos necessários.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
