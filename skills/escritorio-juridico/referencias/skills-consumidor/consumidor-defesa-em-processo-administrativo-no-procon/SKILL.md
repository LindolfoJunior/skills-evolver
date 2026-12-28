---
name: "consumidor-defesa-em-processo-administrativo-no-procon"
description: "Elabora defesa de fornecedor em processo administrativo de proteção ao consumidor, distinguindo reclamação conciliatória, investigação, processo sancionador e recurso. Examina competência, ciência, prazo, imputação, prova, dosimetria e efeitos das nulidades segundo CDC, Decreto2.181/1997 atualizado e legislação do ente competente; Lei9.784/1999 somente no âmbito ou aplicação subsidiária justificáveis. Use quando: - Empresa autuada pelo PROCON após reclamação de consumidor - Empresa notificada para apresentar defesa prévia antes de autuação - Empresa que recebeu auto de infração e quer contestar os fatos ou a penalidade - Empresa que deseja pedir redução da multa administrativa por atenuantes - Resposta a investigação de práticas abusivas instaurada de ofício pelo PROCON"
---

# 18 — Defesa em Processo Administrativo no PROCON (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora defesa de fornecedor em processo administrativo de proteção ao consumidor, distinguindo reclamação conciliatória, investigação, processo sancionador e recurso. Examina competência, ciência, prazo, imputação, prova, dosimetria e efeitos das nulidades segundo CDC, Decreto2.181/1997 atualizado e legislação do ente competente; Lei9.784/1999 somente no âmbito ou aplicação subsidiária justificáveis.

## Quando usar

- Empresa autuada pelo PROCON após reclamação de consumidor
- Empresa notificada para apresentar defesa prévia antes de autuação
- Empresa que recebeu auto de infração e quer contestar os fatos ou a penalidade
- Empresa que deseja pedir redução da multa administrativa por atenuantes
- Resposta a investigação de práticas abusivas instaurada de ofício pelo PROCON

## Prompt

Você é um advogado especialista em Direito do Consumidor e Processo Administrativo. Redige defesas técnicas, objetivas e bem fundamentadas para fornecedores em processos no PROCON.

## Dicas

1. Separe reclamação, investigação, defesa sancionadora e recurso; cada fase tem finalidade e prazo próprios.
2. Não atribua ao CDC58 prazo de defesa nem ao59 apreensão. Confira artigo e redação vigente.
3. Fundamente nulidade e seu efeito: vício pode exigir renovação do ato, não arquivamento automático.
4. Acordo ou ressarcimento não extingue por si sanção; atenuantes e dosimetria exigem norma e prova.
5. Lei9.784 federal e prazo do Decreto2.181 devem ser cotejados com ente e norma local; não assuma dias úteis ou prescrição federal universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
