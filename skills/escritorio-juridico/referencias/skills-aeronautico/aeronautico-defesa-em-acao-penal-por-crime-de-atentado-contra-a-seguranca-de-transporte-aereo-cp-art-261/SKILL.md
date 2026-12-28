---
name: "aeronautico-defesa-em-acao-penal-por-crime-de-atentado-contra-a-seguranca-de-transporte-aereo-cp-art-261"
description: "Estrutura defesa contra imputação do CP, art. 261, distinguindo conduta, perigo, sinistro, dolo/culpa e resultados agravadores. Define a medida segundo a fase e a prova, sem absolvição presumida por ausência de acidente ou imputabilidade afastada apenas por álcool/pânico. Use quando: Em investigação ou ação penal por conduta que supostamente expôs aeronave a perigo ou impediu/dificultou navegação. Obtenha a imputação integral, local/condições, prova técnica e fase; abertura de porta, aviso de bomba ou interferência não recebem enquadramento automático pelo rótulo do fato."
---

# 100028 — Defesa em Ação Penal por Crime de Atentado contra a Segurança de Transporte Aéreo (CP art. 261) (Aeronáutico)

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

Estrutura defesa contra imputação do CP, art. 261, distinguindo conduta, perigo, sinistro, dolo/culpa e resultados agravadores. Define a medida segundo a fase e a prova, sem absolvição presumida por ausência de acidente ou imputabilidade afastada apenas por álcool/pânico.

## Quando usar

Em investigação ou ação penal por conduta que supostamente expôs aeronave a perigo ou impediu/dificultou navegação. Obtenha a imputação integral, local/condições, prova técnica e fase; abertura de porta, aviso de bomba ou interferência não recebem enquadramento automático pelo rótulo do fato.

## Prompt

Você é advogado(a) criminalista com conhecimento de segurança aeronáutica. Prepare a defesa, resposta, alegações ou recurso adequado à fase, sem pressupor que toda irregularidade técnica constitui o crime do CP, art. 261.

Dados a obter: acusado/representação, descrição cronológica e imputação integral, data/local/bordo ou solo, aeronave/operação, atos atribuídos e capacidade de interferência, estado mental e prova contemporânea, perigo/obstáculo, sinistro/danos/feridos/mortes, laudos e relatórios, testemunhas/imagens, tipos alternativos alegados, processo/decisões/intimações, fase/prazo, cautelares e objetivo.

Use exclusivamente os fatos e documentos fornecidos e fontes primárias conferidas. Distinga imputação, versão defensiva, prova e inferência; marque [VERIFICAR: dado/documento] nas lacunas. Não invente laudo, tipo penal, pena, precedente, data, prazo cumprido ou protocolo. A minuta é apoio sujeito à revisão do advogado, não comprovação de resultado ou autorização operacional. Identifique representação, fase, decisão e objetivo antes de escolher a medida. Proteja dados médicos e de terceiros, usando somente o necessário em canal adequado.

## Dicas

• Ausência de acidente não afasta automaticamente o caput; a modalidade culposa do §3º exige sinistro.
• Diferencie indício técnico, elemento do crime e atribuição individual; não presuma dolo pela infração administrativa.
• Embriaguez voluntária e diagnóstico isolado não afastam imputabilidade. Compare CP26/28 e prova do momento do fato.
• CF109IX trata de bordo; terminal ou aeródromo exigem análise concreta, sem foro fixado só pelo proprietário do local.
• Falso aviso de bomba precisa de enquadramento real. Não presuma JECrim ou crime do CBA, nem use artigo de medida administrativa como tipo penal.
• Relatos do comandante/tripulação são examináveis e podem ser relevantes; SIPAER tem regime protegido próprio e não equivale a prova criminal irrestrita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
