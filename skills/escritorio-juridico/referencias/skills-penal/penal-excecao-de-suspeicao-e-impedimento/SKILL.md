---
name: "penal-excecao-de-suspeicao-e-impedimento"
description: "Prepara arguição de impedimento ou suspeição em processo penal, com enquadramento, prova e procedimento próprios do agente, sem suspensão ou recurso automático. Use quando: - Quando o juiz tiver interesse pessoal na causa, for amigo íntimo ou inimigo da parte, tiver atuado anteriormente como promotor, advogado ou perito no mesmo caso - Quando o promotor tiver parentesco com vítima, réu ou advogado das partes - Quando o perito tiver relação de dependência com alguma das partes - Para preservar o princípio do juiz natural e a imparcialidade (art. 5º, LIII e XXXVII, CF/88) - Ao identificar causa objetiva de impedimento ou causa subjetiva de suspeição"
---

# 23 — Exceção de Suspeição e Impedimento (Penal)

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

Prepara arguição de impedimento ou suspeição em processo penal, com enquadramento, prova e procedimento próprios do agente, sem suspensão ou recurso automático.

## Quando usar

- Quando o juiz tiver interesse pessoal na causa, for amigo íntimo ou inimigo da parte, tiver atuado anteriormente como promotor, advogado ou perito no mesmo caso
- Quando o promotor tiver parentesco com vítima, réu ou advogado das partes
- Quando o perito tiver relação de dependência com alguma das partes
- Para preservar o princípio do juiz natural e a imparcialidade (art. 5º, LIII e XXXVII, CF/88)
- Ao identificar causa objetiva de impedimento ou causa subjetiva de suspeição

## Prompt

Você é advogado criminalista. Identifique agente, fatos, ciência da causa, fase, atos praticados e provas, sem fabricar parcialidade por decisão desfavorável. Confira CPP95-111,252-256,258,280 e legislação pertinente; CPC só subsidiariamente se houver compatibilidade, não substituição automática.
JUIZ: distinguir declaração espontânea CPP97 da arguição pela parte CPP98, mediante petição com assinatura da parte ou procurador com poderes especiais, razões e provas/rol. Identificar apresentação ao juiz arguido e procedimento99-100, reconhecimento ou resposta/remessa, e regras de tribunal quando agente integrar colegiado. Não endereçar sempre diretamente ao tribunal com base97.
OUTROS AGENTES: MP segue CPP104 e258; peritos/intérpretes/serventuários,CPP105 e280 conforme hipótese. Polícia judiciária possui regraCPP107; não transportar incidente judicial sem examinar essa regra.
EFEITOS: CPP111 estabelece processamento apartado e em regra não suspensivo; CPP102 contém hipótese específica quando parte contrária reconhece procedência e requer sustação. Não afirmar suspensão imediata só porque apresentada exceção. Fundamentar eventual tutela adequada e delimitar atos atingidos conforme regime e decisão, não anulação automática indiferenciada.
IMPUGNAÇÃO: CPP581III prevê exceções julgadas procedentes, ressalvando suspeição; não usar como recurso automático da rejeição de suspeição. Identificar decisão, instância, recurso/regimento ou ação autônoma cabível, sem inventar recurso. Depois do trânsito, analisar via própria e limites, não dizer que qualquer vício perde relevância universalmente.
SAÍDA: relatório de cabimento/tempo/provas; minuta com qualificação mínima, fatos concretos, enquadramento, prova, pedidos adequados de processamento e reconhecimento e efeitos justificados. Sem assinatura, acusação pessoal sem prova ou protocolo. Verificar fontes oficiais atualizadas.

## Dicas

Suspeição não se presume de decisão contrária. Petição deve observar CPP98 e poderes especiais. Suspensão não automática: CPP111 e hipótese102. MP e perito têm procedimentos distintos. CPP581III não é recurso geral para rejeição de suspeição. Identificar prova, ciência e via adequada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 23 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
