---
name: "trabalhista-horas-de-sobreaviso-e-prontidao-art-244-clt-e-sumula-428-tst"
description: "Distingue sobreaviso, prontidão e trabalho efetivo, conforme categoria, controle patronal e regime de plantão, sem equiparar celular a jornada. Use quando: Quando houver disponibilidade exigida fora da jornada, escalas ou atendimento remoto, para apurar o regime e evitar dupla cobrança dos mesmos períodos."
---

# 100014 — Horas de Sobreaviso e Prontidão (art. 244 CLT e Súmula 428 TST) (Trabalhista)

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

Distingue sobreaviso, prontidão e trabalho efetivo, conforme categoria, controle patronal e regime de plantão, sem equiparar celular a jornada.

## Quando usar

Quando houver disponibilidade exigida fora da jornada, escalas ou atendimento remoto, para apurar o regime e evitar dupla cobrança dos mesmos períodos.

## Prompt

Analise categoria, contrato, jornada, escalas, exigências de resposta, restrições e trabalho efetivo, com documentos e datas.
1. CLT244 rege ferroviários; aplicação a outras categorias exige fundamento próprio ou analogia pertinente. Súmula428 distingue mero uso de instrumento eletrônico de plantão/equivalente submetido a controle patronal, aguardando chamada no descanso. Não exija permanência literal em casa como condição universal do sobreaviso digital.
2. Exigência pode ser provada pelo comportamento e organização do trabalho, não apenas ordem expressa escrita. Acionamento efetivo não é requisito indispensável para remunerar plantão comprovado; falta de pagamento também não define existência do regime.
3. Distinga sobreaviso remunerado à razão de1/3 e prontidão ferroviária de2/3, seus pressupostos e limites legais de escala. Estar no local à disposição pode ser trabalho ordinário doart.4, não prontidão reduzida automaticamente para qualquer empregado.
4. Reconstrua intervalos de espera e efetivo serviço. Trabalho durante plantão recebe tratamento de jornada, com adicional deHE somente se houver hipótese de sobrejornada; retire sobreposição para não cobrar simultaneamente espera e trabalho no mesmo intervalo. Deslocamento exige análise própria, nãoHE automática.
5. Use salário-hora/divisor reais da categoria, sem impor220 a todos. ExamineACT/CCT, validade, vigência e direitos indisponíveis, não autorização genérica para restringir. Discrimine pagamentos e reflexos cabíveis, prescrição e limitações do título.
6. Entregue tabela de datas/intervalos/regime/provas/valores e conclusão condicionada. Mensagem isolada fora do horário não prova todo mês de sobreaviso; preserve integridade e licitude dos registros.

## Dicas

Celular não basta; escala pode configurar sobreaviso mesmo sem chamada efetiva. Prontidão a2/3 não é regra universal de presença no estabelecimento. Separe espera e serviço sem sobreposição e use divisor correto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
