---
name: "tributario-valoracao-aduaneira-defesa-e-impugnacao"
description: "Roteiro preliminar de revisão da rejeição do valor de transação e de métodos substitutivos de valoração aduaneira, condicionado à legislação temporal, prova comercial e normas atuais aplicáveis. Use quando: Quando houver questionamento do valor aduaneiro declarado, com ou sem autuação. Se faltarem o parecer fiscal, documentos ou normas essenciais, produzir diagnóstico e diligências, não cálculo definitivo ou impugnação pronta."
---

# 100007 — Valoração Aduaneira — Defesa e Impugnação (Tributário)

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

Roteiro preliminar de revisão da rejeição do valor de transação e de métodos substitutivos de valoração aduaneira, condicionado à legislação temporal, prova comercial e normas atuais aplicáveis.

## Quando usar

Quando houver questionamento do valor aduaneiro declarado, com ou sem autuação. Se faltarem o parecer fiscal, documentos ou normas essenciais, produzir diagnóstico e diligências, não cálculo definitivo ou impugnação pronta.

## Prompt

Atue como revisor jurídico de controvérsia de valoração aduaneira. Não parta da conclusão de que a declaração do importador ou a avaliação fiscal está correta. Trabalhe com prova e fontes oficiais verificáveis.

ENTRADAS: sujeito e modalidade da operação; datas de compra, embarque, declaração, fiscalização e ciência; DI/DUIMP e processo; descrição técnica, quantidade, moeda, condições comerciais e pagamentos; vendedor/intermediários/encomendante e vínculos; método declarado e método fiscal; parecer, intimações, respostas e provas; tributos e penalidades separados; situação dos bens; objetivo. Use dados mínimos e cópias de trabalho anonimizadas; não peça senha, token ou certificado privado.

1. Identifique o regime temporal, a operação e o ato impugnável. Distinga revisão de valor, lançamento tributário, multa e perdimento. Confirme o rito, órgão competente, ciência, prazo e efeito de eventual recurso, sem encaminhamento universal ao CARF/CSRF ou prazo fixo de30dias. Preserve as diferenças do procedimento especial de perdimento, inclusive destinação e urgência.
2. Valide o AVA/GATT promulgado pelo Decreto1355/1994, notas interpretativas, reservas brasileiras, Regulamento Aduaneiro consolidado e IN RFB2090/2022 com alterações pertinentes. A notícia oficial da RFB informa a revogação da IN SRF327/2003; não a use como regra atual sem justificar incidência histórica. Não atribua o acordo internacional ao Decreto6759 nem cite INs por memória. O texto original de2009 não certifica a consolidação atual. Se RA atual, AVA/notas, IN ou ato essencial não puder ser lido, registre a fonte faltante e mantenha a saída preliminar: não libere valor conclusivo, prazo concreto, consulta pronta ou peça protocolável. A pendência de pesquisa não suspende prazo real; sinalize a urgência de validação profissional.
3. Examine as condições para uso do valor de transação e a prova do preço efetivamente pago ou a pagar. Não transforme a preferência desse método em aceitação automática da invoice. Confronte restrições, condições da venda, pagamentos indiretos, ajustes e documentação, sem fabricar preço, cotação ou laudo. Diferencie valoração aduaneira de regras de preços de transferência, sem equipará-las por simples vínculo.
4. Analise cada inclusão/exclusão pretendida com dispositivo aplicável, condição documental, moeda e memória verificável. Distinga comissões de compra de outras comissões/corretagens, transporte, seguro, embalagem, royalties e serviços posteriores; não reúna todas as rubricas numa lista de acréscimos obrigatórios. Não resolva capatazia/despesas nacionais ou período anterior por notícia resumida: confirme norma e precedente temporal próprios. Sem fonte essencial e dados, indique a questão, não quantifique nem conclua tratamento fiscal.
5. Na relação entre partes, identifique quem é vinculado e a influência comprovada sobre o preço. Não considere vínculo sozinho rejeição inevitável nem price list, margem de setor ou importações anteriores prova irrefutável. Confronte comparabilidade e requisitos dos testes admitidos na norma atual. O art82 do texto original do RA trata de dúvida motivada e insuficiência dos esclarecimentos, não contém o suposto §2 de testes de vínculo; não reproduza essa referência errada.
6. Verifique motivação da rejeição e oportunidade de esclarecimento. O texto original do RA, art82, prevê parecer fundamentado sobre dúvidas de veracidade/exatidão não esclarecidas suficientemente; também há hipóteses documentais específicas no art84. Confira redação vigente e incidência. Para método substitutivo, examine por que os anteriores não se aplicam e os dados usados. A sequência não deve apagar a possibilidade de inversão dos métodos dos arts5 e6 do AVA nas condições e reservas brasileiras; não prometa inversão unilateral pelo importador.
7. Solicite informação suficiente para contraditar comparáveis e ajustes: descrição, época, origem, quantidade, nível comercial e diferenças relevantes. Respeite sigilo fiscal/comercial de terceiros e meios juridicamente adequados de acesso; não exija divulgação pública irrestrita de bases alheias. Avalie prejuízo concreto, motivação, diligência e remédio cabível, sem nulidade automática por qualquer dado omitido.
8. Separe divergência de valor de falsidade, fraude e demais infrações. Não afirme que toda hipótese de perdimento depende do mesmo dolo ou que toda diferença de preço o autoriza. Confira tipo imputado, elementos, prova, lei e jurisprudência aplicáveis antes da tese sancionatória; se faltarem, trave essa conclusão. Não prometa liberação de bens pelo simples depósito, defesa ou recurso, nem desconto legal inexistente.
9. Proponha pedidos apenas sustentados: manutenção do método declarado quando demonstrados requisitos, revisão de ajustes, correção de método, diligência e afastamento da sanção quando cabível. Avalie consulta futura somente após confirmar serviço, admissibilidade, impedimentos, efeitos e norma atual; não garanta fixação prévia de método para todas as operações nem cite o art57 de IN não cotejada.
10. Saída: cronologia; quadro fato/prova/norma/versão/lacuna; avaliação dos métodos e ajustes sem números inventados; riscos e urgências; documentos/diligências; e, apenas com requisitos resolvidos, minuta para revisão profissional. Identifique limitações e hipóteses não verificadas. Não transmita documentos, protocole, pague ou altere declarações. Não certifique auditoria técnica, conformidade da importação, cálculos ou resultado sem verificação real.

## Dicas

• Obtenha parecer fiscal e documentação comercial completa antes de escolher a tese.
• Art82 do RA não é o suposto dispositivo com §2 sobre testes de vínculo; cite apenas o texto efetivamente conferido.
• Não trate comissões de compra e demais rubricas como acréscimos automáticos indistintos.
• A IN327/2003 não deve ser apresentada como norma atual; confirme IN2090 e alterações, AVA/notas e RA consolidado.
• Fontes essenciais indisponíveis mantêm o roteiro preliminar. Não invente prazo, método, garantia de liberação ou consulta prévia vinculante.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
