---
name: "previdenciario-averbacao-de-tempo-de-servico-contribuicao"
description: "Analisa reconhecimento, acerto cadastral e averbação de períodos do RGPS com categoria, prova e efeitos separados em tempo, carência e contagem recíproca, sem incluir qualquer prisão ou trabalho alegado automaticamente. Use quando: Quando há período não registrado ou divergência no CNIS, rural, urbano, militar ou outra hipótese legal. Identifique atividade, contribuição e responsabilidade, marco temporal e finalidade antes de pedir averbação ou concessão."
---

# 22 — Averbação de Tempo de Serviço/Contribuição (Previdenciário)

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

Analisa reconhecimento, acerto cadastral e averbação de períodos do RGPS com categoria, prova e efeitos separados em tempo, carência e contagem recíproca, sem incluir qualquer prisão ou trabalho alegado automaticamente.

## Quando usar

Quando há período não registrado ou divergência no CNIS, rural, urbano, militar ou outra hipótese legal. Identifique atividade, contribuição e responsabilidade, marco temporal e finalidade antes de pedir averbação ou concessão.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Delimite período e categoria, atividade efetiva, finalidade (acerto de CNIS, tempo/carência, benefício ou CTC), CNIS/CTPS e documentos, regime e uso anterior, contribuição e responsável, negativa/demora e ação anterior. Tempo trabalhado, tempo reconhecível e carência não são a mesma conta. Reclusão por si não é tempo de contribuição; trabalho prisional, contribuição e categoria dependem de fatos/norma, sem somar dias de prisão automaticamente.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei8.213 arts.11/27/55/94–99/106 e regime temporal, RPS e atos de cadastro exigem prova e regras por espécie. Serviço militar conta nos termos do art.55,I e regras pertinentes, com documento e vedação de utilização incompatível; não fundamentar genericamente no art.60,§§3º/4º da Lei8.213 como fazia a descrição antiga. Tempo e carência militar exigem análise própria, não inferir ambos da mesma frase. Empregado e responsável pelo próprio recolhimento têm disciplina distinta: ausência de GPS de empregado não elimina todo vínculo, mas prova de atividade de contribuinte individual não substitui qualquer recolhimento/indenização exigíveis.

Rural: início de prova material e prova oral seguem art.55,§3º, exceções de força maior/caso fortuito e regras atuais de autodeclaração/cadastro/ratificação. Súmula149/STJ não proíbe toda exceção legal nem prova que toda narrativa de rural é falsa; documento civil com residência rural ou profissão dos pais não certifica trabalho pessoal de todos os filhos. Súmula577/STJ trata de extensão anterior ao documento com prova convincente, não é verbete de documentos de qualquer familiar. Documentos do grupo exigem contexto e Temas532/533 no âmbito pertinente. Declaração sindical isolada não é aprovação universal do período.

Trabalho infantil: não impor idade mínima uniforme de doze anos antes1998/quatorze depois. Tema219/TNU admite cômputo rural inferior a doze com efetivo labor comprovado; não significa averbação automática por ter crescido no campo nem validação jurídica de exploração infantil. Delimite tarefas/rotina/necessidade e prova real, sem fabricar contribuição familiar ou depoimentos. Condições e efeitos em carência/benefício seguem regime e data próprios.

Reconhecimento rural anterior a novembro1991 pode ter efeitos diferentes em tempo, carência e contagem recíproca/indenização, conforme finalidade; não converter todo tempo rural não contributivo em carência urbana ou CTC válida. Especial, períodos por incapacidade, aluno-aprendiz e outras hipóteses só entram com requisitos pertinentes, sem analogia pelo nome. Não duplicar concomitância ou tempo já usado em outro regime.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Monte tabela período/categoria/regime/fato/prova/data/responsável/contribuição/efeito e somatórios distintos de tempo/carência por marco. Identifique necessidade de documento/acerto e prova testemunhal por fato que se pode confirmar, com impedimentos e limites processuais, sem mínimo universal de duas testemunhas. Tema629/STJ exige examinar consequência da ausência de prova material eficaz no seu âmbito, sem improcedência definitiva por rotina. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija partes/competência/rito, períodos e fatos, procedimento administrativo e interesse, categoria e norma temporal, prova específica e alcance, pedidos em letras de reconhecimento/averbação/acerto e efeito realmente pretendido, produção pertinente e valor/requerimentos. Não prometer aposentadoria apenas pela soma bruta nem atualizar cadastro por iniciativa própria.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira início/fim, categoria e regime, fato versus prova e exceção, rural/urbano/militar/prisional corretamente diferenciados, recolhimento/indenização, tempo versus carência, dupla utilização, finalidade/conta, interesse e pedido. Sem essencial, diligência e medida cabível, sem depoimento ou período inventados.

## Dicas

• Tempo, carência e CTC têm efeitos distintos; categoria e responsabilidade pelo recolhimento importam.
• Prisão isolada não gera contribuição, e serviço militar tem fundamento/requisitos próprios.
• Tema219/TNU admite rural inferior a doze com prova efetiva, sem averbação automática por residência familiar.
• Súmula577 é de alcance temporal da prova, não de documentos de todo parente.
• Examine prova material/oral, cadastro atual e exceções legais; não imponha número fixo universal de testemunhas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 22 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
