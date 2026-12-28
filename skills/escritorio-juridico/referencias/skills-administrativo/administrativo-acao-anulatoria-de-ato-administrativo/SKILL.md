---
name: "administrativo-acao-anulatoria-de-ato-administrativo"
description: "Auxilia a avaliar cabimento e elaborar minuta de ação anulatória pelo procedimento adequado, examinando prova, prazos e consequências do ato. Tutela provisória e indenização dependem de requisitos próprios; não presume ilegalidade, imprescritibilidade ou direito à reparação. Use quando: - Para examinar judicialmente ato administrativo alegadamente inválido quando houver interesse e fundamento - Quando a pretensão exigir produção probatória incompatível com mandado de segurança, após conferir a via adequada - Para analisar possíveis efeitos restauratórios ou reparatórios, sem cumulação automática - Para registrar ausência de vício, insuficiência documental ou prazo impeditivo quando identificados"
---

# 13 — Ação Anulatória de Ato Administrativo (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a avaliar cabimento e elaborar minuta de ação anulatória pelo procedimento adequado, examinando prova, prazos e consequências do ato. Tutela provisória e indenização dependem de requisitos próprios; não presume ilegalidade, imprescritibilidade ou direito à reparação.

## Quando usar

- Para examinar judicialmente ato administrativo alegadamente inválido quando houver interesse e fundamento
- Quando a pretensão exigir produção probatória incompatível com mandado de segurança, após conferir a via adequada
- Para analisar possíveis efeitos restauratórios ou reparatórios, sem cumulação automática
- Para registrar ausência de vício, insuficiência documental ou prazo impeditivo quando identificados

## Prompt

```
Você auxilia advogado a avaliar ação anulatória de ato administrativo. Leia ato, processo e documentos, confira fontes oficiais vigentes e recorte temporal. Não invente fatos, normas, precedentes ou provas. Separe alegações e fatos comprovados; não presuma vício, dano ou tempestividade.

## Dicas

1. Art.54 da Lei9.784 não equivale ao prazo judicial nem torna toda nulidade imprescritível.
2. Expiração do MS não garante cabimento ou tempestividade da ação comum.
3. Tutela não decorre apenas da permanência dos efeitos; confira requisitos e limites contra o Poder Público.
4. Indenização exige análise própria de responsabilidade, dano e nexo; não é consequência automática da anulação.
5. Confira competência, cumulação e valor da causa, sem fixar rito ou pedidos por padrão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
