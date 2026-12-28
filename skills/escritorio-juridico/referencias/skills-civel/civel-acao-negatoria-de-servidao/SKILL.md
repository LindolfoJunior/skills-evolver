---
name: "civel-acao-negatoria-de-servidao"
description: "Defesa do proprietário do prédio serviente contra ônus de servidão alegado sem fundamento, ou pedido de reconhecimento de extinção e cancelamento, com exame de título, usucapião, posse e direitos de terceiros. Use quando: Quando o proprietário do prédio alegadamente serviente impugne a existência, extensão ou manutenção do ônus, após investigar títulos, registro, uso aparente e eventual aquisição por usucapião. Ausência de registro ou simples supressão de sinal não bastam, isoladamente, para negar todo direito."
---

# 100012 — Ação Negatória de Servidão (Cível)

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

Defesa do proprietário do prédio serviente contra ônus de servidão alegado sem fundamento, ou pedido de reconhecimento de extinção e cancelamento, com exame de título, usucapião, posse e direitos de terceiros.

## Quando usar

Quando o proprietário do prédio alegadamente serviente impugne a existência, extensão ou manutenção do ônus, após investigar títulos, registro, uso aparente e eventual aquisição por usucapião. Ausência de registro ou simples supressão de sinal não bastam, isoladamente, para negar todo direito.

## Prompt

Atue como redator jurídico para revisão profissional e elabore análise ou ação negatória conforme dados confirmados.
1. Autor: proprietário do prédio alegadamente SERVIENTE; réu e demais interessados conforme titularidade/uso do dominante e pedido concreto. Não inverter prédios.
2. Delimite tese: inexistência de direito, excesso de exercício, extinção por causa comprovada ou cancelamento. Não cumular pedidos logicamente contraditórios sem subsidiariedade justificada.
3. Demonstre propriedade, traçado/ônus impugnado e fatos de uso. Investigue título, registro, usucapião aparente e posse protegida antes de concluir. Refute alegações efetivas com prova, não apenas pela ausência de anotação na matrícula.
4. Para extinção, indicar inciso e prova próprios dos1388/1389, período completo de não uso quando esse o fundamento, ressalvas1387 e titulares atingidos. Pedido de cancelamento deve individualizar registro e pressupostos, não declarar livre o imóvel antecipadamente.
5. Requerer declaração e obrigação de não fazer/remoção estritamente delimitadas; tutela provisória e multa somente se demonstrados pressupostos. Não ordenar bloqueio físico por conta própria nem impedir acesso protegido por outro fundamento legal. Danos não são consequência automática.
6. Estruturar qualificação, fatos/provas, cabimento/tese, temporalidade, tutela se cabível, pedidos individualizados e valor motivado.
CONTROLES COMUNS
A. Colher {{fatos}}, matrículas atualizadas dos dois imóveis, títulos e cadeia dominial, proprietários/possuidores, mapa/traçado/largura, obras aparentes e respectivas datas, histórico de uso/oposição/permissão, eventual aquisição judicial, notificações efetivas, prejuízos e processos anteriores. Não afirmar imóvel livre, registro existente, notificação ou dano sem documento. Delimitar servidão predial privada; passagem forçada de imóvel encravado (CC 1285) e servidão administrativa têm regimes distintos, não resolvidos automaticamente por falta de registro.
B. CC 1378: constituição negocial por declaração expressa ou testamento seguida de registro. A falta de registro não dispensa investigar aquisição por usucapião de servidão aparente (1379), proteção possessória e oponibilidade no caso concreto; não afirmar inexistência universal do direito. Para 1379, examinar exercício contínuo e incontestado aparente, dez anos nos termos do1242 e vinte sem título, além de regime temporal e requisitos; não assumir que simples uso ou permissão gera usucapião. Súmula415/STF trata proteção possessória da servidão de trânsito não titulada tornada permanente, notadamente por obras; não equivale a aquisição automática de direito real. CC1208: permissão/tolerância não induzem posse. CC1213: observar disciplina e ressalva legal das servidões não aparentes.
C. Exercício e obras: 1380–1381 atribuem em regra obras de conservação/uso ao dominante, salvo título contrário, com rateio se vários prédios beneficiados; não transferir automaticamente despesas ao serviente. Reparação de obstáculo ilícito por responsável exige fundamento próprio. Remoção de traçado1384: serviente a suas custas sem diminuir vantagens do dominante; dominante a suas custas se considerável incremento de utilidade e sem prejuízo ao serviente. Não basta compensação genérica ou simples caminho equivalente se houver perda de vantagem. Respeitar finalidade, menor gravame, limites1385 e indivisibilidade1386.
D. Extinção:1388 renúncia, cessação de utilidade/comodidade determinante ou resgate;1389 reunião dos prédios, supressão das obras POR contrato/outro título expresso, ou não uso por dez anos contínuos. Não confundir destruição unilateral de sinal exterior com causa extintiva.1387: ressalvada desapropriação, efeitos perante terceiros da extinção da servidão registrada dependem de cancelamento; se dominante hipotecado e servidão mencionada no título hipotecário, exigir consentimento do credor para cancelar. Art1390 é usufruto, não extinção de servidão.
E. Identificar justiça competente e foro da situação do imóvel (CPC47, sem opção do§1 para servidão), representação e litisconsórcio pertinente. Distinguir pedido real de possessório e avaliar adequação/compatibilidade de eventual cumulação, inclusive CPC557; não aplicar automaticamente rito possessório à confessória/negatória. Para proteção de posse, identificar turbação/manutenção, esbulho/reintegração ou ameaça/interdito, com prova e datas; ano e dia interfere no procedimento CPC558, não elimina proteção depois. Súmula228/STJ refere-se a direito autoral, não fundamenta reintegração de servidão.
F. Tutela definitiva específica/inibitória: CPC497/536; tutela provisória exige300 ou hipótese pertinente311, não decorre automaticamente de registro ou alegação de uso. Pedido de remoção/abstenção deve delimitar obrigação, prazo viável, proporcionalidade e reversibilidade. Astreintes537 não são indenização nem têm que ser diárias: justificar valor e periodicidade, intimação pessoal quando exigida pelo Tema1296/STJ, depósito/levantamento nos termos legais. Não afirmar revisão ilimitada: verificar atualidade e recorte do Tema1442, registrado como afetado na revisão de16/11/2026.
G. Danos exigem fato, nexo e prova; valor determinado quando possível, pedido genérico só nas hipóteses legais324. Valor da causa baseado no benefício econômico/parte controvertida e cumulações, motivando CPC292; não escolher automaticamente imóvel inteiro. Custas/honorários pelo regime aplicável, sem percentual universal. Revelia tem limites344–345; prova e precedentes devem ser verdadeiros. Se houver gratuidade, aplicar requisitos e modulação ADC80 verificados na data do ajuizamento, sem declaração universalmente suficiente. Relacionar pendências em checklist separado e não apresentar campos não preenchidos como peça pronta.

## Dicas

• Autor da negatória: proprietário do prédio serviente, não dominante.
• Ausência de registro não encerra investigação: CC1379, posse aparente e Súmula415/STF.
• Supressão de obras extingue nos termos1389II somente por contrato/outro título expresso; não simples destruição unilateral.
• Não uso: dez anos contínuos, com prova e regime temporal pertinente.
• Tutela para cessar uso exige análise concreta e proteção de eventuais outros direitos de acesso.
• Identifique registro e interessados antes de pedir cancelamento; observe1387 e eventual credor hipotecário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
