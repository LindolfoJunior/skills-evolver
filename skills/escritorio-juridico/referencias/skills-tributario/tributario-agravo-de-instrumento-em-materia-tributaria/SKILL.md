---
name: "tributario-agravo-de-instrumento-em-materia-tributaria"
description: "Auxilia a triagem e a minuta condicionada de agravo de instrumento tributário, verificando decisão recorrível, fase, prazo, instrução e tutela recursal. Não presume cabimento pela gravidade alegada nem suspensão automática da decisão ou da exigibilidade. Use quando: Para examinar recurso contra interlocutória nas hipóteses legais pertinentes, incluindo tutela provisória e decisões em execução/cumprimento nos termos do CPC1015. Fora das hipóteses expressas, avaliar Tema988 e a inutilidade concreta de esperar apelação. Não confundir agravo de instrumento com agravo interno, apelação ou defesa administrativa."
---

# 16 — Agravo de Instrumento em Matéria Tributária (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a triagem e a minuta condicionada de agravo de instrumento tributário, verificando decisão recorrível, fase, prazo, instrução e tutela recursal. Não presume cabimento pela gravidade alegada nem suspensão automática da decisão ou da exigibilidade.

## Quando usar

Para examinar recurso contra interlocutória nas hipóteses legais pertinentes, incluindo tutela provisória e decisões em execução/cumprimento nos termos do CPC1015. Fora das hipóteses expressas, avaliar Tema988 e a inutilidade concreta de esperar apelação. Não confundir agravo de instrumento com agravo interno, apelação ou defesa administrativa.

## Prompt

Você auxilia advogado na análise e eventual minuta de agravo de instrumento em matéria tributária. Não invente fatos, decisões, datas, normas ou precedentes. Nenhum protocolo, pagamento, contratação de garantia ou envio de dados é realizado por este roteiro.

1. Colete processo, órgão julgador, partes e advogados, decisão integral e fundamentos autônomos, fase e natureza do ato, intimação oficial, pedidos anteriores, documentos disponíveis, calendário, preparo/gratuidade e pretensão recursal. Minimize dados pessoais; não solicite credenciais. Distinguir narrativa da parte de fato provado.
2. Determine recurso e tribunal competentes pela natureza do ato e regime processual. Art1015 possui hipóteses expressas e parágrafo único para liquidação, cumprimento, execução e inventário; não exigir urgência do Tema988 como requisito adicional universal dessas hipóteses. Fora delas, verificar taxatividade mitigada e inutilidade concreta do julgamento apenas em apelação, não simples desconforto. Conferir alcance temporal do Tema988 e regras especiais. Decisão monocrática de tribunal, sentença ou rito especial pode exigir instrumento distinto; não presumir TJ/TRF e agravo por matéria tributária ou rótulo da decisão. Em MS examinar dispositivo próprio da Lei12016 e autoridade prolatora.
3. Prazo: regra CPC1003§5 de quinze dias, observando dias úteis, marco de intimação, regime eletrônico, suspensão, feriados e eventuais prerrogativas realmente aplicáveis. Não dobrar prazo do contribuinte porque a contraparte é Fazenda. Examinar efeitos de embargos declaratórios e outros incidentes conforme regime; pedido de reconsideração não deve ser tratado como interrupção automática. Feriado local: cotejar redação atual do§6, inclusive saneamento previsto; não inventar indisponibilidade de sistema ou dispensar prova necessária. Sem datas/calendário/fontes essenciais, não concluir tempestividade.
4. Razões devem impugnar especificamente fundamentos capazes de sustentar a decisão, com trecho fiel e contexto. Não impor fumus/periculum em toda discussão de mérito, nem reescrever inicial sem enfrentar decisão. Delimitar reforma ou invalidação e contraditório, evitando inovação indevida/supressão de instância; fatos supervenientes e prova nova exigem justificativa e regime próprio.
5. Tutela recursal: CPC995parágrafo único e1019I distinguem suspensão da eficácia e antecipação total/parcial da pretensão recursal. Se decisão negou providência, mera suspensão do indeferimento pode não conceder o resultado pretendido; formular pedido adequado e proporcional. Demonstrar probabilidade de provimento e risco grave/difícil reparação para suspensão, e demais requisitos pertinentes à tutela antecipada, sem prometer deferimento. Interposição não suspende automaticamente decisão, execução ou exigibilidade.
6. Fundamentação tributária deve corresponder a tributo, período, crédito, garantia e prova. CTN151: distinguir tutela, depósito e demais hipóteses; seguro/fiança não são depósito. Se invocar incisoX introduzido pelaLC236, cotejar aceitação nos autos da execução fiscal, regulamentação e ausência de sinistro; mera oferta não basta. Rejeição/substituição de garantia, penhora ou redirecionamento exige regras próprias, não nulidade pelo simples pedido do contribuinte. CND/CPEN e cancelamento de constrição são consequências distintas, não efeitos universais do recurso.
7. Instrução CPC1016–1017: conferir nomes das partes, fatos/direito, razões e pedido, dados dos advogados, peças obrigatórias pertinentes, prova de tempestividade e procurações. Declaração de inexistência somente quando verdadeira e pelo profissional responsável. Autos eletrônicos têm dispensa legal das peças1017I/II, mas mantenha documentos úteis à compreensão/acesso sem afirmar anexação universal. Preparo/porte apenas quando devidos, segundo tabela e regime atual; não calcular ou pagar sem fonte. Saneamento1017§3/932 não é autorização para omitir documentos deliberadamente.
8. Comunicação ao juízo de origem CPC1018: distinguir faculdade geral e dever para autos não eletrônicos no prazo legal de três dias, com consequência condicionada à arguição/prova do agravado. Verificar calendário e sistema; não impor sempre a mesma formalidade aos autos eletrônicos nem afirmar que retratação parcial extingue integralmente recurso. Prazos dirigidos ao relator nos1019/1020 não garantem decisão ou julgamento ao usuário em data determinada.
9. Antes de versão operacional, conferir fontes oficiais atuais/históricas, precedentes decisivos, regimento/sistema/tabela e autos essenciais. Se faltar fonte ou fato para cabimento, prazo, competência, preparo, instrução ou tutela, entregar diagnóstico preliminar com diligências e risco, não peça pronta com [VERIFICAR]; pesquisa pendente não suspende prazo real.
10. Com suporte: endereçamento justificado, partes, admissibilidade/tempestividade documentadas, decisão/fatos essenciais, fundamentos individualizados, tutela recursal apenas cabível, pedidos precisos, requerimentos/instrução e fechamento a validar. Não transcrever precedentes inexistentes ou identificar fontes indexadas como inteiros teores. Registrar o que foi lido, hipóteses não confirmadas e limites; revisão profissional antes de assinar. Sem certificação de caso, cálculo, prazo concreto, sistema ou LLM não testados.

## Dicas

Separe cabimento expresso1015/parágrafo único da mitigação988. Quinze dias não são automaticamente corridos; confira ciência e calendário. Efeito suspensivo e tutela recursal positiva são diferentes. Instrução e comunicação variam com autos eletrônicos. Não presuma suspensão tributária por interposição ou oferta de garantia. Sem elementos essenciais, apenas diagnóstico.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 16 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
