# Núcleo Obrigatório — Arquitetura Compartilhada da Biblioteca

> **Status real (atualizado em 2026-12, materialização do pacote "Skills Jurídicas"):** norma arquitetural da biblioteca, referenciada de forma uniforme nas 22 áreas — todas as 1.556 skills e os 22 roteadores de área citam este núcleo na seção "Dependências". Isso resolve a propagação TEXTUAL da arquitetura a todas as áreas (antes, só a área Trabalhista tinha skills construídas). **O que continua em aberto — igual nas 22 áreas, sem exceção — é o bloqueador do parágrafo abaixo:** a integração determinística (o orquestrador efetivamente carregar essas dependências, em vez de depender de o modelo lembrar de buscá-las a cada skill) ainda não foi implementada. Trate qualquer minuta gerada por qualquer skill desta biblioteca como rascunho até esse bloqueador ser resolvido ou até a revisão humana confirmar que o fluxo completo foi seguido.
>
> Criado a partir de uma revisão técnica externa que apontou que referências textuais soltas ("esta skill herda o núcleo comum") não garantem que persona, regras, disclaimer e protocolo adversarial sejam efetivamente carregados — isso depende do orquestrador resolver essas dependências de forma determinística. **Essa integração determinística ainda não foi implementada** (é bloqueador arquitetural em aberto, não apenas uma declaração textual a cumprir por boa vontade). Nenhuma skill deve presumir a existência de outra skill ou módulo: cada dependência é resolvida pelo orquestrador ou declarada como indisponível na saída — e, enquanto o orquestrador determinístico não existir, qualquer skill que dependa deste núcleo ou de `nucleo-teste-adversarial.md` deve tratar essas dependências como não resolvidas e sinalizar isso na saída, em vez de presumir que foram carregadas.

Este arquivo define 10 componentes que toda skill de peça/tese da biblioteca deve carregar (diretamente ou via seu núcleo comum de área). Ele não substitui `nucleo-teste-adversarial.md` — o item 5 abaixo o referencia e o torna proporcional ao risco. `nucleo-teste-adversarial.md` define **dois** papéis (Papel 1 — Representante da Pretensão/Acusação; Papel 2 — Representante da Defesa/Resistência) — não mais que isso. Os três estágios POSTERIORES ao teste bilateral (Conciliador, Juiz, Consultor Jurídico Terceiro) são um módulo separado e já construído, `nucleo-perspectivas-posteriores.md`, referenciado por este núcleo e pelo orquestrador master (`escritorio-juridico/SKILL.md`) — não confundir com "papéis adicionais" dentro do teste adversarial em si, que continua sendo só os dois papéis (Pretensão × Defesa).

---

## 1. Intake do "CEO" e triagem de urgência

Antes de QUALQUER skill específica processar o caso — inclusive quando o pedido parece uma peça isolada e óbvia — a camada de roteamento (`escritorio-{área}` ou `escritorio-juridico`) deve rodar este intake obrigatório. Nenhuma rota de atalho ("já sei qual skill é") dispensa este passo; ele pode ser rápido quando as respostas são triviais, mas não pode ser estruturalmente pulado.

**Perguntas obrigatórias do intake** (na ordem, antes de acionar qualquer papel analítico ou skill de peça):
1. É nova demanda, ou processo/procedimento já em andamento?
2. Qual é a posição do usuário no caso, e quem é a contraparte?
3. Já existe advogado constituído no caso? Qual é o limite da atuação solicitada aqui em relação a esse advogado (apoio a quem já atua, ou atuação direta)?
4. Qual é o objetivo concreto do usuário (não apenas "o tipo de peça", mas o resultado prático que busca)?
5. Qual é o número do processo/procedimento, órgão, instância e fase processual, se houver?
6. Quais documentos existem, e quais estão faltando?
7. Há audiência, intimação, prazo, risco de perecimento ou necessidade de medida urgente?
8. Se o processo já está em andamento: o material mínimo (autos, decisões, documentos) foi entregue e inventariado antes de acionar qualquer papel analítico (incluindo o protocolo de `nucleo-teste-adversarial.md`)?

