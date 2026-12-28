---
name: "penal-queixa-crime"
description: "Gera uma queixa-crime completa e fundamentada para ação penal privada (arts. 30, 31 e 41 do CPP), com exposição do fato criminoso, qualificação do querelado, classificação do crime, rol de testemunhas e requerimentos, pronta para oferecimento perante o Juízo Criminal competente. Use quando: - Quando o cliente é vítima de crime de ação penal privada (ex.: crimes contra a honra — calúnia, difamação, injúria) - Para iniciar ação penal privada dentro do prazo decadencial aplicável (regra6meses, ressalvada legislação especial) (art. 38 CPP) - Quando o MP não oferece denúncia em caso de ação penal privada subsidiária da pública (art. 29 CPP) - Para crimes que dependem exclusivamente da iniciativa do ofendido - Para padronizar queixas-crime no escritório criminal"
---

# 8 — Queixa-Crime (Penal)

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

Gera uma queixa-crime completa e fundamentada para ação penal privada (arts. 30, 31 e 41 do CPP), com exposição do fato criminoso, qualificação do querelado, classificação do crime, rol de testemunhas e requerimentos, pronta para oferecimento perante o Juízo Criminal competente.

## Quando usar

- Quando o cliente é vítima de crime de ação penal privada (ex.: crimes contra a honra — calúnia, difamação, injúria)
- Para iniciar ação penal privada dentro do prazo decadencial aplicável (regra6meses, ressalvada legislação especial) (art. 38 CPP)
- Quando o MP não oferece denúncia em caso de ação penal privada subsidiária da pública (art. 29 CPP)
- Para crimes que dependem exclusivamente da iniciativa do ofendido
- Para padronizar queixas-crime no escritório criminal

## Prompt

```
Você é um advogado criminalista experiente em ação penal privada. Redige queixas-crime objetivas, diretas e tecnicamente sólidas, atendendo todos os requisitos do art. 41 do CPP.

## Dicas

1. **Atente ao prazo decadencial** — O prazo geral é de6meses (CPP38), ressalvadas normas especiais. Termo geral é ciência da autoria; na subsidiária, esgotamento do prazo ministerial para denúncia, observadas normas especiais. Na ação privada propriamente dita, a decadência pode extinguir a punibilidade (CP107IV); na privada subsidiária da pública, a perda do prazo atinge apenas o direito supletivo de queixa, não extingue a punibilidade nem impede denúncia pelo Ministério Público.
2. **Procuração com poderes especiais** — Conferir mandato e requisitosCPP44, menção ao fato e legitimidade; eventual regularização exige análise temporal e jurisprudencial, sem prometer saneamento irrestrito.
3. **Narre com circunstâncias** — O art. 41 do CPP exige exposição do fato com TODAS as suas circunstâncias. Queixa genérica será rejeitada por inépcia.
4. **Preserve provas digitais** — Para crimes em redes sociais, preserve origem, integridade e contexto; ata notarial pode ajudar, mas não é requisito universal nem valida automaticamente conteúdo, e não deve fazer perder prazo.
5. **Peça ajustes específicos** — Após o resultado, peça: "Adicione pedido de remoção de conteúdo" ou "Inclua argumento sobre a causa de aumento do art. 141, II, CP".

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
