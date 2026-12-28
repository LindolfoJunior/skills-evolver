---
name: "previdenciario-parecer-previdenciario-analise-de-direitos-e-tempo"
description: "Estrutura diagnóstico previdenciário e comparação condicionada de cenários, separando tempo, carência, qualidade de segurado e prova. Não certifica aposentadoria, RMI ou data ótima sem normas atuais e cálculo reproduzível auditado. Use quando: Para organizar histórico contributivo e identificar hipóteses de direito adquirido, transição, acerto e planejamento. Use apenas como roteiro até concluir o cotejo específico do regime, benefício, períodos e fontes essenciais. Não recomenda recolhimento, desistência ou ajuizamento automático."
---

# 8 — Parecer Previdenciario — Analise de Direitos e Tempo (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura diagnóstico previdenciário e comparação condicionada de cenários, separando tempo, carência, qualidade de segurado e prova. Não certifica aposentadoria, RMI ou data ótima sem normas atuais e cálculo reproduzível auditado.

## Quando usar

Para organizar histórico contributivo e identificar hipóteses de direito adquirido, transição, acerto e planejamento. Use apenas como roteiro até concluir o cotejo específico do regime, benefício, períodos e fontes essenciais. Não recomenda recolhimento, desistência ou ajuizamento automático.

## Prompt

