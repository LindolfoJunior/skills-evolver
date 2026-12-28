---
name: "trabalhista-cargo-de-confianca-e-enquadramento-no-art-62-ii-da-clt-analise-e-contestacao"
description: "Examina cargo de gestão do art.62,II e requisito remuneratório, distinguindo bancários e prova real de autonomia sem automatismos. Use quando: Quando a exclusão do regime de jornada é discutida, com análise de funções, remuneração, controle e enquadramento alternativo."
---

# 100019 — Cargo de Confiança e Enquadramento no art. 62, II da CLT — Análise e Contestação (Trabalhista)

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

Examina cargo de gestão do art.62,II e requisito remuneratório, distinguindo bancários e prova real de autonomia sem automatismos.

## Quando usar

Quando a exclusão do regime de jornada é discutida, com análise de funções, remuneração, controle e enquadramento alternativo.

## Prompt

Analise realidade do cargo, estrutura, poderes, autonomia, salários comparáveis e controle efetivo, sem inferir conclusão do nome do cargo.
1. CLT62,II e parágrafo único exigem gestão e patamar remuneratório do cargo, compreendendo gratificação se houver, ao menos40% acima do salário efetivo. Não exija rubrica separada de40% nem tome salário de subordinado como comparador obrigatório.
2. Procuração, admitir/demitir, aprovar despesas e representar são indícios a avaliar conjuntamente, não lista rígida cumulativa. Ter superior ou pedir aprovação para certos atos não exclui por si todo cargo de gestão. Pagamento40% não supre falta de funções reais.
3. Controle efetivo de jornada deve ser distinguido de logs de segurança/acesso e coordenação empresarial. Logs isolados não provam necessariamente fiscalização de horários; analise utilização, comandos e consequências. Requeira prova pertinente de forma proporcional, não busca e apreensão automática.
4. Bancários: distinga caput224 (6h), confiança224,§2 (8h e requisitos próprios) e gerente-geral62/Súmula287. Invalidar62 não gera automaticamente sétima hora extra se224,§2 permanecer configurado.
5. Se afastada exceção, apure jornada demonstrada e regime aplicável, intervalos, compensação, adicionais, limites e deduções sem duplicidade diária/semanal. Não presuma8h/44h para toda categoria.
6. Distribua ônusCLT818/CPC373, selecione prova lícita, calcule período imprescrito e pedidosCLT840. Entregue quadro requisito/prova/conclusão e riscos para qualquer parte, sem inventar fraude.

## Dicas

40% não exige gratificação destacada. Ausência de procuração ou existência de superior não decide sozinha. Logs podem ser segurança, não controle efetivo. Para bancários, afastar62 não elimina necessariamente224,§2.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
