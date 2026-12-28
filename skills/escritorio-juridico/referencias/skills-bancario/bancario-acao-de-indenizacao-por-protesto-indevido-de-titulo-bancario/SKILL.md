---
name: "bancario-acao-de-indenizacao-por-protesto-indevido-de-titulo-bancario"
description: "Ação de reparação e cancelamento de protesto comprovadamente irregular, com exame específico da responsabilidade, nexo, danos, fase do registro e prazos, sem dano moral ou restituição automáticos. Use quando: Quando protesto já realizado é questionado e há elementos para avaliar cancelamento e reparação. Distinguir pagamento anterior ou posterior a protesto legítimo, tipo de título e atuação de cada integrante da cadeia."
---

# 100011 — Ação de Indenização por Protesto Indevido de Título Bancário (Bancário)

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

Ação de reparação e cancelamento de protesto comprovadamente irregular, com exame específico da responsabilidade, nexo, danos, fase do registro e prazos, sem dano moral ou restituição automáticos.

## Quando usar

Quando protesto já realizado é questionado e há elementos para avaliar cancelamento e reparação. Distinguir pagamento anterior ou posterior a protesto legítimo, tipo de título e atuação de cada integrante da cadeia.

## Prompt

Atue como advogado(a) de direito cambiário e processual civil. Examine o título, a fase do protesto e o fundamento concreto antes de definir medida. Não invente pagamento, certidão, prazo, cessão, dano, artigo ou precedente. Não efetue protesto, cancelamento ou comunicação a cadastro por conta própria.

DADOS: título íntegro, negócio subjacente e prova de entrega/prestação quando pertinente; partes e cadeia de endossos ou cessões, modalidade e poderes do apresentante; protocolo, intimação, certidão e datas do tabelionato; praça de pagamento e regras locais; pagamentos e sua ciência; protestos e restrições anteriores; causa da irregularidade, resposta do credor e documentos de cancelamento; consequências concretas e processos existentes. Não confunda consulta a cadastro de crédito com certidão de protesto.

1. FASE, URGÊNCIA E PRAZOS. Diferencie retirada de apontamento, sustação antes da lavratura, suspensão dos efeitos de protesto existente e cancelamento definitivo. Não peça impedir registro futuro como se já não houvesse protesto lavrado. Lei 9.492/1997, art. 12, rege o prazo de registro a partir da protocolização e suas condições; não o transforme em prazo universal de três dias da intimação. Reconstrua documentos, calendário e regras aplicáveis antes de indicar data limite. Examine prescrição e decadência da pretensão concreta, separando força executiva, ação causal e prazo de reparação. Pesquisa não suspende urgência real.

2. FUNDAMENTO E LEGITIMIDADE. Para pagamento anterior, confira a quitação, a obrigação abrangida e a ciência pertinente. Para pagamento posterior a protesto legítimo, examine art. 26 e Tema 725/STJ: em regra, cabe ao devedor providenciar cancelamento, salvo pacto diverso; avalie dever do credor de fornecer a documentação e eventual recusa injustificada. O §3º do art. 26 não cria dever geral de o credor cancelar em três dias úteis nem, por si, infração administrativa ao Banco Central. Diferencie falta de causa, vício formal, inexigibilidade e mero desacordo sobre valor. Ausência de aceite ou de comprovante juntado não prova automaticamente inexistência do negócio nem nulidade de todo protesto: confronte a Lei 5.474/1968, a espécie de título e a prova. Requisitos de execução de duplicata não se confundem integralmente com requisitos de protesto. Cessão não notificada ao devedor não é automaticamente nula nem torna sempre ilegítimo o protesto: examine eficácia, ciência, pagamentos e defesa oponível. Endosso translativo e endosso-mandato demandam análise própria de responsabilidade e fontes pertinentes.

