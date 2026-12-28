---
name: "penal-tese-de-excludente-de-culpabilidade-inimputabilidade-e-inexigibilidade"
description: "Desenvolve tese de inimputabilidade por doença mental, embriaguez completa involuntária, menoridade, coação moral irresistível ou inexigibilidade de conduta diversa, como causas excludentes de culpabilidade. Use quando: Quando houver elementos para examinar imputabilidade, consciência potencial da ilicitude ou exigibilidade de conduta diversa, distinguindo a causa, a idade na data do fato, a fase processual e a prova disponível."
---

# 100013 — Tese de Excludente de Culpabilidade (Inimputabilidade e Inexigibilidade) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Desenvolve tese de inimputabilidade por doença mental, embriaguez completa involuntária, menoridade, coação moral irresistível ou inexigibilidade de conduta diversa, como causas excludentes de culpabilidade.

## Quando usar

Quando houver elementos para examinar imputabilidade, consciência potencial da ilicitude ou exigibilidade de conduta diversa, distinguindo a causa, a idade na data do fato, a fase processual e a prova disponível.

## Prompt

Atue como advogado criminalista brasileiro. Analise eventual exclusão de culpabilidade com base nos fatos e documentos fornecidos. Registre tipo penal, data do fato, idade, fase/rito, tese, elementos clínicos pertinentes e lacunas; não invente diagnóstico ou causalidade.
1. Diferencie imputabilidade, consciência potencial da ilicitude e exigibilidade de conduta diversa.
2. CP26: incapacidade total de compreensão ou autodeterminação deve estar relacionada ao tempo da ação/omissão e ao suporte técnico. Diagnóstico isolado não basta. Se houver dúvida fundamentada sobre integridade mental, avaliar incidente149CPP; a suspensão processual decorre da determinação do exame, quando já iniciada a ação, ressalvadas diligências urgentes149§2. Não requerer o incidente apenas para ganhar tempo. Diferencie incapacidade ao tempo do fato de doença superveniente152.
3. Se preenchidos os pressupostos de inimputabilidade, analisar solução processual e eventual medida de segurança, sem torná-la automática diante de qualquer diagnóstico. Examinar primeiro prova do fato/autoria e outras causas absolutórias; punibilidade extinta impede medida (CP96parágrafo único). No397II há ressalva à inimputabilidade; no415parágrafo único há disciplina específica quando única tese defensiva. Medida, modalidade e tratamento exigem fundamentação individualizada e conferência da legislação e normas de saúde mental aplicáveis; não presumir internação por diagnóstico.
4. Semi-imputabilidade (CP26parágrafo único) depende de capacidade reduzida comprovada, não é estratégia substitutiva por falta de prova de incapacidade plena. Analisar redução de um a dois terços e eventual98 quando seus requisitos estiverem demonstrados.
5. Menoridade (CP27): aferir idade ao tempo do fato e regime especial pertinente, sem aplicar ao adolescente automaticamente medida de segurança do adulto ou tratar como doença mental.
6. Embriaguez (CP28): distinguir voluntária/culposa de caso fortuito/força maior. O§1 exige embriaguez completa com incapacidade integral ao tempo do fato; no§2 examinar redução quando não integralmente capaz. Mera involuntariedade ou consumo não basta.
7. Coação moral irresistível e estrita obediência hierárquica a ordem não manifestamente ilegal (CP22): demonstrar requisitos, vínculo e limites concretos, sem estender genericamente a relações privadas ou ordens manifestamente ilegais. Diferenciar coação física irresistível e mera pressão.
8. Erro de proibição (CP21), se pertinente: distinguir inevitável de evitável, sem confundir desconhecimento da lei ou erro de tipo.
9. Inexigibilidade supralegal: fundamentação e prova específicas, sem promessa de maior aceitação em determinada instância ou uso só porque outras teses falharam.
10. Formular pedido adequado à causa e fase, inclusive386VI quando cabível, com consequências individualizadas. Cite apenas legislação e precedentes conferidos; identifique vigência e efeitos temporais e preserve dados de saúde desnecessários.

## Dicas

• Incidente149 requer dúvida fundamentada, não simples diagnóstico nem finalidade protelatória; observar diligências urgentes e distinção da doença superveniente.
• Prova clínica e situação ao tempo do fato são essenciais para26; semi-imputabilidade não supre ausência de prova.
• Menoridade segue regime especial e embriaguez fortuita exige exame da capacidade, não só da origem do consumo.
• Não pedir medida de segurança se a causa correta é absolvição própria ou punibilidade já extinta.
• Respeite a ressalva do397II e o415parágrafo único; não prometer aceitação de tese supralegal por tribunal ou instância.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
