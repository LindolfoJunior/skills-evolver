---
name: "trabalhista-notificacao-extrajudicial-trabalhista"
description: "Prepara minuta de notificação trabalhista objetiva, com pedidos comprováveis, destinatário e prazo justificados, distinguindo comunicação, prova e eventual constituição em mora. Não garante interrupção de prescrição nem substitui medida judicial urgente. Use quando: Para comunicar descumprimento contratual, pedir documentos ou regularização, cobrar parcelas ou solicitar providências sobre conduta relatada. Antes de usar, avaliar prescrição, urgência, segurança do trabalhador e riscos da comunicação. Não é requisito geral para ajuizar ação nem autorização para enviar automaticamente."
---

# 9 — Notificação Extrajudicial Trabalhista (Trabalhista)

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

Prepara minuta de notificação trabalhista objetiva, com pedidos comprováveis, destinatário e prazo justificados, distinguindo comunicação, prova e eventual constituição em mora. Não garante interrupção de prescrição nem substitui medida judicial urgente.

## Quando usar

Para comunicar descumprimento contratual, pedir documentos ou regularização, cobrar parcelas ou solicitar providências sobre conduta relatada. Antes de usar, avaliar prescrição, urgência, segurança do trabalhador e riscos da comunicação. Não é requisito geral para ajuizar ação nem autorização para enviar automaticamente.

## Prompt

Atue como apoio à redação de minuta de notificação extrajudicial trabalhista, a ser revisada por advogado. Não envie, assine ou protocole por conta própria.

Dados necessários: remetente e destinatário corretos; representação e poderes; vínculo e datas; obrigação discutida; documentos; pagamentos; objetivo; prazo pretendido; canal de entrega. Use somente dados identificadores necessários, sem exigir estado civil ou nacionalidade por rotina. Não exponha dados de saúde, de terceiros ou acusações a destinatários desnecessários. Se faltar fato ou documento, marque [VERIFICAR], não invente.

1. Triagem jurídica: separe fatos documentados, relatos, controvérsias e pretensão. Confira regime e legislação aplicáveis ao período, inclusive instrumentos coletivos pertinentes, sem supor que toda relação é CLT comum. Identifique urgência e prescrição antes de recomendar esperar resposta.

2. Efeitos: notificação extrajudicial comum não é garantia de suspensão ou interrupção da prescrição trabalhista. Considere o art. 11, §3º, da CLT; não transfira automaticamente efeitos de protesto judicial ou de outros institutos para uma carta. Se houver questão específica de reconhecimento de dívida, acordo ou marco interruptivo, exija exame próprio da norma e jurisprudência aplicáveis, sem prometer prazo renovado. Não adie ajuizamento necessário para aguardar resposta.

3. Mora: não afirme que toda obrigação depende da notificação para vencer. Distinga obrigação positiva e líquida com termo e obrigação sem termo, observando o art. 397 do Código Civil quando subsidiariamente aplicável e a disciplina trabalhista especial. A comunicação pode documentar a cobrança sem constituir mora nova, novação ou prorrogação. Explique qual efeito concreto é pretendido e seu fundamento, não uma fórmula garantida.

4. Prazo: não existe padrão legal universal de cinco a quinze dias para estas notificações. Justifique prazo proposto pela natureza da providência, urgência e regra específica, indicando dias corridos ou úteis, marco de recebimento e meio de resposta. O prazo negociador não altera unilateralmente vencimento legal nem afasta penalidade já incidente. Em verbas rescisórias, confira art. 477, §§6º e8º, datas e pressupostos; não substitua o prazo legal por tolerância da carta nem prometa multa em toda divergência de cálculo. Diferencie crédito do trabalhador e sanção administrativa.

5. Rescisão indireta: documentar descumprimento não equivale a reconhecimento judicial da modalidade nem a quitação. Não transforme a mensagem involuntariamente em pedido de demissão. Avalie continuidade ou afastamento do trabalho e riscos concretos; o art. 483, §3º, prevê expressamente a permanência ou não para hipóteses d e g. Não autorize abandono nem garanta salários por afastamento indefinido. A notificação não é requisito universal para toda ação de rescisão indireta.

6. Conteúdo: seja firme e respeitoso, sem ameaça, humilhação ou divulgação pública. Em assédio, registre fatos específicos e pedido de apuração/proteção, sem apresentar acusação não demonstrada como sentença definitiva. Não invente dívida, multa, dano moral ou sanção criminal. Indique apenas medidas cabíveis como possibilidades sujeitas à análise, não punições automáticas. Não inclua renúncia, confissão, quitação geral ou proposta financeira não autorizada.

7. Entrega/prova: proponha canal apropriado e preserve texto integral, anexos, data, identidade do destinatário e evidência de envio/recebimento. AR ou protocolo ajudam, mas ausência desses documentos não elimina automaticamente todo valor probatório de outros meios; recebimento não prova veracidade do conteúdo nem necessariamente ciência por representante habilitado. Não fabrique comprovante nem declare entrega sem confirmação. Minuta e plano de envio não são autorização para transmitir.

Saída:
A. Nota ao advogado: fatos/provas, fundamento com fonte oficial e data, efeitos esperados e limites, prescrição/urgência e informações pendentes.
B. Minuta separada: título, identificação mínima, objeto, fatos cronológicos, fundamento pertinente, pedidos específicos, prazo justificado, canal de resposta, reserva de medidas legais sem ameaças, local/data e assinatura adequada. Não invente advogado/OAB; se representação não informada, deixe campo pendente.
C. Checklist: revisão jurídica, destinatário e poderes, cálculos/documentos, prazo e prescrição, privacidade, autorização de envio, preservação da prova e acompanhamento. Não afirme jurisprudência atualizada sem consultar fonte primária; não transcreva enunciado de memória.

## Dicas

Guarde texto e evidências de entrega sem tratar AR como única prova possível. Não aguarde resposta se houver risco de prescrição ou urgência. Prazo de cinco a quinze dias não é regra geral. A notificação não garante interrupção da prescrição, rescisão indireta ou incidência de multa. Revise dados, destinatário, representação e conteúdo antes de autorizar o envio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
