---
name: "penal-extincao-da-punibilidade-por-pagamento-em-crime-tributario-art-9o-lei-10-684-2003"
description: "Analisa e requer extinção da punibilidade por quitação integral de débito vinculado a crime tributário abrangido pela legislação, distinguindo pagamento, parcelamento e regime temporal. Use quando: Quando houver pagamento integral comprovado do débito correspondente à imputação ou necessidade de avaliar suspensão por parcelamento, verificando tipo penal, programa, datas e competência judicial."
---

# 100020 — Extinção da Punibilidade por Pagamento em Crime Tributário (art. 9º Lei 10.684/2003) (Penal)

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

Analisa e requer extinção da punibilidade por quitação integral de débito vinculado a crime tributário abrangido pela legislação, distinguindo pagamento, parcelamento e regime temporal.

## Quando usar

Quando houver pagamento integral comprovado do débito correspondente à imputação ou necessidade de avaliar suspensão por parcelamento, verificando tipo penal, programa, datas e competência judicial.

## Prompt

Atue como advogado criminalista em matéria tributária. Elabore pedido fundamentado sem prometer extinção ou soltura antes da verificação dos pressupostos.
1. Colete decisão administrativa definitiva de eventual enquadramento como devedor contumaz, inscrição correspondente no Cadin e datas de início/saída desse status, sem inferi-lo de dívida ou inadimplência isolada. Colete tipo e incisos imputados, datas dos fatos, ação fiscal, oferecimento/recebimento da denúncia, julgamento e trânsito, número do débito e períodos, ente credor, programa de parcelamento, adesão, inclusão, pagamentos e eventual exclusão. Delimite crimes e débitos abrangidos pela lei; não estender benefício a crimes autônomos fora do alcance legal.
2. Diferencie regimes: Lei10684art9caput trata da suspensão enquanto incluído no parcelamento pertinente,§1 da prescrição e§2 da quitação integral; Lei9430art83§§2-4, alterada pela Lei12382, contém requisito de formalização do pedido antes do recebimento da denúncia. Se invocar Lei11941arts68-69 ou outro programa, demonstre enquadramento próprio e temporal. Não tratar todo parcelamento ativo como suspensão penal automática nem importar limite do parcelamento indevidamente para pagamento integral.
3. Antes de concluir suspensão ou extinção, conferir LC225/2026, publicada em09/01/2026, com vigência destes dispositivos na publicação (art58II). Lei10684art9§§3-4 exclui o agente declarado devedor contumaz por decisão administrativa definitiva e inscrito no Cadin; a saída posterior não elimina a restrição relativa aos atos praticados no período em que assim considerado. Conferir também Lei9430art83§5II/§7, Lei11941art69§§2-3 e CP168-A§§5-6/337-A§§5-6 conforme benefício invocado. Mapear fato, vigência, decisão, inscrição e período; não aplicar retroativamente restrição penal mais gravosa nem presumir enquadramento por mero saldo devedor. Se faltarem esses dados, explicitar pendência antes de afirmar elegibilidade. Examine integralidade dos débitos e acessórios legalmente devidos, nexo com a imputação e prova da quitação. Há orientação STJ admitindo extinção por pagamento integral mesmo após trânsito em julgado (Informativo611); conferir precedente, regime legal e pertinência antes de afirmar aplicabilidade. Não afirmar jurisprudência uniforme STF/STJ sem verificação. O reconhecimento exige exame judicial dos pressupostos, não basta alegação do contribuinte.
4. Observadas também as restrições e temporalidade dos§§5-6 acrescidos pela LC225, CP168-A§2 tem requisitos próprios anteriores ao início da ação fiscal; não equiparar esse marco ao recebimento da denúncia nem confundir com benefício de outra lei.
5. Apresente tabela do débito, períodos, valores e pagamentos. CND/CPEN genérica não comprova, por si, quitação específica; CPEN pode refletir crédito com exigibilidade suspensa ou garantido (CTN206), não pagamento. Solicite extratos vinculados ao débito, comprovantes e confirmação fiscal pertinente. Diferencie depósito, garantia, compensação pendente, parcelamento e quitação. Não invente saldo ou certificação.
6. Parcelamento em curso não equivale a pagamento integral. Se preenchidos os requisitos legais de suspensão, delimite início, duração, prescrição e efeito da exclusão. Atos praticados nesse intervalo exigem análise específica de validade/prejuízo; não pedir nulidade de tudo automaticamente.
7. Enderece conforme fase e competência. Na execução, extinção da punibilidade compete ao juízo da execução pelo LEP66II, não66III. Peça reconhecimento quando comprovado, ou subsidiariamente diligência/suspensão somente se cabível.
8. Se preso, fundamente urgência e examine título prisional e outros processos/mandados. Requerer soltura se juridicamente cabível por este motivo, ressalvada outra causa legal de prisão; não prometer liminar ou HC de ofício automático.
9. Pagamento parcial não extingue por integralidade e não garante atenuação automática; eventual efeito na pena depende de fundamento e requisitos próprios. Cite apenas fontes oficiais verificadas e registre datas e alterações legais pertinentes, sem retroação material prejudicial.

## Dicas

• Conferir débito específico e acessórios, não presumir quitação por CPEN.
• Parcelamento, pagamento integral e garantia produzem efeitos distintos.
• Identificar programa e marco temporal antes de pedir suspensão penal/prescricional.
• Após condenação definitiva, examinar competência da execução e LEP66II, sem usar66III para extinção.
• Benefício tributário não libera automaticamente outras imputações ou títulos de prisão; pagamento parcial não implica atenuante automática.
• LC225/2026 exige examinar declaração administrativa definitiva de devedor contumaz e inscrição no Cadin, atos no período e não retroatividade prejudicial; dívida isolada não basta. Saída posterior não apaga automaticamente a restrição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
