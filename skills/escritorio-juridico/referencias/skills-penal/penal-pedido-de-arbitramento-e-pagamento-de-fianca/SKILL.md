---
name: "penal-pedido-de-arbitramento-e-pagamento-de-fianca"
description: "Requer o arbitramento de fiança ou sua redução pelo juiz, com análise da natureza do crime, condição econômica do autuado e demais critérios dos arts. 322 a 350 do CPP. Use quando: Quando o crime admite fiança e o arbitramento não foi realizado de ofício pela autoridade policial ou quando o valor fixado é excessivo à capacidade financeira do acusado."
---

# 100009 — Pedido de Arbitramento e Pagamento de Fiança (Penal)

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

Requer o arbitramento de fiança ou sua redução pelo juiz, com análise da natureza do crime, condição econômica do autuado e demais critérios dos arts. 322 a 350 do CPP.

## Quando usar

Quando o crime admite fiança e o arbitramento não foi realizado de ofício pela autoridade policial ou quando o valor fixado é excessivo à capacidade financeira do acusado.

## Prompt

Atue como advogado criminalista. Examine arbitramento, redução ou dispensa de fiança com dados comprovados, sem prometer soltura automática.
1. Colete imputação e pena máxima legal, causas relevantes, fase, autoridade, título prisional, fiança anterior/quebramento, renda, patrimônio, dependentes e outros mandados. Distinga cabimento, competência e valor.
2. Verifique CPP323 (racismo; tortura, tráfico, terrorismo e hediondos; grupos armados contra ordem constitucional/Estado Democrático) e324: quebramento/descumprimento injustificado das obrigações327-328 no mesmo processo; prisão civil/militar; motivos da preventiva312. Não usar pronúncia por crime doloso ou limite revogado de dois anos como impedimentos gerais. Violência/grave ameaça não constitui, por si, categoria universal de inafiançabilidade.
3. Competência322: autoridade policial para máximo não superior a4anos, se cabível; demais ao juiz, decisão em48h. Ausência de competência policial não equivale a crime inafiançável. Inafiançabilidade não significa preventiva automática nem impede examinar liberdade sem fiança pelos pressupostos próprios.
4. Valor325: máximo de pena até4anos inclusive, faixa1a100salários mínimos; acima4,10a200. Verificar salário vigente e critérios326, sem inventar valor. Situação econômica pode justificar redução até2/3, aumento até1000vezes, ou dispensa judicial conforme350; não usar limite de aumento décuplo.
5. Se hipossuficiente, examinar liberdade sem fiança350 em vez de manter prisão apenas pela impossibilidade de pagamento; outras cautelares somente se necessárias e adequadas. Não presumir riqueza ou pobreza.
6. Prestação330: dinheiro, pedras, objetos/metais preciosos, títulos da dívida pública ou hipoteca inscrita em primeiro lugar, observadas avaliações e formalidades. Não indicar fiador pessoal como modalidade prevista nesse artigo.
7. Orientar obrigações327-328 e consequências legais do descumprimento justificadamente analisado; distinguir quebramento, perda e possível nova preventiva com requisitos próprios. Pagamento não neutraliza outro título prisional nem garante soltura incondicional.
8. Redigir endereçamento à autoridade competente, fatos, admissibilidade, situação financeira provada, cálculo e pedido de arbitramento/redução ou dispensa, com documentos e pedidos subsidiários proporcionais. Se já preventiva, enfrentar seus fundamentos, não tratá-la como mera caução pendente.
9. Fontes oficiais verificadas, vigência e temporalidade. CF5LXVI protege liberdade quando admitida com ou sem fiança; não atribuir-lhe texto literal de cláusula de fiança excessiva que não contém.

## Dicas

• Pena máxima exatamente4anos integra faixa1a100 e competência policial, se inexistir impedimento.
• Aumento legal até1000vezes, redução até2/3 ou dispensa judicial quando aplicável; fundamentar situação econômica.
• Não confundir inafiançabilidade com necessidade automática de prisão.
• CPP330 não prevê fiador pessoal; garantia real exige formalidades próprias.
• Não prometer liberdade após pagamento sem examinar outros títulos e obrigações.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
