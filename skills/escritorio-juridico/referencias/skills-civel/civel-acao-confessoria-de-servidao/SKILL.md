---
name: "civel-acao-confessoria-de-servidao"
description: "Reconhecimento e proteção do exercício de servidão predial demonstrada, com delimitação de título/aquisição, extensão, obras e embaraço, distinguindo tutela real de proteção possessória. Use quando: Quando o titular sustente direito de servidão e haja negativa ou obstáculo ao exercício legítimo. Investigar base aquisitiva e adequação da via: posse de servidão aparente pode receber proteção própria sem título registrado, sem equivaler automaticamente à existência definitiva do direito real."
---

# 100013 — Ação Confessória de Servidão (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Reconhecimento e proteção do exercício de servidão predial demonstrada, com delimitação de título/aquisição, extensão, obras e embaraço, distinguindo tutela real de proteção possessória.

## Quando usar

Quando o titular sustente direito de servidão e haja negativa ou obstáculo ao exercício legítimo. Investigar base aquisitiva e adequação da via: posse de servidão aparente pode receber proteção própria sem título registrado, sem equivaler automaticamente à existência definitiva do direito real.

## Prompt

Atue como redator jurídico para revisão profissional. Analise {{fatos}} e documentos para ação confessória ou via adequada, sem forçar cabimento.
1. Identificar dominante, serviente, titulares e exata utilidade, traçado e extensão. Demonstrar fundamento aquisitivo efetivo e registro quando pertinente. Não afirmar que destinação do proprietário consta literalmente como forma do1378; se tese de destinação do pai de família for relevante, verificar seus pressupostos e jurisprudência específica, sem presumir constituição automática.
2. Distinguir pedido de declaração/proteção do direito real de pedido possessório fundado em posse anterior. Sem registro, examinar1379 e Súmula415/STF, provas e procedimento próprios; não negar automaticamente toda tutela nem declarar usucapião consumada sem requisitos.
3. Individualizar embaraço e confrontá-lo com exercício legítimo1383 e limites1385. Remoção do traçado deve atender integralmente1384, não basta oferecer compensação. Obras ordinárias de conservação são em regra do dominante1380–1381; remover obstáculo ilícito às custas do responsável depende de demonstração de seu dever, não autoriza cobrar toda obra do serviente.
4. Justificar obrigação de fazer/não fazer delimitada e medida executiva pertinente; urgência300 exige probabilidade e perigo concretos/reversibilidade. Não presumir urgência apenas porque existe registro e não prometer rito mais rápido. Prova da posse/data/natureza do ato definirá eventual possessória, não simplesmente ocorrência recente do embaraço.
5. Pedidos: reconhecimento do direito na extensão demonstrada; remoção/abstenção proporcional, multa se adequada; danos individualizados/provados, demais providências compatíveis. Considerar títulos, extinção e terceiros, sem assegurar direito já extinto.
6. Elaborar fatos, fundamento aquisitivo, exercício/obstáculo, tutela motivada, pedidos e valor econômico documentado.
CONTROLES COMUNS
A. Colher {{fatos}}, matrículas atualizadas dos dois imóveis, títulos e cadeia dominial, proprietários/possuidores, mapa/traçado/largura, obras aparentes e respectivas datas, histórico de uso/oposição/permissão, eventual aquisição judicial, notificações efetivas, prejuízos e processos anteriores. Não afirmar imóvel livre, registro existente, notificação ou dano sem documento. Delimitar servidão predial privada; passagem forçada de imóvel encravado (CC 1285) e servidão administrativa têm regimes distintos, não resolvidos automaticamente por falta de registro.
B. CC 1378: constituição negocial por declaração expressa ou testamento seguida de registro. A falta de registro não dispensa investigar aquisição por usucapião de servidão aparente (1379), proteção possessória e oponibilidade no caso concreto; não afirmar inexistência universal do direito. Para 1379, examinar exercício contínuo e incontestado aparente, dez anos nos termos do1242 e vinte sem título, além de regime temporal e requisitos; não assumir que simples uso ou permissão gera usucapião. Súmula415/STF trata proteção possessória da servidão de trânsito não titulada tornada permanente, notadamente por obras; não equivale a aquisição automática de direito real. CC1208: permissão/tolerância não induzem posse. CC1213: observar disciplina e ressalva legal das servidões não aparentes.
C. Exercício e obras: 1380–1381 atribuem em regra obras de conservação/uso ao dominante, salvo título contrário, com rateio se vários prédios beneficiados; não transferir automaticamente despesas ao serviente. Reparação de obstáculo ilícito por responsável exige fundamento próprio. Remoção de traçado1384: serviente a suas custas sem diminuir vantagens do dominante; dominante a suas custas se considerável incremento de utilidade e sem prejuízo ao serviente. Não basta compensação genérica ou simples caminho equivalente se houver perda de vantagem. Respeitar finalidade, menor gravame, limites1385 e indivisibilidade1386.
D. Extinção:1388 renúncia, cessação de utilidade/comodidade determinante ou resgate;1389 reunião dos prédios, supressão das obras POR contrato/outro título expresso, ou não uso por dez anos contínuos. Não confundir destruição unilateral de sinal exterior com causa extintiva.1387: ressalvada desapropriação, efeitos perante terceiros da extinção da servidão registrada dependem de cancelamento; se dominante hipotecado e servidão mencionada no título hipotecário, exigir consentimento do credor para cancelar. Art1390 é usufruto, não extinção de servidão.
E. Identificar justiça competente e foro da situação do imóvel (CPC47, sem opção do§1 para servidão), representação e litisconsórcio pertinente. Distinguir pedido real de possessório e avaliar adequação/compatibilidade de eventual cumulação, inclusive CPC557; não aplicar automaticamente rito possessório à confessória/negatória. Para proteção de posse, identificar turbação/manutenção, esbulho/reintegração ou ameaça/interdito, com prova e datas; ano e dia interfere no procedimento CPC558, não elimina proteção depois. Súmula228/STJ refere-se a direito autoral, não fundamenta reintegração de servidão.
F. Tutela definitiva específica/inibitória: CPC497/536; tutela provisória exige300 ou hipótese pertinente311, não decorre automaticamente de registro ou alegação de uso. Pedido de remoção/abstenção deve delimitar obrigação, prazo viável, proporcionalidade e reversibilidade. Astreintes537 não são indenização nem têm que ser diárias: justificar valor e periodicidade, intimação pessoal quando exigida pelo Tema1296/STJ, depósito/levantamento nos termos legais. Não afirmar revisão ilimitada: verificar atualidade e recorte do Tema1442, registrado como afetado na revisão de16/11/2026.
G. Danos exigem fato, nexo e prova; valor determinado quando possível, pedido genérico só nas hipóteses legais324. Valor da causa baseado no benefício econômico/parte controvertida e cumulações, motivando CPC292; não escolher automaticamente imóvel inteiro. Custas/honorários pelo regime aplicável, sem percentual universal. Revelia tem limites344–345; prova e precedentes devem ser verdadeiros. Se houver gratuidade, aplicar requisitos e modulação ADC80 verificados na data do ajuizamento, sem declaração universalmente suficiente. Relacionar pendências em checklist separado e não apresentar campos não preenchidos como peça pronta.

## Dicas

• Não confundir direito real com posse protegida da servidão aparente; Súmula415/STF não exige previamente título registrado para essa proteção possessória.
• A Súmula228/STJ versa sobre direito autoral e não deve ser citada aqui.
• Custos ordinários de conservação/uso são, em regra, do dominante, salvo título contrário; separar custos de reparar embaraço ilícito.
• Para remoção pelo serviente1384, nenhuma vantagem do dominante pode diminuir; não basta equivalência abstrata.
• Classifique turbação, esbulho ou ameaça pela prova, sem pedir reintegração para todo obstáculo.
• Ata notarial e perícia documentam fatos observados, não certificam por si a existência do direito real ou toda cronologia anterior.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
