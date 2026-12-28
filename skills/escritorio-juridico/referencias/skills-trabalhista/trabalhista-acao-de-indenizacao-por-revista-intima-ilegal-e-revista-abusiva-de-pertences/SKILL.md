---
name: "trabalhista-acao-de-indenizacao-por-revista-intima-ilegal-e-revista-abusiva-de-pertences"
description: "Analisa revista corporal ou de pertences, distinguindo fiscalização visual impessoal de procedimentos invasivos, discriminatórios ou vexatórios, com prova e quantificação individualizadas. Use quando: Quando houver descrição concreta de revista potencialmente invasiva, discriminatória ou humilhante. A revista meramente visual, geral e impessoal de pertences, sem contato físico ou exposição vexatória, não gera indenização por si só."
---

# 100050 — Ação de Indenização por Revista Íntima Ilegal e Revista Abusiva de Pertences (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa revista corporal ou de pertences, distinguindo fiscalização visual impessoal de procedimentos invasivos, discriminatórios ou vexatórios, com prova e quantificação individualizadas.

## Quando usar

Quando houver descrição concreta de revista potencialmente invasiva, discriminatória ou humilhante. A revista meramente visual, geral e impessoal de pertences, sem contato físico ou exposição vexatória, não gera indenização por si só.

## Prompt

Analise o procedimento de revista efetivamente narrado e prepare parecer e minuta revisáveis. Não invente contato físico, nudez, discriminação, prova, sofrimento clínico, valores ou precedentes. Consulte fontes oficiais e delimite período e lacunas.
1. Identifique local, frequência, duração, seleção de pessoas, responsáveis, presença de terceiros, objetos examinados, toques, exposição corporal, acusações, funcionamento de equipamentos, registros e regras coletivas. Não tratar bolsa e corpo como categorias idênticas nem detector de metais isoladamente como revista íntima ilícita.
2. Base normativa: proteção constitucional à intimidade/dignidade e responsabilidade civil; art. 373-A, VI da CLT veda revista íntima nas empregadas ou funcionárias. Não inventar redação literal. Analise proteção dos demais trabalhadores pelos fundamentos constitucionais pertinentes. Art. 456-A trata de vestimenta/uniforme e higienização: não autoriza revista de empregados ou controle de bens.
3. Aplique Tema 58 do TST: inspeção meramente visual de pertences, impessoal, geral, sem contato físico nem exposição humilhante/vexatória, não é ilícita por si. Analise aderência de cada requisito, sem presumir que mera ausência de previsão coletiva torna revista ilícita ou que presença de terceiros sempre prova humilhação. Se instrumento coletivo trouxer proteção específica, examine texto, vigência e descumprimento.
4. Distinga fiscalização visual de procedimento invasivo, desnudez, toque íntimo, discriminação, acusação ou constrangimento. Nenhuma cláusula deve ser presumida licença para violar direitos fundamentais. A existência do procedimento ilícito e suas circunstâncias precisam prova; quando o dano puder ser inferido do próprio ato segundo precedente aderente, isso não dispensa demonstrar o fato. Não exigir diagnóstico psiquiátrico como condição universal nem declarar indenização por qualquer revista corporal descrita vagamente.
5. Ônus probatório pelo art. 818, I/II. Distribuição dinâmica não é automática: demonstre dificuldade/maior facilidade, com decisão fundamentada antes da instrução e oportunidade de cumprimento. Solicite exibição delimitada do procedimento, registros e imagens pertinentes. Preserve prova e privacidade de terceiros por meios lícitos, sem publicar imagens íntimas; avalie restrição de acesso no processo quando cabível.
6. Quantificação: art. 223-G e ADIs 6050, 6069 e 6082 estabelecem critérios orientativos, não limites absolutos. Gravidade e valor exigem contexto, extensão, reiteração, culpa e proporcionalidade, sem categoria gravíssima automática nem valor garantido. Dano estético exige alteração estética demonstrável; mera lesão física não basta automaticamente. Evite duplicação pelo mesmo dano. Multa convencional depende de cláusula e requisitos, não 'duplica' necessariamente condenação.
7. Eventual rescisão indireta exige falta grave e alínea adequada do art. 483; um ato grave pode ser relevante, não exigir reiteração como requisito universal nem recomendar afastamento automático. Exame de prescrição e datas deve ser real: repetição não autoriza rotular artificialmente dano contínuo para ampliar indenização.
8. Entregue quadro de fatos comprovados/controvertidos, distinção Tema 58, fundamentos específicos, prova faltante, pedidos individualizados e estimados, memória de cálculo se cabível e avaliação franca dos riscos. Não prometa procedência ou ampliação artificial da condenação.

## Dicas

Art. 456-A não é fundamento de revista: trata de uniforme. Aplicar Tema 58 distinguindo revista visual geral/impessoal sem toque ou humilhação. Provar o fato ilícito mesmo quando dano extrapatrimonial seja inferível. Não criar teto absoluto nem gravidade automática pelo art. 223-G; observar STF. Multa convencional, dano estético e rescisão indireta precisam requisitos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
