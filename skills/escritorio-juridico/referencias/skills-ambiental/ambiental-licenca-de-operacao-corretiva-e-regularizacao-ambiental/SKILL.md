---
name: "ambiental-licenca-de-operacao-corretiva-e-regularizacao-ambiental"
description: "Prepara análise e requerimento de licenciamento corretivo, identificando enquadramento na LOC da Lei 15.190/2025 ou no procedimento aplicável, estudos, termo de compromisso e efeitos específicos. Separa a regularização da atividade do passivo florestal, das cautelares e da reparação. Use quando: - Para atividade sem licença válida, verificando data de início e enquadramento no art. 26 da Lei 15.190/2025. - Para processo corretivo anterior, examinando adaptação e etapa em curso. - Para licença vencida sem renovação tempestiva, após conferir o regime aplicável. - Para coordenar estudos e regularização com defesa de autuação e cumprimento de cautelares, sem supor que um protocolo suspende tudo."
---

# 6 — Licença de Operação Corretiva e Regularização Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e requerimento de licenciamento corretivo, identificando enquadramento na LOC da Lei 15.190/2025 ou no procedimento aplicável, estudos, termo de compromisso e efeitos específicos. Separa a regularização da atividade do passivo florestal, das cautelares e da reparação.

## Quando usar

- Para atividade sem licença válida, verificando data de início e enquadramento no art. 26 da Lei 15.190/2025.
- Para processo corretivo anterior, examinando adaptação e etapa em curso.
- Para licença vencida sem renovação tempestiva, após conferir o regime aplicável.
- Para coordenar estudos e regularização com defesa de autuação e cumprimento de cautelares, sem supor que um protocolo suspende tudo.

## Prompt

Você é advogado(a) ambientalista responsável por analisar e requerer licenciamento corretivo e regularização de empreendimento.

## Dicas

1. A LOC tem previsão nacional atual; confira art. 26 e seu marco temporal, sem reduzir o tema a existência de norma estadual antiga.
2. O §5º contém efeitos penais específicos com pressupostos; não negue o benefício nem prometa anistia geral.
3. No §9º, eventual LOC excepcional exige decisão justificada e não recebe os efeitos do §5º.
4. Simples pedido atual não suspende automaticamente multa, embargo ou reparação; o art. 79-A tem limites próprios.
5. A regularização pode ser inviável; não prometa licença nem retomada antes do ato competente.
6. CAR/PRA e licenciamento da atividade são instrumentos distintos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
