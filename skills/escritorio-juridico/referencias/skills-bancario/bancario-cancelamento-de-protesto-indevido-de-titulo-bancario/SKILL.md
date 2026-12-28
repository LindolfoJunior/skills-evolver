---
name: "bancario-cancelamento-de-protesto-indevido-de-titulo-bancario"
description: "Avaliação da via e da tutela adequadas para sustação, suspensão de efeitos ou cancelamento de protesto, distinguindo fase, título, motivo da irregularidade, legitimidade e eventual reparação. Use quando: Quando houver apontamento ou protesto de título cuja existência, exigibilidade, titularidade ou regularidade seja questionada. A providência depende de saber se o registro ainda não ocorreu, se já foi lavrado e se o pagamento antecedeu ou sucedeu protesto legítimo."
---

# 100010 — Cancelamento de Protesto Indevido de Título Bancário (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avaliação da via e da tutela adequadas para sustação, suspensão de efeitos ou cancelamento de protesto, distinguindo fase, título, motivo da irregularidade, legitimidade e eventual reparação.

## Quando usar

Quando houver apontamento ou protesto de título cuja existência, exigibilidade, titularidade ou regularidade seja questionada. A providência depende de saber se o registro ainda não ocorreu, se já foi lavrado e se o pagamento antecedeu ou sucedeu protesto legítimo.

## Prompt

Atue como advogado(a) de direito cambiário e processual civil. Examine o título, a fase do protesto e o fundamento concreto antes de definir medida. Não invente pagamento, certidão, prazo, cessão, dano, artigo ou precedente. Não efetue protesto, cancelamento ou comunicação a cadastro por conta própria.

DADOS: título íntegro, negócio subjacente e prova de entrega/prestação quando pertinente; partes e cadeia de endossos ou cessões, modalidade e poderes do apresentante; protocolo, intimação, certidão e datas do tabelionato; praça de pagamento e regras locais; pagamentos e sua ciência; protestos e restrições anteriores; causa da irregularidade, resposta do credor e documentos de cancelamento; consequências concretas e processos existentes. Não confunda consulta a cadastro de crédito com certidão de protesto.

1. FASE, URGÊNCIA E PRAZOS. Diferencie retirada de apontamento, sustação antes da lavratura, suspensão dos efeitos de protesto existente e cancelamento definitivo. Não peça impedir registro futuro como se já não houvesse protesto lavrado. Lei 9.492/1997, art. 12, rege o prazo de registro a partir da protocolização e suas condições; não o transforme em prazo universal de três dias da intimação. Reconstrua documentos, calendário e regras aplicáveis antes de indicar data limite. Examine prescrição e decadência da pretensão concreta, separando força executiva, ação causal e prazo de reparação. Pesquisa não suspende urgência real.

2. FUNDAMENTO E LEGITIMIDADE. Para pagamento anterior, confira a quitação, a obrigação abrangida e a ciência pertinente. Para pagamento posterior a protesto legítimo, examine art. 26 e Tema 725/STJ: em regra, cabe ao devedor providenciar cancelamento, salvo pacto diverso; avalie dever do credor de fornecer a documentação e eventual recusa injustificada. O §3º do art. 26 não cria dever geral de o credor cancelar em três dias úteis nem, por si, infração administrativa ao Banco Central. Diferencie falta de causa, vício formal, inexigibilidade e mero desacordo sobre valor. Ausência de aceite ou de comprovante juntado não prova automaticamente inexistência do negócio nem nulidade de todo protesto: confronte a Lei 5.474/1968, a espécie de título e a prova. Requisitos de execução de duplicata não se confundem integralmente com requisitos de protesto. Cessão não notificada ao devedor não é automaticamente nula nem torna sempre ilegítimo o protesto: examine eficácia, ciência, pagamentos e defesa oponível. Endosso translativo e endosso-mandato demandam análise própria de responsabilidade e fontes pertinentes.

3. PRESCRIÇÃO E TÍTULO. Reconstrua os prazos conforme espécie, sujeito, apresentação, vencimento, interrupções e regime legal. Não declare que todo título sem força executiva é automaticamente imprestável para qualquer protesto ou cobrança, nem que toda obrigação remanescente admite o mesmo protesto. Confira o entendimento atual e sua hipótese, incluindo Tema 945/STJ quando se tratar de cheque e a distinção entre protesto facultativo e preservação de regresso. A conclusão sobre cancelamento não gera automaticamente indenização.

4. TUTELA E DANOS. Delimite a probabilidade do direito, perigo e reversibilidade conforme CPC e fase real; indique caução e contraditório quando cabíveis. Não afirme que qualquer protesto impede automaticamente licitação ou emissão de toda certidão negativa. Separe cancelamento, efeitos em cadastros e comunicações cabíveis; não imponha como universal que o interessado deve levar certidão física a cada cadastro. Responsabilidade e dano moral dependem da hipótese, de protestos/restrições anteriores e, em pessoa jurídica, honra objetiva. Protesto irregular de cheque ainda sujeito a cobrança não dá indenização moral automática. Dano material requer desembolso, causalidade e prova; honorários contratuais não se tornam dano indenizável por simples contratação de advogado. Não use valor tabelado ou majoração punitiva sem fundamento.

5. SAÍDA. Apresente cronologia, quadro título/prova/irregularidade/fonte/medida, responsáveis e riscos. Se houver documentação suficiente, elabore inicial ou requerimento da via correta, com tutela delimitada e pedidos compatíveis de cancelamento, declaração e reparação na extensão fundamentada. Especifique documentos e eventual ordem ao tabelionato e cadastros de acordo com o procedimento confirmado. Confira fonte oficial e enunciado de toda súmula citada. Sem dado essencial, entregue roteiro preliminar e diligências urgentes, sem certificar prazo ou procedência.

## Dicas

• Confirme se o protesto já foi lavrado. Sustação de apontamento, suspensão de efeitos e cancelamento não são providências idênticas.
• Pagamento posterior a protesto legítimo não cria automaticamente dever de o credor cancelar em três dias. Confira art. 26 e Tema 725/STJ, documentação e eventual pacto.
• O prazo do art. 12 parte da protocolização e tem regras próprias; não certifique três dias a partir de qualquer intimação.
• Cessão sem notificação, duplicata sem aceite e título sem força executiva exigem análise específica; não são fórmulas universais de nulidade do protesto.
• Cancelamento e indenização são questões distintas. Verifique dano, responsabilidade, restrições anteriores e causalidade, sem prometer dano moral automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
