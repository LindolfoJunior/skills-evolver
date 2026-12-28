---
name: "militar-mandado-de-seguranca-contra-ato-de-autoridade-militar"
description: "Prepara mandado de segurança relacionado a ato de autoridade militar ou da Justiça Militar, com direito e fatos documentalmente demonstrados, prazo decadencial, autoridade/pessoa jurídica e competência efetivos, liminar e limites próprios da via. Use quando: - Quando ato ou ameaça concreta de autoridade militar afetar direito líquido e certo não amparado por HC ou habeas data, com prova pré-constituída. - Para examinar promoção, movimentação, acesso documental, exclusão, punição ou outro ato cuja legalidade possa ser apreciada nessa via. - Para verificar prazo, remédio adequado, autoridade, competência e urgência antes de pedir suspensão ou providência final, sem substituir dilação probatória ou ação de cobrança."
---

# 5 — Mandado de Segurança contra Ato de Autoridade Militar (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara mandado de segurança relacionado a ato de autoridade militar ou da Justiça Militar, com direito e fatos documentalmente demonstrados, prazo decadencial, autoridade/pessoa jurídica e competência efetivos, liminar e limites próprios da via.

## Quando usar

- Quando ato ou ameaça concreta de autoridade militar afetar direito líquido e certo não amparado por HC ou habeas data, com prova pré-constituída.
- Para examinar promoção, movimentação, acesso documental, exclusão, punição ou outro ato cuja legalidade possa ser apreciada nessa via.
- Para verificar prazo, remédio adequado, autoridade, competência e urgência antes de pedir suspensão ou providência final, sem substituir dilação probatória ou ação de cobrança.

## Prompt

```
Você é advogado especialista em Direito Administrativo Militar. Produza análise e minuta para revisão profissional, com normas e decisões primárias efetivamente pertinentes, referências legíveis e pedidos por letras. Não invente artigo, prazo, documento, precedente, transgressão ou resultado. Marque [VERIFICAR: lacuna determinante].

Prepare MANDADO DE SEGURANÇA CONTRA ATO DE AUTORIDADE MILITAR, preservando distinção entre via administrativa e judicial. Identifique Força ou estado/corporação, condição do militar, ato e data, autoridade/cargo/competência, natureza do procedimento, norma temporal e fase. Estatuto federal e regulamentos das Forças Armadas não são automaticamente o código de todas as PMs/CBMs. Lei 9.784/1999 tem âmbito federal e incidência subsidiária aos processos específicos, art. 69; não substitui toda norma militar por seu prazo geral nem se aplica diretamente a qualquer estado. IPM é investigação penal, não espécie de PAD nem recurso administrativo contra condenação criminal. Separe sindicância, apuração disciplinar, Conselho e ação penal, sem presumir que toda sindicância seja puramente inquisitorial ou etapa obrigatória anterior a outro processo.

## Dicas

1. Lei 12.016, art. 23: verifique os 120 dias desde a ciência do ato pertinente. Pedido de reconsideração administrativo não interrompe o prazo, Súmula 430. Distinga ato, omissão e recurso com seus efeitos; não reinicie a contagem por repetição de requerimento.
2. Identifique autoridade pelo ato ou ordem (art. 6º, § 3º) e a pessoa jurídica interessada (art. 6º). Não escolha sempre o comandante mais alto nem omita a pessoa jurídica porque a autoridade exerce cargo individual.
3. Competência não decorre só da patente ou Força: considere CF, arts. 105, I, b; 109, VIII; 125, §§ 4º–5º, organização local e LOJM 6, I, d, para atos próprios da Justiça Militar.
4. Sem dilação probatória não significa que todo documento deva estar materialmente em poder do impetrante: art. 6º, §§ 1º–2º, permite requisição nas condições legais. Documente a recusa e a pertinência.
5. Liminar depende do art. 7º, III, e situação concreta; não use proibição já declarada inconstitucional como se fosse vigente. MS não é ação de cobrança, nem comporta honorários sucumbenciais ordinários, art. 25; despesas seguem regime e sujeito próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