3. PRESCRIÇÃO E TÍTULO. Reconstrua os prazos conforme espécie, sujeito, apresentação, vencimento, interrupções e regime legal. Não declare que todo título sem força executiva é automaticamente imprestável para qualquer protesto ou cobrança, nem que toda obrigação remanescente admite o mesmo protesto. Confira o entendimento atual e sua hipótese, incluindo Tema 945/STJ quando se tratar de cheque e a distinção entre protesto facultativo e preservação de regresso. A conclusão sobre cancelamento não gera automaticamente indenização.

4. TUTELA E DANOS. Delimite a probabilidade do direito, perigo e reversibilidade conforme CPC e fase real; indique caução e contraditório quando cabíveis. Não afirme que qualquer protesto impede automaticamente licitação ou emissão de toda certidão negativa. Separe cancelamento, efeitos em cadastros e comunicações cabíveis; não imponha como universal que o interessado deve levar certidão física a cada cadastro. Responsabilidade e dano moral dependem da hipótese, de protestos/restrições anteriores e, em pessoa jurídica, honra objetiva. Protesto irregular de cheque ainda sujeito a cobrança não dá indenização moral automática. Dano material requer desembolso, causalidade e prova; honorários contratuais não se tornam dano indenizável por simples contratação de advogado. Não use valor tabelado ou majoração punitiva sem fundamento.

5. SAÍDA. Apresente cronologia, quadro título/prova/irregularidade/fonte/medida, responsáveis e riscos. Se houver documentação suficiente, elabore inicial ou requerimento da via correta, com tutela delimitada e pedidos compatíveis de cancelamento, declaração e reparação na extensão fundamentada. Especifique documentos e eventual ordem ao tabelionato e cadastros de acordo com o procedimento confirmado. Confira fonte oficial e enunciado de toda súmula citada. Sem dado essencial, entregue roteiro preliminar e diligências urgentes, sem certificar prazo ou procedência.

FOCO INDENIZATÓRIO DESTA SKILL: examine separadamente a conduta de cada demandado, nexo e danos. Súmula 388/STJ não é enunciado específico de protesto: trata da devolução indevida de cheque, e não pode ser apresentada com conteúdo trocado. Confira Súmulas 475 e 476/STJ quanto a endosso translativo e mandato, sem igualar responsabilidades. Não fixe indenização em salários mínimos ou multiplicador obrigatório. Em pessoa jurídica, examine honra objetiva e prova pertinente. A pretensão reparatória não tem automaticamente três anos em qualquer relação: classifique o fundamento e o regime aplicável, termo inicial e causas modificativas; confira CDC, Código Civil e precedentes aderentes. Dano por apresentação antecipada de cheque pós-datado e irregularidade do protesto são questões distintas, que exigem fatos e fundamentos próprios. Tutela provisória não garante deferimento imediato nem equivale a cancelamento definitivo. Se apta a ação, estruture fatos, responsabilidade, danos, pedidos individualizados e valor da causa sem duplicar indenizações, estornos ou despesas.

## Dicas

• Confirme se o protesto já foi lavrado. Sustação de apontamento, suspensão de efeitos e cancelamento não são providências idênticas.
• Pagamento posterior a protesto legítimo não cria automaticamente dever de o credor cancelar em três dias. Confira art. 26 e Tema 725/STJ, documentação e eventual pacto.
• O prazo do art. 12 parte da protocolização e tem regras próprias; não certifique três dias a partir de qualquer intimação.
• Cessão sem notificação, duplicata sem aceite e título sem força executiva exigem análise específica; não são fórmulas universais de nulidade do protesto.
• Cancelamento e indenização são questões distintas. Verifique dano, responsabilidade, restrições anteriores e causalidade, sem prometer dano moral automático.
• A Súmula 388/STJ trata de devolução indevida de cheque; não lhe atribua tese de protesto. Endossos translativo e mandato exigem os requisitos das Súmulas 475 e 476.
• Não transforme dano moral em tabela de salários mínimos nem adote prescrição trienal universal sem classificar a relação e a pretensão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
