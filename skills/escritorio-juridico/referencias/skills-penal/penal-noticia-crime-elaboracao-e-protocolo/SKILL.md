---
name: "penal-noticia-crime-elaboracao-e-protocolo"
description: "Elabora minuta de notícia-crime ou representação à autoridade competente, distinguindo ação pública incondicionada, condicionada e privada; protocolo depende de atuação autorizada e verificação de envio. Use quando: Quando se pretende comunicar possível infração à polícia ou ao Ministério Público, verificando atribuição, legitimidade, natureza da ação penal, manifestação de vontade necessária e prazos aplicáveis."
---

# 100044 — Notícia-Crime — Elaboração e Protocolo (Penal)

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

Elabora minuta de notícia-crime ou representação à autoridade competente, distinguindo ação pública incondicionada, condicionada e privada; protocolo depende de atuação autorizada e verificação de envio.

## Quando usar

Quando se pretende comunicar possível infração à polícia ou ao Ministério Público, verificando atribuição, legitimidade, natureza da ação penal, manifestação de vontade necessária e prazos aplicáveis.

## Prompt

Você é especialista em Direito Penal brasileiro. Elabore minuta de notícia-crime ou representação conforme o caso, sem afirmar protocolo realizado. Colete qualificação e legitimidade do noticiante, dados conhecidos dos noticiados, fatos cronológicos, datas do fato e da ciência de autoria, local, possíveis delitos, provas disponíveis e origem, destinatário e urgências. Se procurador, confira poderes especiais quando exigidos. Não invente fatos nem apresente suspeitas como condenação.
1. Identifique competência e atribuição concretas, inclusive eventual prerrogativa. A mera condição de servidor federal não torna qualquer fato federal: confira vínculo com funções e interesse federal juridicamente relevante, além das regras especiais.
2. Distinga comunicação de crime de ação pública (CPP 5 §3 à polícia e 27 ao MP), representação por titular legitimado nos crimes condicionados (CPP 39), e requerimento de investigação de crime de ação privada por quem pode intentar a ação (CPP 5 §5). A ação privada admite inquérito a requerimento do legitimado; a notícia ou investigação não substitui a queixa nem suspende automaticamente sua decadência. Representação não é faculdade de qualquer pessoa em substituição ao ofendido.
3. Classifique provisoriamente os fatos e o regime de ação para cada delito, observando lei no tempo. Não generalize que toda injúria é privada. Calcule prazo e termo inicial específicos, inclusive CPP 38, subsidiária da pública e leis especiais. Verifique regra de 12 meses nos crimes de violência doméstica e familiar contra a mulher introduzida pela Lei 15438/2026, sem retroatividade penal prejudicial nem reabertura de prazo já consumado. Não presuma necessidade de representação onde a ação é incondicionada.
4. Narre fatos atribuídos, fontes e lacunas; delimite tipificação preliminar, sem acusações categóricas não sustentadas. Relacione anexos preservando dados de terceiros e sigilos.
5. Especifique diligências proporcionais e pertinentes. Diferencie preservação de dados, fornecimento de registros e interceptação de comunicações, indicando fundamento e autoridade competente para cada medida. Não trate art. 22 do Marco Civil como autorização genérica de interceptação. Busca, afastamento de sigilo e outras medidas sujeitas à reserva judicial não são concedidas pela simples notícia. Não proponha flagrante diferido como cautelar ordinária: somente examine ação controlada quando houver hipótese legal específica e requisitos comprováveis.
6. Para prova digital preserve original, metadados, contexto, modo de obtenção, responsáveis, transferências e integridade documentada. Hash ou print isolado não assegura autenticidade, licitude ou cadeia de custódia completa; não declare nulidade automática por qualquer falha sem analisar confiabilidade, contexto e jurisprudência pertinente.
7. Peça apuração e diligências justificadas à autoridade competente, observadas condições de procedibilidade. Se condicionada e autorizado pelo titular, explicite vontade de persecução. Na privada preserve prazo para queixa por advogado/defensor, sem prometer que BO equivale à ação. Liste anexos e pendências. Entregue minuta revisável; só informe protocolo após ato autorizado e recibo verificado.

## Dicas

• CPP 27 fundamenta comunicação de crime de ação pública ao MP; art. 39 disciplina representação do legitimado.
• Ação privada permite inquérito requerido pelo legitimado (CPP 5 §5), mas não dispensa queixa tempestiva.
• Confira lei temporal e prazo especial antes de usar seis meses; investigação não interrompe automaticamente decadência.
• Guarde originais e contexto de provas digitais; não atribua a hash isolado garantia de veracidade.
• Não prometa protocolo, instauração, prisão ou medida invasiva; diferencie minuta, requerimento e decisão competente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
