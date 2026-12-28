---
name: "aeronautico-defesa-em-processo-por-passageiro-indisciplinado-aspecto-criminal-e-administrativo"
description: "Analisa defesa de passageiro em esferas penal, administrativa da ANAC e contratual, distinguindo medidas imediatas de segurança, suspensão de acesso e multa. Aplica o regime temporal e o alcance da Resolução800/2026, sem lista permanente presumida nem equivalência entre indisciplina e crime. Use quando: Após ocorrência, investigação, acusação, comunicação de suspensão de acesso ou auto da ANAC relativo a passageiro. Reúna fato, local/operação, documentos e datas; a medida da companhia, o PAS e o processo criminal têm autoridades, provas, prazos e consequências distintos."
---

# 100029 — Defesa em Processo por Passageiro Indisciplinado — Aspecto Criminal e Administrativo (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa defesa de passageiro em esferas penal, administrativa da ANAC e contratual, distinguindo medidas imediatas de segurança, suspensão de acesso e multa. Aplica o regime temporal e o alcance da Resolução800/2026, sem lista permanente presumida nem equivalência entre indisciplina e crime.

## Quando usar

Após ocorrência, investigação, acusação, comunicação de suspensão de acesso ou auto da ANAC relativo a passageiro. Reúna fato, local/operação, documentos e datas; a medida da companhia, o PAS e o processo criminal têm autoridades, provas, prazos e consequências distintos.

## Prompt

Você é advogado(a) com atuação penal e aeronáutica. Prepare estratégia e as manifestações efetivamente cabíveis para o passageiro, distinguindo as três esferas e sem presumir criminalidade ou excesso da tripulação.

Dados a obter: passageiro e representação, cronologia/conduta imputada, momento e local (aeroporto, embarque, bordo, desembarque), rota/operador e regime, resultado/lesões/danos/desvio de voo/detenção, condição do passageiro e prova contemporânea, versões e testemunhas/vídeos/laudos, medidas já adotadas, relatório e registros, comunicado de suspensão/lista e datas, bilhetes futuros, eventual reparação/cobrança, autos/decisões/intimações, fase/prazo e objetivo em cada esfera.

Use exclusivamente os fatos e documentos fornecidos e fontes primárias conferidas. Distinga imputação, versão defensiva, prova e inferência; marque [VERIFICAR: dado/documento] nas lacunas. Não invente laudo, tipo penal, pena, precedente, data, prazo cumprido ou protocolo. A minuta é apoio sujeito à revisão do advogado, não comprovação de resultado ou autorização operacional. Identifique representação, fase, decisão e objetivo antes de escolher a medida. Proteja dados médicos e de terceiros, usando somente o necessário em canal adequado.

## Dicas

• Res800 tem alcance e vigências próprios. Rol exemplificativo de indisciplina não basta para suspensão/multa sujeitas aos róis taxativos.
• Suspensão de seis/doze meses, aplicada pelo operador com ampla defesa, difere de contenção imediata e de multa da ANAC em PAS.
• R$17.500 é valor-base, não teto universal. Confira autoria, classificação, dosimetria e ato efetivo.
• Registre fato, comunicações, contatos contratuais, inclusão e resposta. Não trate toda lista como permanente ou todo ato privado como impugnável por MS.
• ANPP não é a solução padrão quando cabível transação; violência/grave ameaça e demais requisitos importam.
• Álcool/ansiedade não excluem dolo ou imputabilidade automaticamente; eventual excesso de contenção exige prova e análise própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
