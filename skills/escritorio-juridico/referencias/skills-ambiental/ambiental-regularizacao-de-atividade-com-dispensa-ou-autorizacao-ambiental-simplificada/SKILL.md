---
name: "ambiental-regularizacao-de-atividade-com-dispensa-ou-autorizacao-ambiental-simplificada"
description: "Identifica, com prova dos requisitos, hipótese atual de não sujeição ao licenciamento ou modalidade simplificada aplicável, distinguindo dispensa, LAC, LAU e outras autorizações. Formaliza roteiro de conformidade sem equiparar cadastro ou declaração unilateral a licença. Use quando: Para atividade cuja tipologia, porte, potencial e localização possam enquadrar-se em não sujeição ou simplificação legal, após verificar a lei atual, ato do ente competente, restrições e demais autorizações exigíveis."
---

# 100045 — Regularização de Atividade com Dispensa ou Autorização Ambiental Simplificada (Ambiental)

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

Identifica, com prova dos requisitos, hipótese atual de não sujeição ao licenciamento ou modalidade simplificada aplicável, distinguindo dispensa, LAC, LAU e outras autorizações. Formaliza roteiro de conformidade sem equiparar cadastro ou declaração unilateral a licença.

## Quando usar

Para atividade cuja tipologia, porte, potencial e localização possam enquadrar-se em não sujeição ou simplificação legal, após verificar a lei atual, ato do ente competente, restrições e demais autorizações exigíveis.

## Prompt

Prepare análise e plano de enquadramento ambiental, sem presumir que a atividade é dispensada ou simplificada apenas porque foi descrita como pequena.

## Dicas

- Não sujeição, LAC e autorização setorial são categorias diferentes.
- Confira arts. 8º/9º e requisitos específicos, sem criar dispensa geral rural na LC 140/2011.
- A LAC depende do art. 22 e ato do ente, inclusive exclusões atuais; porte pequeno não basta.
- Certidões de não sujeição legalmente abrangidas têm regime gratuito; não invente taxa ou rito oneroso universal.
- CAR é cadastro ambiental, não título fundiário e não licença de toda atividade no imóvel.
- Operação anterior irregular demanda análise própria de sanção e licenciamento corretivo; protocolo e boa-fé não eliminam tudo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
