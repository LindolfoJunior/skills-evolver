---
name: "civel-acao-reivindicatoria"
description: "Auxilia ação fundada no domínio para restituição de bem individualizado injustamente possuído ou detido, conforme CC1228, com exame de prova dominial, defesas e efeitos patrimoniais. Use quando: Quando proprietário busca restituição contra quem não apresenta direito oponível que justifique a posse/detenção. Prova de domínio depende da forma de aquisição e do tipo de bem. Não escolher reivindicatória apenas porque a ofensa possessória tem mais de ano e dia."
---

# 100008 — Ação Reivindicatória (Cível)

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

Auxilia ação fundada no domínio para restituição de bem individualizado injustamente possuído ou detido, conforme CC1228, com exame de prova dominial, defesas e efeitos patrimoniais.

## Quando usar

Quando proprietário busca restituição contra quem não apresenta direito oponível que justifique a posse/detenção. Prova de domínio depende da forma de aquisição e do tipo de bem. Não escolher reivindicatória apenas porque a ofensa possessória tem mais de ano e dia.

## Prompt

Auxilie advogado na reivindicatória, a partir de {{fatos}}, {{bem}}, {{titulo}}, {{matricula}}, {{reu}}, {{justificativa_reu}}. Produzir análise objetiva, lacunas e peça revisável; não inventar fatos ou notificações.
1. PRESSUPOSTOS
CC1228:prova da propriedade, individualização precisa e posse/detenção injustificada em relação ao autor. Injustiça petitória não se limita aos vícios possessórios violência/clandestinidade/precariedade. Examinar contratos e direitos oponíveis antes de afirmar ocupação sem título.
2. DOMÍNIO
Imóvel adquirido por transmissão inter vivos:registro1245 e cadeia pertinente; mera escritura não substitui registro exigível. Sucessão, usucapião e outras aquisições têm regime próprio; não exigir registro como modo constitutivo universal nem para todo móvel. Certidão atualizada conforme necessidade/norma local, sem prazo federal universal de30 dias. Individualização/planta/medição e georreferenciamento quando legalmente exigíveis, não como condição indiferenciada para qualquer bem.
3. VIA/COMPETÊNCIA
Petição fundada no domínio não exige posse anterior do autor. Possessória de força velha permanece possível558 e pode admitir300; ano e dia não obriga reivindicatória. Respeitar557 na pendência possessória entre mesmas partes e exceção legal. Verificar foro47 para imóvel e competência material, sujeitos/cônjuges73, regras próprias para móvel. Se litígio coletivo imobiliário, observar565§5 e protocolos vigentes, sem remoção coletiva automática.
4. DEFESAS E TEMPO
Súmula237STF permite usucapião em defesa, não enuncia imprescritibilidade. Examinar aquisição consumada por terceiro, modalidade, posse e impedimentos; não prometer que ajuizamento desfaz usucapião já completada. Domínio não se perde pelo simples não uso, mas podem existir aquisição por terceiro e outras causas de perda; pedidos acessórios têm prazos próprios. Interrupção exige análise de202,I/1244CC e240CPC, ato apto, citação/diligência e retroação nas condições legais; não qualquer processo interrompe universalmente prazo aquisitivo.
5. FUNÇÃO SOCIAL/BENFEITORIAS
1228§4 exige extensa área, posse ininterrupta/boa-fé por mais de5 anos, considerável número de pessoas e obras/serviços social/economicamente relevantes;§5 justa indenização e pagamento para título dos possuidores. Não reduzir a mera ocupação coletiva nem presumir indeferimento. Benfeitorias1219–1222:boa-fé necessárias/úteis com retenção; má-fé apenas necessárias, sem retenção ou levantamento voluptuárias, demais regras conforme caso. Avaliar regime contratual e demais fatos aplicáveis.
6. FRUTOS/DANOS
1214–1218:boa-fé mantém frutos percebidos enquanto durar, com ressalvas dos pendentes/antecipados e despesas; má-fé responde desde sua constituição pelos frutos percebidos e que culposamente deixou de perceber, deduzidas despesas legais. Não fixar universalmente citação ou esbulho como início: demonstrar quando cessou boa-fé e regime aplicável. Deterioração tem critérios diferentes1217/1218; não indenização automática pela ocupação. Provar causalidade, valor e período, pedido genérico/liquidação apenas quando legalmente admissíveis.
7. PEÇA/PEDIDOS
Juízo e partes; aquisição/domínio/prova; bem delimitado; situação do réu; fundamentos e defesas relevantes; restituição do bem com cumprimento judicial adequado; tutela provisória apenas se300 demonstrado, com reversibilidade e garantias; frutos/danos apenas fundamentados; citação/contraditório; provas úteis; custos/honorários conforme regime; valor econômico justificado292. Revelia não significa confissão automática: presunção relativa e ressalvas345. Para imóvel, avaliar registro da citação de ação real167,I,21Lei6015; não citar167,II,12 para averbar automaticamente mera distribuição. Confirmar ato registral/título/citação antes de solicitá-lo.
8. ACOMPANHAMENTO
Revisar prova dominial e defesa, cumprimento judicial e eventual retenção, acordos e medidas registrais; não afirmar comunicação/registro efetuados nem orientar retomada privada. Preencher [VERIFICAR] no que faltar. Revisão por advogado antes do uso.

## Dicas

Não há obrigação universal de certidão emitida em30 dias. Ano e dia não define escolha entre domínio e posse. Registro da citação de ação real167,I,21 é distinto da distribuição. Frutos dependem da boa/má-fé e seu marco demonstrado; não aplicar automaticamente citação/esbulho a todos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
