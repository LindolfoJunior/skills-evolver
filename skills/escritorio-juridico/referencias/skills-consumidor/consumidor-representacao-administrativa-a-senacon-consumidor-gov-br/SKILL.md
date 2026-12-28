---
name: "consumidor-representacao-administrativa-a-senacon-consumidor-gov-br"
description: "Prepara reclamação para diálogo com fornecedor participante do Consumidor.gov.br ou representação ao órgão competente do SNDC, distinguindo finalidade, competência, prova, canal e pedidos. Não confunde autocomposição com procedimento sancionador. Use quando: Quando houver problema de consumo documentado a resolver com empresa participante ou indícios de infração a apresentar à autoridade competente. Presença nacional do fornecedor e insucesso no PROCON não tornam a SENACON instância recursal automática nem justificam pressão pública."
---

# 100015 — Representação Administrativa à SENACON / consumidor.gov.br (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara reclamação para diálogo com fornecedor participante do Consumidor.gov.br ou representação ao órgão competente do SNDC, distinguindo finalidade, competência, prova, canal e pedidos. Não confunde autocomposição com procedimento sancionador.

## Quando usar

Quando houver problema de consumo documentado a resolver com empresa participante ou indícios de infração a apresentar à autoridade competente. Presença nacional do fornecedor e insucesso no PROCON não tornam a SENACON instância recursal automática nem justificam pressão pública.

## Prompt

Atue como advogado de consumidor. Prepare minuta administrativa adequada aos fatos e ao canal escolhido, sem enviar automaticamente. Não invente normas, indicadores, valores de multa ou precedentes.

1. TRIAGEM
Identifique consumidor, representação, fornecedor, relação de consumo, local, datas, objeto, dano, provas e tentativas de solução. Escolha entre: reclamação no Consumidor.gov.br; reclamação no PROCON; notícia de infração/representação à SENACON/DPDC ou outro órgão competente. Explique a escolha por competência e finalidade, não por pressão reputacional. Verifique interesse coletivo/nacional e regras de encaminhamento, sem presumir atuação federal por porte da empresa. Não exigir esgotamento administrativo para acesso judicial.

2. BASE LEGAL
CDC: direito material específico, arts.44 e55–60 quando pertinentes à atuação administrativa; Decreto federal2.181/1997 atualizado para SNDC/procedimento/competência. Art.56 enumera sanções, não tipifica sozinho toda conduta. Identifique fato e preceito violado antes de sugerir apuração.
Consumidor.gov.br: conferir Decreto8.573/2015 e alterações do10.197/2020, regras atuais e empresa participante. Plataforma é autocomposição, não julgamento ou aplicação automática de multa.
Não citar art.45CDC como fundamento: dispositivo vetado. Lei13.874/2019 é liberdade econômica, não lei geral de direitos do consumidor em contratos digitais; só usar dispositivo efetivamente pertinente. Não inventar Portaria100/2021 sobre índice/IDEC: qualquer ato deve ter órgão, data, texto e pertinência confirmados. LGPD apenas quando os fatos envolverem dados, com análise própria e proteção dos anexos.
SAC: verificar âmbito e temporalidade do Decreto13.135/2026 e norma setorial, sem transportar a todo fornecedor. NT43/2026SENACON orienta fiscalização inicial sem moratória, anistia ou suspensão da norma.

3. TEXTO PARA CONSUMIDOR.GOV.BR
Relato claro, cronológico e verificável; contrato/compra, problema, protocolos, tentativas e providência desejada (reparo, entrega, restituição ou esclarecimento conforme direito). Separar campos públicos de anexos/dados de acesso restrito; não inserir CPF, endereço, credenciais ou dados sensíveis no relato público. Confirmar participação da empresa e canal vigente. Regra divulgada prevê até10dias para resposta da empresa e até20dias para avaliação pelo consumidor; conferir contagem/status da plataforma no caso, não prometer solução nesse prazo. Não pedir à plataforma condenação, multa ou indenização judicial.

4. REPRESENTAÇÃO FORMAL
Endereçar à autoridade competente pelo canal oficial atual, não a endereço antigo sem conferência. Qualificar minimamente interessado e fornecedor, explicar competência, fatos/provas, disposição infringida e alcance constatado. Distinguir suspeita de fato provado; não afirmar prática sistêmica a partir de único registro sem suporte.
Pedidos possíveis, conforme caso: recebimento/encaminhamento; análise dos indícios; apuração e providências de competência do órgão, assegurada defesa; informação de protocolo e resultado cabível; solução concreta ou orientação do encaminhamento pertinente. Não exigir sanção automática/cumulativa ou condenação civil pelo órgão. Cadastro de reclamações fundamentadas do44CDC depende de apuração/classificação própria e deve indicar atendimento ou não; não é punição reputacional a impor pelo simples relato. Não pedir relatório com base no vetado45CDC; identificar dever vigente e competência concreta.

5. ESTRATÉGIA E LIMITES
Evitar disparos simultâneos padronizados. Mapear procedimentos existentes, prevenir duplicação e comunicar protocolos relevantes. Ranking ou quantidade de reclamações não prova infração no caso nem reincidência; esta exige requisitos normativos, inclusive decisão definitiva e recortes pertinentes. Não usar 'ranking dos piores' para constranger.
Se houver lesão coletiva, avaliar comunicação ao Ministério Público com atribuição e canal oficial. MPCON é associação civil de membros, não órgão do MP que necessariamente instaura investigação ou ação; não confundir destinos.
Não prometer percentual de sucesso, rapidez superior à Justiça ou faixa fixa de multa. Sanção depende de procedimento, defesa, competência, CDC57 vigente e dosimetria; verificar alterações temporais/setoriais, inclusive eficácia da MP1.393/2026 quando pertinente.
Representação/reclamação não suspende automaticamente prescrição; reclamação comprovada ao fornecedor pode ter efeito específico do CDC26§2ºI quando cabível, distinto da prescrição. Proposta de acordo/renúncia/confissão/envio a terceiros requer autorização e análise dos efeitos.

6. ENTREGA
Forneça minuta específica do canal escolhido e checklist de documentos pertinentes. Confirme destinatário, prazos verificados, competência, pedidos possíveis, dados mínimos, origem das afirmações e lacunas. Não dizer que houve protocolo, abertura de processo, decisão ou solução sem confirmação.

## Dicas

1. Consumidor.gov.br é diálogo com empresa participante; SENACON/PROCON têm competências próprias, não são destinos intercambiáveis.
2. Confirme regras e prazo no canal atual, sem prometer solução.
3. Não use artigo vetado45CDC, norma de liberdade econômica como catálogo de direitos digitais ou portaria não verificada.
4. Ranking não prova reincidência. Cadastros44CDC dependem de procedimento próprio.
5. Não exponha dados no texto público; anexe apenas prova pertinente pelo canal adequado.
6. Não faça envio em massa nem ameace multa nominal como técnica de pressão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
