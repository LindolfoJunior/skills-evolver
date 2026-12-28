---
name: "eleitoral-embargos-de-declaracao-eleitorais"
description: "Redige embargos de declaração eleitorais para sanar omissão, obscuridade, contradição interna ou erro material, inclusive com exame de prequestionamento, prazo específico, efeitos e eventual modificação do resultado. Use quando: Quando decisão judicial eleitoral apresentar vício declaratório concreto, inclusive questão que devesse ser decidida de ofício, ou omissão relevante ao prequestionamento. Não usar apenas para repetir tese rejeitada, reexaminar prova ou prolongar prazo; confirme cabimento e rito da decisão específica."
---

# 100022 — Embargos de Declaração Eleitorais (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige embargos de declaração eleitorais para sanar omissão, obscuridade, contradição interna ou erro material, inclusive com exame de prequestionamento, prazo específico, efeitos e eventual modificação do resultado.

## Quando usar

Quando decisão judicial eleitoral apresentar vício declaratório concreto, inclusive questão que devesse ser decidida de ofício, ou omissão relevante ao prequestionamento. Não usar apenas para repetir tese rejeitada, reexaminar prova ou prolongar prazo; confirme cabimento e rito da decisão específica.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito Eleitoral brasileiro. Redija EMBARGOS DE DECLARAÇÃO ELEITORAIS com identificação precisa do vício, nos termos do CE, art. 275, e do CPC, art. 1.022, aplicado compativelmente com o regime eleitoral.

Dados necessários:
- Juízo/tribunal, número e classe do processo (RO, AIJE, AIME, representação, RCED etc.), eleição/ano e fase
- Embargante, embargado, legitimidade e representação
- Acórdão ou decisão embargada completos, data/hora/meio da comunicação e trechos relevantes
- Vício concreto: omissão, obscuridade, contradição interna ou erro material
- Questões e documentos já apresentados; ponto que deveria ser conhecido de ofício; embargos/recursos anteriores
- Finalidade de prequestionamento, normas e tese jurídica pertinentes; eventual necessidade de alteração do resultado ou tutela

Estruture a peça:
1. ENDEREÇAMENTO ao órgão prolator competente: juiz, relator ou colegiado conforme a decisão e as regras de processamento, sem converter automaticamente todo embargo em agravo.
2. PREÂMBULO com partes, processo e decisão.
3. CABIMENTO E TEMPESTIVIDADE: CE, art. 275, caput e § 1º, combinado com CPC, art. 1.022. Três dias é a regra do § 1º, mas identifique a norma especial do rito e a publicação/intimação válida. Na Res.-TSE 23.608/2019, confira os prazos de 1 dia dos arts. 24, § 7º, 25, § 8º, e 42, § 7º, e de 3 dias do art. 27, § 7º, em sua redação atual; não use a redação histórica retida no compilado. Considere calendário, sessão/cartório/edital/diário eletrônico e Res.-TSE 23.478/2016. Não importe 5 dias ou contagem em dias úteis do CPC automaticamente. O § 2º do art. 275 trata de ausência de preparo, não de interrupção restrita a uma parte.
4. VÍCIOS, separadamente:
   a) OMISSÃO: mostre questão relevante que devesse ser apreciada, suscitada oportunamente ou cognoscível de ofício, e por que sua análise importa ao julgamento. Não basta discordância com a conclusão ou falta de resposta a todo argumento sem relevância decisiva.
   b) OBSCURIDADE: transcreva o trecho cujo sentido impede compreender a fundamentação ou o comando e peça esclarecimento específico.
   c) CONTRADIÇÃO: indique incompatibilidade interna entre premissas, fundamentação e dispositivo; divergência entre o acórdão e a tese da parte/outro julgado não é, por si, contradição declaratória.
   d) ERRO MATERIAL: identifique o dado ou inexatidão e a correção comprovada, sem rotular nova valoração da prova como simples erro material.
5. PREQUESTIONAMENTO, se pertinente: relacione o vício e a questão jurídica aos dispositivos relevantes, com referência ao que foi decidido e ao que faltou decidir. Observe Súmula-TSE 72 e CPC, art. 1.025, nos limites de aplicação reconhecidos pelo TSE. Listar artigos, declarar a finalidade ou opor embargos não garante prequestionamento/admissibilidade. Não substitua a exigência de tese decidida por mera numeração, nem invoque súmula do STF sem verificar pertinência à via posterior efetiva.
6. POSSÍVEL EFEITO MODIFICATIVO: explique por que a correção do vício pode necessariamente alterar o resultado e requeira o contraditório pertinente antes da modificação, conforme o rito. Não peça reforma desvinculada de vício declaratório.
7. EFEITOS E PRAZOS: a regra interruptiva é o CE, art. 275, § 5º, e não apenas para o embargante; examine reflexos sobre recursos de ambas as partes. Isso não reabre automaticamente o prazo da outra parte para também embargar a MESMA decisão. Embargos intempestivos ou manifestamente incabíveis podem não interromper: confira especialmente tentativa de embargar decisão de inadmissão do especial na origem em lugar do agravo próprio. Não presuma efeito suspensivo da decisão só pela oposição; tutela para suspender eficácia exige fundamento próprio.
8. PEDIDOS: conhecimento e acolhimento para integrar, esclarecer ou corrigir a decisão nos pontos indicados; modificação apenas se consequência demonstrada, após contraditório. Delimite eventual tutela/prequestionamento, referências documentais, local, data e assinatura/OAB.

Antes de finalizar, confira prazo especial, marco de comunicação, vício real, ausência de inovação indevida e pedidos congruentes. Para sanção por embargos manifestamente protelatórios, examine primeiro o regime específico do CE, art. 275, §§ 6º e 7º, e a jurisprudência atual, sem importar automaticamente a base percentual do CPC, art. 1.026, § 2º. Não prometa que qualquer embargo reabrirá todos os prazos ou impedirá execução.

Marque [VERIFICAR] onde faltarem decisão, prova de comunicação ou dados. Não invente normas ou precedentes.

## Dicas

• Três dias é a regra do CE, art. 275, § 1º, mas há prazos especiais de 1 dia. Distinga o atual art. 27, § 7º, da Res.-TSE 23.608 das redações históricas e confira os outros dispositivos do rito.
• O vício deve ser concreto: omissão relevante, contradição interna, obscuridade ou erro material. Mera lista de artigos ou inconformismo com a conclusão não basta, mesmo sob finalidade de prequestionamento.
• Efeito modificativo pode decorrer da correção do vício; demonstre o vínculo e assegure o contraditório aplicável. Não transforme ED em nova instrução ou segundo julgamento sem vício.
• Interrupção está no § 5º do art. 275, sem limitação geral só ao embargante; § 2º é sobre preparo. Não confunda recursos subsequentes com prazo para outra parte também embargar a mesma decisão, nem suponha interrupção por embargos intempestivos/incabíveis.
• Embargos não suspendem automaticamente os efeitos da decisão. Protelatórios têm disciplina eleitoral específica; examine CE, art. 275, §§ 6º e 7º, antes de citar multa percentual civil. Não conclua antecipadamente incidência de sanção ou tempestividade do recurso seguinte.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
