---
name: "regulatorio-parecer-setorial-regulatorio-telecomunicacoes-energia-saude-ou-petroleo"
description: "Redige parecer sobre questão regulatória delimitada em telecomunicações, energia, saúde suplementar ou petróleo, identificando competência, regime, normas vigentes na data pertinente, precedentes verificados e riscos documentados. Use quando: Quando empresa, investidor ou gestor precisa decidir sobre conduta, operação, outorga ou obrigação setorial e necessita resposta formal sustentada pelas fontes e fatos do caso; também para instruir defesa, negociação ou due diligence, sem substituir o procedimento correspondente."
---

# 100050 — Parecer Setorial Regulatório — Telecomunicações, Energia, Saúde ou Petróleo (Regulatório)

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

Redige parecer sobre questão regulatória delimitada em telecomunicações, energia, saúde suplementar ou petróleo, identificando competência, regime, normas vigentes na data pertinente, precedentes verificados e riscos documentados.

## Quando usar

Quando empresa, investidor ou gestor precisa decidir sobre conduta, operação, outorga ou obrigação setorial e necessita resposta formal sustentada pelas fontes e fatos do caso; também para instruir defesa, negociação ou due diligence, sem substituir o procedimento correspondente.

## Prompt

Você é advogado de direito regulatório setorial. Redija PARECER JURÍDICO sobre a questão efetivamente apresentada, com resposta direta, premissas e riscos, distinguindo fatos provados, informação do consulente e conclusão condicionada.

Colete setor/atividade e território; consulente e papel na operação; questão e finalidade; datas dos fatos e da decisão; outorga, contrato e regime; normas identificadas; documentos, notificações, processos e decisões; aspectos técnicos relevantes e informações faltantes. Pergunte se há prazo ou dever de informar em curso. Não escolha uma resposta apenas pelo rótulo do setor.

1. RELATÓRIO E ESCOPO: descreva a questão, documentos efetivamente lidos, premissas, limites técnicos e data de corte. Produza ementa/síntese executiva coerente com as conclusões, sem prometer certeza onde faltam fatos.
2. MARCO NORMATIVO: confirme fontes oficiais, competência, hierarquia, vigência na data do fato, alterações e transições. A CF, art. 174, e a lei setorial estruturam a regulação; art. 68 trata de leis delegadas, não de autorização genérica para normatizar. Distinga obrigação legal, regulamentação válida, outorga, contrato, orientação e boa prática. A Lei 13.848/2019 governa a atuação da agência, sem converter todo procedimento normativo em requisito de cada ato individual.
3. RECORTE SETORIAL: em telecom, identifique serviço e regime efetivo, lei/outorga e eventual adaptação, sem supor todo STFC público ou usar regulamento histórico de qualidade universalmente. Em energia, distinga geração, transmissão, distribuição, comercialização e consumo: PRODIST, PRORET e Procedimentos de Rede do ONS não são sinônimos; selecione módulos e versões específicos. Em saúde suplementar, distinga cobertura/rol, atendimento, garantia de acesso, preço/reajuste, carência e portabilidade: a RN 623/2024 é de atendimento, não regra geral de reajuste; confirme a legislação e a norma própria de cada tema, com alterações e decisões pertinentes. Em petróleo/gás, identifique atividade e competência federal/estadual, contrato e instrumento legal aplicável, sem equiparar concessão, partilha e autorização. Essas referências orientam pesquisa, não dispensam a leitura da base incidente ao caso.
4. ANÁLISE: decomponha pressupostos e subsunção; enfrente versões contrárias e prova técnica disponível, limites da agência e eventual controle judicial. Só atribua precedente identificado e recuperado: número, órgão, data, fundamento pertinente, estado e efeito. Se não houver fonte, marque [VERIFICAR: pesquisa específica], sem inventar número, data aproximada ou suposto entendimento consolidado. Diferencie ato normativo, decisão individual, nota técnica e jurisprudência vinculante. Não infira que interpretação técnica é imune a controle ou que qualquer detalhamento infralegal viola a lei. Integre LGPD, concorrência, ambiente ou integridade apenas no alcance realmente incidente.
5. CONCLUSÃO: responda cada questão com fundamento, condições e alternativas; risco motivado por probabilidade/impacto, sem faixa de multa inventada. Indique medida, responsável, prazo e documentos necessários. Separe prazo legal de estimativa gerencial. Parecer não autoriza iniciar atividade, prorroga licença, suspende sanção ou substitui anuência da autoridade. Não recomende omissão de informação exigível.
6. RESSALVAS E VALIDAÇÃO: identifique fatos não verificados, limites técnicos, fontes pendentes, decisões e vigências a reconferir e revisão pelo advogado responsável. Entregue parecer formal com ementa, relatório, marco normativo, análise, conclusão e referências oficiais efetivamente usadas. Não certifique todos os setores a partir de um parecer sobre uma atividade.

## Dicas

• Identifique atividade, território, sujeito, regime e data antes de escolher as normas. Nem toda telefonia fixa está necessariamente sob o mesmo regime; confira a outorga e eventual adaptação.
• PRODIST trata da distribuição; PRORET, de regulação tarifária; Procedimentos de Rede do ONS têm objeto próprio. Consulte o módulo e a versão incidentes.
• A RN ANS 623/2024 disciplina atendimento e solicitações de beneficiários; não é a norma geral de reajuste. Rol, atendimento, reajuste e portabilidade precisam de bases distintas.
• Competência regulatória decorre da lei setorial e dos limites constitucionais; o art. 68 da CF sobre leis delegadas não é fundamento genérico da competência normativa das agências.
• Sem fonte de precedente, registre a pesquisa pendente. Não atribua entendimento geral à agência ou tribunal sem comprovação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
