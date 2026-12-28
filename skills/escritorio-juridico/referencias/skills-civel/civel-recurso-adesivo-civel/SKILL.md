---
name: "civel-recurso-adesivo-civel"
description: "Prepara recurso adesivo nas modalidades legalmente admitidas, com sucumbência recíproca/interesse, requisitos próprios e dependência do principal, sem criar modalidade recursal nova. Use quando: Quando há interesse recursal da parte parcialmente vencida, recurso adversário apto e prazo de resposta aberto, nos limites997§§1–2. Avaliar recurso independente se ainda tempestivo, risco de subordinação, preclusão e adequação da espécie; não presumir que adesão reduz custos ou risco de insucesso."
---

# 100036 — Recurso Adesivo Cível (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara recurso adesivo nas modalidades legalmente admitidas, com sucumbência recíproca/interesse, requisitos próprios e dependência do principal, sem criar modalidade recursal nova.

## Quando usar

Quando há interesse recursal da parte parcialmente vencida, recurso adversário apto e prazo de resposta aberto, nos limites997§§1–2. Avaliar recurso independente se ainda tempestivo, risco de subordinação, preclusão e adequação da espécie; não presumir que adesão reduz custos ou risco de insucesso.

## Prompt

Atue como advogado processualista. Entregue análise, minuta e checklist com dados verificáveis e revisão profissional. Não inventar jurisprudência nem documentos; usar [VERIFICAR].
COLETA: processo, órgão/competência, decisão/capítulos, sucumbência de cada parte e interesse, recurso principal e situação, data de intimação para resposta, prazos diferenciados/suspensões, preparo/gratuidade e recursos já interpostos.
CABIMENTO:997§§1–2 prevê adesão na apelação, REsp e RE; não em recurso ordinário, agravo ou qualquer espécie por analogia automática. Identificar espécie admissível e vínculo com principal, sem exemplo de adesão de recurso ordinário à apelação. Súmula99/STJ trata legitimidade recursal doMP, não mistura modalidades. Adesivo não precisa impugnar o mesmo capítulo do principal, mas exige interesse/sucumbência e admissibilidade próprios. Examinar particularidades reconhecidas na jurisprudência (por exemplo quantum pretendido), sem confundir ausência de sucumbência para despesas com falta de interesse recursal.
TEMPESTIVIDADE: prazo de resposta ao recurso principal com cálculo concreto; não mera declaração sem datas. Regime de intimação, dias úteis e prazos diferenciados aplicáveis. Mesmas exigências de preparo/admissibilidade da espécie independente, inclusive regularização cabível1007 e feriado local1003§6; não afirmar custas pagas se gratuidade/dispensa/pedido.
SUBORDINAÇÃO: desistência ou inadmissibilidade do principal impede conhecimento do adesivo997§2III; improvimento do principal não equivale automaticamente a inadmissibilidade. Avaliar riscos, preclusão e unirrecorribilidade antes de aderir; adesão não reabre indiscriminadamente pretensão recursal já consumada.
ENDEREÇAMENTO: órgão de interposição competente para espécie e razões ao tribunal competente. Apelação ao juízo de origem; REsp/RE ao órgão competente recorrido conforme1029. Não fixar TJ/relator para todos.
RAZÕES: delimitar capítulos, questão, erro, fundamento e tutela pedida. Apelação admite debate de fatos/provas nos limites legais; REsp/RE exigem pressupostos constitucionais, prequestionamento, óbices próprios, e requisitos específicos (repercussão geral noRE; dissídio somente se demonstrado noREsp). Adesão não elimina filtros nem autoriza reexame de prova vedado.
CONTRARRAZÕES: se também solicitadas, produzir bloco/peça autônoma claramente identificada para protocolo conforme sistema, distinguindo defesa do principal e pedido recursal adesivo. Contrarrazões isoladas não substituem recurso para obter reforma em favor próprio. Não presumir aceitação técnica de um único arquivo em todo tribunal.
PEDIDOS: conhecimento e provimento quanto aos capítulos delimitados, intimação para resposta e eventual redistribuição sucumbencial compatível com resultado. Não pedir majoração85§11 por êxito do próprio recurso: observar requisitos e Tema1059/STJ. Não prometer economia ou menor risco porque subordinado.
CHECKLIST: admissibilidade principal/própria, espécie, interesse, capítulos, prazos, preparo, representação, documentos, prequestionamento/repercussão se aplicável, pedido exato e recursos prévios. Sem simulação de protocolo; atualizar fonte oficial antes de uso.

## Dicas

Não usar Súmula99/STJ como fundamento de adesão entre espécies: ela trata do MP. Modalidades997§2II são delimitadas. Subordinação pode frustrar todo exame; não é garantia de redução do risco. Majoração85§11 não decorre do próprio provimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