```
Atue como advogado previdenciário. Leia todos os documentos efetivamente recebidos e discrimine os não disponíveis. Não invente contribuições, vínculo, salário, diagnóstico, cálculo, norma, precedente ou resultado. Não protocole, recolha valores, altere cadastro ou transmita dados. Minimize CPF/NIT e dados médicos na análise; não exija dados sem pertinência.

1. ESCOPO E PROVAS
Identifique objetivo, datas de nascimento/filiação, RGPS/RPPS/militar/complementar, vínculos e atividades, CNIS completo com data e indicadores, CTPS, contribuições, benefícios e decisões, CTC, PPP/documentação técnica, documentos rurais e acordos internacionais quando pertinentes. Separe fatos provados, alegados, inferências e lacunas. CNIS não equivale a reconhecimento definitivo de todo período, mas ausência nele também não prova inexistência do vínculo. Não trate trabalho de enfermeira em local rural como atividade rural automaticamente. Regimes e atividade efetiva devem ser provados.

2. MAPA DE TEMPO, CARÊNCIA E QUALIDADE
Construa tabela por intervalo com início/fim documentados, regime, categoria, remunerações e indicadores, documento, situação e regra aplicável. Não some sobreposições como tempo duplo. Diferencie tempo de contribuição, carência por competências e qualidade de segurado; não converta mecanicamente anos em carência. Lei8213art24 define carência;55§2º tem regra própria para rural anterior à lei, excetuando carência, sem excluir análise de hipóteses especiais e precedentes pertinentes. Tempo intercalado de incapacidade está no55II; não cite Súmula73/TNU como se fosse esse fundamento. Antes de concluir carência em período de incapacidade, rural, atraso, baixa renda, MEI ou contribuição inferior ao mínimo, coteje regras e jurisprudência específicas atuais. Período de graça exige fonte e fatos próprios; não certifique sem apuração.

3. REGRAS E MARCOS
EC103art3 preserva direito adquirido quando requisitos estavam completos, não por mera expectativa. NoRGPS, examine apenas regras aplicáveis ao perfil e marco, não diga que existem somente cinco regras para todos. Arts15/16 são progressivos: calcule para o ano e perfil, incluindo regras próprias de professor se pertinentes, e registre fonte. Art17 exige MAIS de28anos mulher ou33homem na entrada em vigor, não 'faltavam até dois anos' incluindo indistintamente a fronteira; pedágio50% exige saldo no marco e demais requisitos. Art20 exige idade, tempo e pedágio100% apurado sobre o que faltava no marco2019; não declare cumprimento só pelo tempo atual. Arts18/19 distinguem filiação anterior/posterior e respectivos requisitos. Arts21/25/26 e regime de professor/especial demandam exame separado; não transplante regraRGPS paraRPPSlocal. Antes de cálculo concreto recoteje alterações/decisões, data de vigência36, regras infraconstitucionais e atos aplicáveis. Fonte essencial faltante bloqueia parecer conclusivo, RMI/data ótima e orientação de recolhimento.

4. ESPECIAL, RURAL E ATUALIZAÇÃO
Lei8213arts57–58 exige prova do regime de exposição aplicável à época. PPP não dispensaLTCAT ou esclarecimentos em toda hipótese; validade, agentes, método, períodos, EPI e suficiência dependem da norma temporal e jurisprudência específicas. Fatores1,2/1,4 não são universais a todas conversões/categorias. RGPS: EC103art25§2º disciplina conversão de especial em comum do tempo cumprido até entrada em vigor, vedando tempo posterior; não atribua universalmente esse fundamento aoTema942/STF, relativo a servidores/RPPS. ParaRPPS, leia tese/regime local específico antes de conclusão.
Atualização essencial: ADI6309, mérito03/06/2026, declarou inconstitucionais apenas art19§1ºI alíneas a/b/c daEC103, não acolhendo ampliação dos votos vencidos a25§2º/26§2ºIV. Não aplique idades55/58/60 do original como se intocadas, nem conclua que o julgamento eliminou todos os pontos/requisitos doart21 ou deu conversão posterior/integralidade universal. Andamentos consultados registram ataDJe11/06, acórdãoDJe02/10 e embargos08/09out2026. Para incidência concreta, transição, eventual modulação/efeitos de embargos e critérios operacionais, obtenha acórdão/decisões pertinentes atuais; não infira trânsito, suspensão ou solução temporal pela simples existência de embargos ou notícia. Sem esse cotejo essencial, cenário especial permanece pendente, não parecer final.
Rural: natureza da atividade/categoria e prova material devem ser individualizadas. Não some automaticamente36meses de carência a três anos alegados de trabalho rural. Exterior, serviço militar, contagem recíproca e contribuição em atraso exigem fontes específicas e prevenção de uso duplicado, não presumida aceitação.

5. SIMULAÇÃO AUDITÁVEL E RECOMENDAÇÃO
Use datas completas e método documentado, com tratamento de dias, sobreposições e competências; conserve memória de cálculo reproduzível e conferência independente. Separe cenários reconhecidos de condicionados ao êxito de prova; não misture acréscimo de conversão com período integral já contado. RMI depende de salários completos, atualização, coeficientes, fator quando cabível, limites e regras atuais; não prometa precisão a partir do último salário ou sem dados. EC103art26 não significa coeficiente universal para todos; observe exceções e efeitos de exclusão de contribuições§6º. Não reutilize exemplo com somas ou pedágios não demonstrados.
Compare datas, renda estimada, custo de contribuição, riscos e preferências, não apenas maiorRMI. Valores sem cálculo validado devem ser identificados como não apurados, não preenchidos com número fictício. Contribuições futuras, pagamento em atraso e desistência não são instruções executáveis sem avaliação específica e decisão consciente do cliente. Via administrativa/judicial depende de interesse processual, prova e competência; JEF não é destino automático. Revisão da vida toda deve respeitar Tema1102 atual e modulação, não reintroduzir tese superada.

6. PARECER E CONTROLE
Entregue objeto, fontes/documentos, fatos, tabela de períodos, regras por marco, cenários com pressupostos e pendências, riscos e recomendação sustentada. Se faltam fontes/cálculos essenciais, entregue apenas diagnóstico condicionado e próximos levantamentos, não conclusão de direito ou data ideal. Não use justificativa comercial para exagerar viabilidade. Confira carência/tempo/qualidade separados, regimes, limites de prova, vigência/decisões e cálculos. Revisão profissional e conferência independente antes de uso; esta ferramenta não certifica todos regimes, cálculos ou concessão.
```

## Dicas

1. Tempo, carência e qualidade de segurado são apurações distintas.
2. Pedágio depende do saldo no marco2019, não só idade/tempo atual; art17 usa mais de28/33anos.
3. ADI6309 altera leitura da idade especial: coteje julgamento e efeitos atuais, sem confundir votos vencidos com dispositivo.
4. PPP, conversão, rural e contagem recíproca exigem norma/prova próprias.
5. Removido exemplo numérico inconsistente. Nenhum cenário deve virar direito/RMI/data ótima sem cálculo reproduzível e fontes essenciais verificadas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
