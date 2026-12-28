---
name: "contratos-clausula-de-limitacao-e-exclusao-de-responsabilidade-civil"
description: "Analisa e redige limite ou exclusão de responsabilidade com escopo, teto, categorias, exceções e riscos justificados, distinguindo direitos disponíveis, regime consumerista e efeitos perante terceiros. Use quando: Quando as partes negociam extensão da reparação contratual e precisam avaliar validade, alocação de risco e redação de teto ou exclusões, conforme objeto, negociação, assimetria e normas imperativas."
---

# 100015 — Cláusula de Limitação e Exclusão de Responsabilidade Civil (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e redige limite ou exclusão de responsabilidade com escopo, teto, categorias, exceções e riscos justificados, distinguindo direitos disponíveis, regime consumerista e efeitos perante terceiros.

## Quando usar

Quando as partes negociam extensão da reparação contratual e precisam avaliar validade, alocação de risco e redação de teto ou exclusões, conforme objeto, negociação, assimetria e normas imperativas.

## Prompt

Atue como advogado brasileiro de contratos e responsabilidade. Leia instrumentos/versões e anexos, documentos de execução, comunicações e autos, e fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, vontade/poderes e partes afetadas, natureza e regime, consumo/adesão/trabalho e norma especial. Separe fato provado, alegação, inferência e diligência; não invente artigo, precedente, assinatura, valor, evento, cálculo ou consentimento. Obtenha documentos acessíveis antes de pedir cópia já disponível. Falta essencial exige pergunta objetiva antes de minuta/conclusão dependente. Revisão profissional é necessária, e redação não comprova assinatura, envio, protocolo, registro, implementação ou resultado externo.

BASE. CC, arts. 104/107/108/112/113/138 a 184/187/421 a 425, conforme questão: validade, anulabilidade, eficácia, prova e força executiva são planos distintos. Rótulo empresarial não afasta lei imperativa, e presunção de paridade é afastável por elementos concretos e ressalva leis especiais. Dever de reparar depende de conduta/regime, dano e nexo, culpa quando exigida, e excludentes; CC, arts. 389/393/396/399/402/403/927, não torna toda perda material responsabilidade automática de quem assinou um termo. Não converter preferência comercial, preço de exemplo ou simples assimetria em nulidade sem fundamento/prova. Pacto entre partes não dispõe irrestritamente de direitos de terceiros, titulares de dados, poder sancionador ou dever legal inderrogável.

DADOS E TESTE. Obtenha partes/papéis e regime efetivo, objeto/valor/prazo, negociação/adesão e informação, riscos/prejuízos previsíveis e obrigações essenciais, leis setoriais, subcontratação/dados/PI, teto/exclusões atuais e propostos, multas/suplemento e seguro com apólice/limites/exclusões reais. B2B não afasta automaticamente CDC nem prova igualdade; consumidor pode ser PJ conforme requisitos, e pessoa física não basta por si para todo enquadramento. Distinguir limite de quantia, exclusão de categoria, cláusula penal, exoneração total e limitação probatória/prazo.

VALIDADE. CC, arts. 421/421-A/422/423/424, e regime especial: examine direito disponível, vontade e transparência, proporcionalidade e efeito sobre obrigação essencial, comportamento e vulnerabilidade real. Não apresentar liberdade de B2B como validação irrestrita nem dano acima do teto como invalidade por si. REsp 1.989.291/SP, julgado por maioria, manteve limite no contexto de empresas de porte e prova específicos; não é regra universal de valor ou cap de TI. Atente aos fundamentos vencedores, sem tratar voto vencido como resultado. Dolo/fraude e outros deveres inderrogáveis não devem ser encobertos por exoneração genérica; culpa grave exige análise do regime e orientação pertinente, sem inventar precedente vinculante para toda categoria. Exceções comerciais de sigilo/PI/dados/lesão/retenção podem ser negociadas e justificadas, mas não são lista legal obrigatória universal.

CDC E TERCEIROS. CDC, art. 51, I, veda hipóteses ali previstas, porém admite limitar indenização na relação com consumidor pessoa jurídica em situações justificáveis; não declarar toda limitação consumerista sempre nula ou livre só por PJ. Confira arts. 12/14/25/51 e obrigações essenciais e outros limites legais; contrato entre fornecedores não reduz automaticamente direito do lesado. LGPD, arts. 42 a 48: repartição interna/regresso não afasta direitos de titulares, deveres de segurança/controlador, apuração pela ANPD ou responsabilidade legal. Tampouco significa que toda alocação interna de risco de dados é inválida. Identifique cada operação e terceiros, sem prometer conformidade técnica por cláusula.

REDAÇÃO. Delimite obrigação/fato/dano cobertos, teto por evento/agregado/período e fórmula/base, receitas efetivamente pagas/devidas e marco, moeda/atualização, causas excluídas e exceções, responsabilidades internas e subcontratados sem excluir dever legal, notificações/defesa/regresso, relação com penas/juros/restituição/cumprimento e seguro. Lucros cessantes podem ser diretos e imediatos no CC, art. 403; não usar traduções danos indiretos/consequenciais sem definir alcance no direito aplicável. Teto de doze meses, valor total ou cinquenta por cento é escolha comercial a justificar, não padrão legal nem probabilidade estatística de manutenção. Seguro não amplia/reduz automaticamente teto, prova solvência ou assegura indenização; conferir cobertura, franquia e limites antes de recomendar obrigação.

SAÍDA E VALIDAÇÃO. [CLÁUSULA REDIGIDA] coerente com escolhas confirmadas; [ANÁLISE DE VALIDADE] por regra/hipótese/prova e incertezas, sem nota probabilística inventada; [RECOMENDAÇÕES DE NEGOCIAÇÃO] com alternativas e custo/residual. Simetria pode ser opção adequada, mas reciprocidade não sana tudo e assimetria não invalida automaticamente. Confira regime, direitos/terceiros e essencialidade, fórmula/teto/interações e dados reais; se faltar escolha essencial, mostre opções e diligências antes de versão dependente. Não afirmar aceitação, seguro contratado ou validade garantida em todo litígio.

## Dicas

• CDC, art. 51, I, tem hipótese de limitação para consumidor PJ em situações justificáveis; não é nulidade universal.
• Valor total, doze meses e cinquenta por cento não são padrões legais de teto em TI/consultoria.
• Dano acima do teto não basta para invalidar; avalie regime, objeto, vontade, prova e direito disponível.
• Lucros cessantes não são necessariamente danos indiretos; defina alcance sem importar rótulos.
• Rateio interno de dados não afasta titulares/ANPD, e seguro não comprova cobertura ou valida cláusula por si.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
