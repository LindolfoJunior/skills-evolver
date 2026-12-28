---
name: "civel-incidente-de-resolucao-de-demandas-repetitivas-irdr-instauracao-e-sustentacao"
description: "Instauração ou participação em IRDR: questão repetitiva unicamente de direito, risco à isonomia/segurança jurídica, causa pendente e admissibilidade própria. Efeitos territoriais, suspensão e eventual alcance nacional dependem do regime e das decisões pertinentes. Use quando: Quando houver efetiva repetição e risco qualificado sobre questão de direito, com causa apta e pendente perante o tribunal e ausência de impedimento pertinente. Não serve para obter atraso artificial nem para resolver controvérsia meramente fática; participação em incidente existente exige observar modalidade e legitimação."
---

# 100023 — Incidente de Resolução de Demandas Repetitivas (IRDR) — Instauração e Sustentação (Cível)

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

Instauração ou participação em IRDR: questão repetitiva unicamente de direito, risco à isonomia/segurança jurídica, causa pendente e admissibilidade própria. Efeitos territoriais, suspensão e eventual alcance nacional dependem do regime e das decisões pertinentes.

## Quando usar

Quando houver efetiva repetição e risco qualificado sobre questão de direito, com causa apta e pendente perante o tribunal e ausência de impedimento pertinente. Não serve para obter atraso artificial nem para resolver controvérsia meramente fática; participação em incidente existente exige observar modalidade e legitimação.

## Prompt

Prepare minuta de instauração, memorial ou roteiro de sustentação de IRDR, conforme a situação demonstrada, sem fabricar processos ou precedentes.
1. Colete tribunal/órgão competente, modalidade, legitimado, processo representativo e estado de julgamento; consulte regimento e fontes oficiais dos temas correlatos. Art.977: juiz/relator por ofício; partes, MP e Defensoria por petição ao presidente. Órgão julgador conforme978. Verificar recurso, remessa necessária ou causa originária pendente de julgamento apta à fixação e julgamento conjunto. Na orientação do STJ, caso cujo mérito já foi julgado não se torna apto apenas por pendência de embargos declaratórios. Não propor incidente abstrato sem causa apropriada.
2. Comprove simultaneamente976I/II: efetiva repetição de processos com mesma questão unicamente de direito e risco à isonomia/segurança jurídica. Não existe mínimo legal de5 ou10 processos; apresentar amostra idônea identificada, decisões e universo comprovado, nunca números inventados. Delimite pressupostos fáticos comuns sem pedir reexame individual de provas como tese geral.
3. Verifique afetação em tribunal superior sobre mesma questão dentro de sua competência (976§4), temas julgados, IRDR existente e aderência. Outro IRDR não torna automaticamente todo pedido inadmissível pelo§4; examinar duplicidade, competência, suspensão e forma adequada de participação. Inadmissão por falta de requisito pode ser superada com seu preenchimento (§3). Não há custas do incidente (§5).
4. Admissibilidade pelo colegiado981 precede suspensão982I pelo relator, delimitada à questão e processos abrangidos no Estado/região, não paralisa automaticamente tudo pelo protocolo. Tutela urgente cabe ao juízo do processo suspenso (§2); distinguir casos não abrangidos. Suspensão nacional exige requerimento e decisão do tribunal superior competente, legitimados e condições dos§§3/4. Art.980: julgamento em1ano, cessação da suspensão após esse período salvo decisão fundamentada contrária; não extinção automática do incidente. Art.982§5 e987§1: verificar interposição e regime dos recursos, não prometer retomada ou paralisação indefinida.
5. MP obrigatório se não requerente, assumindo titularidade em desistência/abandono976§§1/2. Interessados983 e amicus138 têm requisitos/decisão próprios, sem direito automático de ingresso ou representação de cliente sem mandato. Audiência pública é faculdade fundamentada. Sustentação984: autor/réu/MP30min cada; demais interessados30min divididos, inscrição2dias antes, possível ampliação e regimento aplicável.
6. Proponha tese precisa e coerente com precedentes vinculantes, analise fundamentos favoráveis e contrários984§2, não máxima generalidade oportunista. Aplicação985 abrange idêntica questão nos limites territoriais, inclusive juizados e casos futuros, com distinções, revisão e regime recursal. Nacionalização987§2 exige mérito apreciado pelo STF/STJ, não mera interposição. Revisão986 pelo mesmo tribunal de ofício ou requerimento MP/Defensoria; não conferir essa iniciativa especial indistintamente a toda parte.
Estrutura: cabimento/competência/legitimação; causa pendente; questão delimitada; demonstração documentada; obstáculos; contraditório; tese e pedidos condicionados. Não prometer vitória, atraso estratégico ou peça pronta sem revisão.

## Dicas

• Consulte cadastro oficial do tribunal e CNJ e a situação atual do tema nos tribunais superiores; diferencie afetação, julgamento e trânsito.
• Não há quota legal de5–10 processos. A efetiva repetição e o risco precisam ser provados, não presumidos por volume publicitário.
• Suspensão não nasce do simples protocolo e não elimina tutela urgente.
• Não use causa cujo mérito já terminou como suporte só porque ainda há embargos declaratórios.
• Ajuste memorial/sustentação à admissão, inscrição, tempo e representação efetivamente existentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