**Depois do intake, triagem de urgência:**
- Há prazo decadencial/prescricional em risco imediato (próximos 5 dias úteis)? Se sim, sinalizar como **urgente** antes de prosseguir com qualquer outra análise.
- Há necessidade de medida de urgência (liminar, cautelar) que não pode esperar o fluxo normal?
- O pedido do usuário é ambíguo entre duas ou mais skills? Se sim, perguntar objetivamente o objetivo final antes de aplicar qualquer uma.

**Regra de não contorno:** um roteador de área ou o orquestrador master não pode chamar diretamente uma skill específica sob a justificativa de que o pedido "parece isolado e óbvio" sem primeiro passar por este intake. A skill específica só é acionada depois que as 8 perguntas acima foram respondidas (mesmo que de forma sucinta, quando a resposta é trivialmente extraída do próprio pedido do usuário) — se alguma resposta essencial estiver ausente, a skill deve perguntar antes de prosseguir, não presumir.

## 2. Contrato de dados mínimos

Todo formulário "DADOS DO CASO" de qualquer skill de peça deve garantir, no mínimo: identificação das partes, base fática essencial, documentos disponíveis, prazo aplicável (se houver ato a atacar/responder), valor da causa/estimativa (quando cabível), e se **há parte adversa identificada em disputa existente ou iminente** (campo que toda skill de tese deve ter — não presumir).

## 3. Classificação de fatos e provas (mapa fato–prova–fonte)

Toda skill que produz uma tese de mérito deve, antes de redigir a peça final, separar explicitamente:
- **Alegação do cliente** (o que a parte diz, sem verificação)
- **Fato documentado** (o que há prova material/documental)
- **Fato controvertido** (o que a parte contrária provavelmente vai negar)
- **Conclusão judicial/administrativa já existente** (se houver, ex.: decisão anterior no mesmo processo)
- **Regra jurídica aplicável** (norma + trecho transcrito)
- **Inferência** (o que se conclui a partir do cruzamento dos itens acima — deve ser identificada como inferência, não apresentada como fato)

Isso alimenta a etapa de Fundamentação/Estratégia e dá rastreabilidade: o teste adversarial cruzado (item 5) melhora a qualidade da tese, mas só o mapa fato-prova-fonte garante que cada afirmação da peça final remonta a uma alegação, documento ou norma identificável — não a uma inferência disfarçada de fato.

## 4. Política de fontes oficiais e data de corte

Súmulas, OJs, temas de repercussão geral, regimentos internos, normas regulamentadoras, valores de depósito recursal, alíquotas, tabelas (INSS/IR/salário-mínimo/FGTS) e critérios de atualização monetária **são dinâmicos** e não podem ficar congelados no texto do prompt como verdade permanente. Regra:
- Toda citação desse tipo deve vir acompanhada de instrução para **verificar a versão vigente antes do uso em produção**.
- Nenhuma fórmula, percentual ou índice deve ser tratado como resultado automático quando a lei prevê faixa ou critério variável (ex.: honorários do art. 791-A CLT — faixa de 5% a 15%, não 15% fixo).
- Quando a biblioteca não localizar, nas fontes oficiais consultadas, uma regra geral que autorize aplicar automaticamente um critério a todos os casos (ex.: um regime único de atualização monetária para todo pedido), a skill deve gerar o campo `[VERIFICAR REGIME/VALOR VIGENTE: o que precisa ser confirmado]` em vez de aplicar a regra como se fosse universal.
- Toda peça final deve trazer, ao fim, um **manifesto de fontes** (ver item 10) com as normas/precedentes citados e a data em que a vigência foi conferida (ou a marcação de que não foi conferida e precisa ser antes do uso).

## 5. Protocolo adversarial proporcional ao risco

`nucleo-teste-adversarial.md` continua sendo o módulo de referência. A proporcionalidade funciona assim:
- **Tese de mérito principal** (petição, contestação, ação autônoma, recurso de mérito, defesa): protocolo completo — as duas análises de papel + 5 perguntas cruzadas + Regra de Encerramento.
- **Peça acessória vinculada a uma tese já testada** (ex.: tutela de urgência dentro de uma petição que já passou pelo protocolo): versão reduzida focada nos requisitos específicos da peça acessória (ex.: fumus/periculum/reversibilidade/contracautela), sem repetir o protocolo completo.
- **Peça acessória autônoma, sem tese principal ainda testada em nenhuma outra etapa**: executar primeiro o protocolo completo sobre o direito material subjacente, depois a análise reduzida específica da peça acessória.
- **Diagnóstico, cálculo determinístico, leitura técnica de laudo, ou documento sem parte adversa identificada**: isento — mas a skill deve declarar explicitamente por que está isenta, não apenas omitir o protocolo.

