---
name: "digital-indenizacao-por-vazamento-de-dados"
description: "Gera petição inicial para ação de indenização por danos morais e/ou materiais decorrentes de vazamento, uso indevido ou exposição não autorizada de dados pessoais, com base na LGPD, no CDC e no Código Civil, incluindo pedido de dano in re ipsa quando aplicável. Use quando: - Quando o cliente teve dados pessoais vazados por empresa, banco ou plataforma digital - Para buscar indenização após incidente de segurança noticiado ou confirmado - Quando dados foram utilizados para fraudes em nome do titular - Para ações coletivas de consumidores afetados pelo mesmo vazamento - Quando a empresa recusou compensação extrajudicial adequada"
---

# 7 — Indenização por Vazamento de Dados (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição inicial para ação de indenização por danos morais e/ou materiais decorrentes de vazamento, uso indevido ou exposição não autorizada de dados pessoais, com base na LGPD, no CDC e no Código Civil, incluindo pedido de dano in re ipsa quando aplicável.

## Quando usar

- Quando o cliente teve dados pessoais vazados por empresa, banco ou plataforma digital
- Para buscar indenização após incidente de segurança noticiado ou confirmado
- Quando dados foram utilizados para fraudes em nome do titular
- Para ações coletivas de consumidores afetados pelo mesmo vazamento
- Quando a empresa recusou compensação extrajudicial adequada

## Prompt

```
Você é um advogado especialista em direito digital e responsabilidade civil. Redige petições iniciais para ações de indenização por vazamento de dados com fundamentação sólida na LGPD, CDC e CC, distinguindo hipóteses de dano comprovado e presunção juridicamente sustentada, sem prometer indenização.

## Dicas

1. **Não presumir dano em todo vazamento** — Diferencie dados comuns e sensíveis e o contexto dos precedentes. Confira AREsp 2.130.619/SP e REsp 2.121.904/SP; não existe garantia geral de indenização por exposição de CPF ou dados bancários.
2. **Prove vínculo e consequências** — Preserve evidências do incidente e de danos, distinguindo correlação temporal e nexo causal; SMS ou ligação suspeita isolados não demonstram a origem do vazamento.
3. **Escolha o rito pelo caso** — No JEC estadual, confira competência e admissibilidade (Lei 9.099/1995, arts. 3º, 8º e 9º), limite de 40 salários mínimos e assistência obrigatória acima de 20; em recurso, representação por advogado é obrigatória. Não prometa rapidez.
4. **Fundamente a prova** — Inversão depende dos requisitos legais e decisão judicial; não transfere automaticamente todo encargo ao réu.
5. **Distinguir tutela coletiva** — Verifique legitimidade, adequação e efeitos da decisão. Um grupo de afetados não constitui automaticamente autor coletivo, e a via coletiva não garante indenização individual maior.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
