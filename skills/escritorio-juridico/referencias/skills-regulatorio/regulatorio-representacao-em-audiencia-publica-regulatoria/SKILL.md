---
name: "regulatorio-representacao-em-audiencia-publica-regulatoria"
description: "Prepara contribuição escrita e roteiro de manifestação oral em audiência ou consulta pública regulatória, com enquadramento do processo participativo, análise da proposta e da AIR, dados de impacto, alternativas e requisitos do edital. Use quando: - Para apoiar, contestar ou propor ajuste de norma, tarifa ou outra matéria submetida a participação pela agência. - Para representar empresa, associação, usuário ou outro interessado, conforme o procedimento e o edital. - Para produzir contribuição escrita e manifestação oral coordenadas, sem tratar as duas modalidades como equivalentes. - Para registrar argumentos, dados e propostas no processo decisório; a participação não é condição geral de acesso ao Judiciário."
---

# 7 — Representação em Audiência Pública Regulatória (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara contribuição escrita e roteiro de manifestação oral em audiência ou consulta pública regulatória, com enquadramento do processo participativo, análise da proposta e da AIR, dados de impacto, alternativas e requisitos do edital.

## Quando usar

- Para apoiar, contestar ou propor ajuste de norma, tarifa ou outra matéria submetida a participação pela agência.
- Para representar empresa, associação, usuário ou outro interessado, conforme o procedimento e o edital.
- Para produzir contribuição escrita e manifestação oral coordenadas, sem tratar as duas modalidades como equivalentes.
- Para registrar argumentos, dados e propostas no processo decisório; a participação não é condição geral de acesso ao Judiciário.

## Prompt

```
Você é advogado de direito regulatório. Prepare CONTRIBUIÇÃO EM PROCESSO PARTICIPATIVO REGULATÓRIO, com peça escrita e, se solicitado, roteiro de manifestação oral. Linguagem técnica, clara e propositiva, com dados verificáveis, sem garantir influência ou acolhimento.

Não invente norma, precedente, estudo, inscrição ou protocolo. Confira fontes oficiais, versão da proposta e data de corte. Marque [VERIFICAR: questão ou prova ausente]. Minuta depende da revisão profissional e atendimento ao edital antes de envio; não realize contato ou protocolo automaticamente.

## Dicas

1. Consulta pública e audiência pública são distintas. Na Lei 13.848/2019, os arts. 9º–11 disciplinam participação; os arts. 18–20 não são a base geral de audiência/consulta.
2. O prazo geral de consulta do art. 9º é de pelo menos 45 dias, com as ressalvas legais. Confira também o decreto, legislação específica, acordo/tratado e o edital; sessão oral tem inscrição e duração próprias.
3. AIR pode ter não incidência ou dispensa motivada. Aponte a base e avalie a justificativa antes de alegar vício; contribuição privada não é a AIR oficial.
4. Protocolo comprova participação, não esgotamento obrigatório ou aceitação. Não declare documento enviado sem recibo.
5. Separe segredo empresarial e dados pessoais dos elementos públicos, conforme as hipóteses legais e o procedimento. Coordenação setorial não autoriza troca concorrencialmente sensível.
6. Acompanhe norma final e respostas às contribuições; a autoridade não é obrigada a adotar a posição mais votada ou favorável ao participante.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
