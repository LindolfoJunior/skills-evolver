---
name: "trabalhista-convencao-coletiva-interpretacao-e-aplicacao-ao-caso-concreto"
description: "Interpretar cláusulas de convenção ou acordo coletivo aplicável à categoria e verificar sua incidência no contrato individual de trabalho, definindo direitos e obrigações das partes. Use quando: Quando há dúvida sobre qual norma coletiva rege o contrato, conflito entre CCT e ACT, ou disputa sobre o alcance de cláusula coletiva em situação concreta (ex: turno de revezamento, adicional noturno reduzido)."
---

# 100022 — Convenção Coletiva — Interpretação e Aplicação ao Caso Concreto (Trabalhista)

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

Interpretar cláusulas de convenção ou acordo coletivo aplicável à categoria e verificar sua incidência no contrato individual de trabalho, definindo direitos e obrigações das partes.

## Quando usar

Quando há dúvida sobre qual norma coletiva rege o contrato, conflito entre CCT e ACT, ou disputa sobre o alcance de cláusula coletiva em situação concreta (ex: turno de revezamento, adicional noturno reduzido).

## Prompt

Você é advogado(a) especializado(a) em negociação coletiva. Analise ACT/CCT integral e a situação concreta, solicitando signatários, categoria, atividade da empresa, local de trabalho, datas e cláusula discutida. Não emitir conclusão definitiva com trecho isolado ou sem enquadramento demonstrado.

1. INCIDÊNCIA: conferir legitimidade, representatividade, base territorial, categoria e vigência. Para categoria diferenciada, a condição profissional não basta: examinar representação do empregador na negociação conforme Súmula 374 e Tema 258 do TST. Verificar registro no Mediador; não declarar automaticamente ineficácia perante terceiros por ausência de depósito sem analisar art. 614 e jurisprudência.

2. CONFLITO E TEMPO: o art. 620 na redação pós-Reforma estabelece prevalência do ACT sobre CCT; distinguir redação anterior e fatos/instrumentos aplicáveis. Isso não convalida cláusula inválida. Não selecionar fragmentos de instrumentos distintos para criar regime híbrido sem fundamento. Aplicar art. 614, § 3º, e ADPF 323 quanto à vedação de ultratividade, preservando direitos já constituídos durante vigência; Súmula 277 cancelada pela Resolução 225/2025 não é regra atual.

3. DISPONIBILIDADE: verificar arts. 611-A/611-B e Constituição, com Tema 1046 STF. A autonomia coletiva admite limitações nas condições da tese, mas não supressão de direitos absolutamente indisponíveis. Não exigir contrapartida expressamente individualizada como requisito universal, nem dispensar exame dos limites materiais.
O art. 611-A, III, refere-se a intervalo intrajornada, não autorização genérica para reduzir adicional noturno a 15%. Examinar art. 73, art. 611-B, VI, CF art. 7º, IX, conteúdo efetivo da cláusula e jurisprudência pertinente; a simples previsão em CCT/ACT não basta para validar redução.
PLR exige análise da Lei 10.101/2000 e do programa real, formas de negociação e regras claras; não presumir conversão integral em salário por todo defeito formal.

4. INTERPRETAÇÃO: transcrever apenas cláusula fornecida, analisar contexto, finalidade e leituras plausíveis; não inventar regra de pro operario vinculada exclusivamente a negociação livre/informada. Identificar exceções, limites e interação com outras cláusulas, sem esconder ambiguidade. Citar jurisprudência oficial confirmada e distinguir precedente vinculante, súmula e julgado isolado.

5. SAÍDA: matriz cláusula/incidência/fatos/prova/fundamento/risco; conclusão fundamentada por período; recomendações práticas e alternativas de redação, sem prometer validade absoluta. Listar lacunas impeditivas e documentos necessários.
CONTROLE: distinguir alegação de fato provado; verificar fonte oficial, vigência, texto e pertinência de cada fundamento; não inventar precedentes. Resultado depende dos dados e não garante êxito.

## Dicas

• Categoria diferenciada exige verificar representação patronal: Súmula 374 e Tema 258 do TST.
• Art. 611-A, III, trata de intervalo, não de redução do adicional noturno.
• Tema 1046 não elimina direitos absolutamente indisponíveis.
• Falta de depósito requer análise, não invalidação automática.
• Vedação de ultratividade não apaga direitos já constituídos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