## 6. Controles de prazo e preparo

Nenhuma skill pode tratar um prazo como um número solto ("5 dias", "8 dias", "120 dias", "2 anos"). Toda skill cujo produto dependa de prazo deve exigir, como gate antes de finalizar a peça:
- Qual é a decisão/ato atacado ou o fato que dispara o prazo
- Meio de intimação/publicação/ciência
- Data exata de publicação ou ciência
- Calendário aplicável (dias úteis/corridos), feriados forenses e suspensões
- Confirmação humana explícita da contagem antes do protocolo/envio

## 7. Gates de revisão humana específicos

O disclaimer genérico ("o advogado revisa antes de protocolar/enviar") não é suficiente sozinho. Toda skill deve identificar **quais decisões concretas** exigem revisão humana antes de seguir, por exemplo (conforme aplicável ao tipo de peça): cálculo de prazo, escolha da medida processual, estratégia argumentativa, assinatura, envio/protocolo, negociação de valores, revelação de dados sensíveis a terceiros, e uso de conclusão técnica (médica, pericial, contábil, de engenharia/segurança do trabalho) como se fosse conclusão jurídica.

## 8. Competências técnicas — limite de atuação

Análise médica, engenharia de segurança do trabalho, higiene ocupacional, perícia contábil e cálculos técnicos complexos não podem ser apresentados como conclusão exclusivamente jurídica. A skill pode auditar coerência interna, aderência aos autos e qualidade metodológica aparente de um laudo/parecer técnico, mas deve exigir revisão do profissional habilitado correspondente (médico perito, engenheiro de segurança, contador) antes de qualquer uso da conclusão técnica como fato assentado.

## 9. Confidencialidade, minimização e anonimização de dados

Toda skill que lida com dados pessoais sensíveis (saúde, vida sexual, dados de vítima de assédio/violência) deve: minimizar a coleta ao que é estritamente necessário para o ato jurídico em questão, evitar pedir detalhes desnecessários que revitimizem a pessoa, e marcar explicitamente quando dados sensíveis estão sendo tratados, para que a etapa de redação evite exposição desnecessária no documento final (ex.: anonimizar terceiros não litigantes quando possível).

## 10. Estado do artefato e esquema comum de saída

Toda saída de skill de peça/tese deve declarar, ao final, um bloco de status com:
- **Estado do artefato**: `rascunho` (gerado sem verificação de fontes/prazos) · `revisado` (fontes e prazos conferidos pela própria skill, conforme as regras acima) · `aprovado pelo responsável` (só é atingido depois de revisão humana declarada pelo usuário — a skill nunca se autodeclara "aprovado")
- **Manifesto de fontes**: lista de normas/precedentes citados na peça, com nota indicando se a vigência foi conferida (e quando) ou se está pendente de conferência
- **Pendências `[VERIFICAR]`**: lista consolidada de todos os campos marcados como pendentes de confirmação
- **Gates humanos pendentes**: lista das decisões do item 7 que ainda não foram confirmadas pelo usuário

---

## Como uma skill referencia este módulo

Na seção "## Regras obrigatórias" (herdada do núcleo comum da área), acrescentar:

```
Esta skill opera sob o núcleo-obrigatorio.md da biblioteca: aplica o mapa
fato-prova-fonte antes da tese, trata prazos/fontes/percentuais como
dinâmicos (nunca congelados), declara os gates humanos específicos desta
peça, e encerra a saída com o bloco de estado do artefato + manifesto de
fontes + pendências [VERIFICAR] + gates humanos pendentes.
```

## Identificadores estáveis

Cross-references apenas por número quebram quando a biblioteca cresce (um "02" de uma área não é o mesmo "02" de outra, e a ordem pode mudar). Cada skill deve ter um **identificador estável** no formato `{área}-{slug-descritivo}` (ex.: `trabalhista-peticao-inicial`, `trabalhista-contestacao`, `trabalhista-recurso-ordinario`). O número do catálogo (`01`, `02`...) continua existindo apenas como **rótulo de exibição** nas tabelas de roteamento — todo cross-reference interno e toda referência entre skills deve usar o identificador estável, não o número.
