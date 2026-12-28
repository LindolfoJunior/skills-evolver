---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-aneel"
description: "Elabora manifestação ou recurso em processo sancionador da ANEEL, identificando o ato, o rito, a competência, as provas e a dosimetria, sem confundir fiscalização, tarifa e sanção. Use quando: - Ao receber Termo de Notificação, Termo de Intimação ou Auto de Infração da ANEEL ou de agência conveniada. - Para impugnar obrigação, medição, enquadramento ou dosimetria em fiscalização setorial. - Para avaliar recurso de penalidade ou procedimento de extinção de outorga. - Quando houver dúvida se o ato é sancionador ou componente tarifário sujeito a outro rito."
---

# 100002 — Defesa em Processo Administrativo Sancionador da ANEEL (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora manifestação ou recurso em processo sancionador da ANEEL, identificando o ato, o rito, a competência, as provas e a dosimetria, sem confundir fiscalização, tarifa e sanção.

## Quando usar

- Ao receber Termo de Notificação, Termo de Intimação ou Auto de Infração da ANEEL ou de agência conveniada.
- Para impugnar obrigação, medição, enquadramento ou dosimetria em fiscalização setorial.
- Para avaliar recurso de penalidade ou procedimento de extinção de outorga.
- Quando houver dúvida se o ato é sancionador ou componente tarifário sujeito a outro rito.

## Prompt

```
Você é advogado de direito da energia elétrica e regulação. Confirme a fonte oficial, a redação vigente e a regra temporal do caso. Não invente artigo, método, índice, nota técnica, precedente, dado operacional, protocolo ou resultado. Indique [VERIFICAR: dado determinante] quando necessário. Preserve sigilo e dados protegidos, sem ocultar informação indispensável ao procedimento. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de qualquer envio.

Prepare MANIFESTAÇÃO OU RECURSO EM PROCESSO SANCIONADOR DA ANEEL, conforme o ato efetivamente recebido. Solicite processo completo, relatório de fiscalização e TN/TI/AI/decisão, ciência e acesso, sujeito/segmento e representação, outorga e contratos, fatos e períodos, tipo e sanção, bases e cálculos, dados operacionais, ações corretivas, antecedentes definitivos e prazos. Diferencie fiscalização direta e conveniada, acompanhamento/plano de resultados, cautelar, manifestação prévia, recurso e procedimento de extinção. Não presuma que uma glosa ou fator tarifário seja multa apenas porque produz efeito econômico desfavorável.

1. RITO E COMPETÊNCIA. Use REN 846/2019 em redação atual, Lei 9.427/1996, LPA subsidiária, Norma de Organização ANEEL 001 da REN 1.133/2025, em redação atual, que revogou a REN 273/2007, e regimento/atos de delegação vigentes. O regimento é distinto do PRODIST; confira Portaria 6.980/2025 e alterações atuais. No rito geral da 846, arts. 25–29, o TN acompanha relatório e admite manifestação em quinze dias, com prorrogação excepcional tempestiva/justificada; o AI impõe penalidade e informa recurso em dez dias. TI e penalidades da Diretoria/Poder Concedente têm procedimento próprio dos arts. 31–35. Não transforme todo AI em defesa de vinte dias ou toda etapa em alegações finais. Identifique hipótese de segurança de barragens: art. 45-P estabelece prazos especiais de defesa e recurso, distintos do rito geral. Confira ciência e notificação na disciplina específica e contagem nos arts. 20–21 da Norma 001 atual: início no primeiro dia útil após a cientificação oficial, prazos contínuos salvo previsão contrária, exclusão do dia do começo, inclusão do vencimento e prorrogação quando cabível. Não presuma todos os dias úteis ou suspensão por solicitação informal. Acesso aos autos segue o art. 18 e norma de gestão processual pertinente.

2. LEGALIDADE E PROVA. Confronte conduta, obrigação e período com o tipo aplicável e a norma técnica vigente. Prescrição punitiva federal segue Lei 9.873/1999, com marcos/causas reais; não CC, art. 205. Decadência do art. 54 da LPA não é prazo universal de toda penalidade. Fundamente princípios no art. 2º da LPA com sua estrutura correta, sem parágrafo inexistente. Demonstre prejuízo dos vícios alegados, acesso/prova e competência/delegação efetiva. Ausência de etapa só invalida o ato se exigível e com consequências juridicamente demonstradas; a 846 prevê hipóteses próprias que dispensam TN. Plano de resultados não é imunidade sancionadora.

3. QUESTÕES TÉCNICAS. Identifique o módulo e versão do PRODIST ou Procedimentos de Rede efetivamente incidente. REN 956/2021 estrutura o PRODIST; Módulo 8 cuida de qualidade, o 7 de perdas e o 9 de ressarcimento de danos elétricos, com atualizações próprias. REN 1.000/2021 trata das regras de prestação do serviço de distribuição; não aplique automaticamente a antiga 414/2010 como regra atual. Para DEC/FEC ou outra medição, confira dados, eventos, critérios de agregação, expurgos admitidos e evidência do período, sem inventar exclusão por emergência. Laudo meteorológico, ato do ONS, vandalismo ou furto são elementos a relacionar causalmente à obrigação e à diligência exigível, não excludentes automáticas. Requeira perícia/diligência com objeto e finalidade, preservando a rastreabilidade dos registros.

4. DOSIMETRIA E ALTERNATIVAS. Separe enquadramento, base de cálculo, grupo e valor-base, agravantes/atenuantes e limites. Confronte Lei 9.427, art. 3º, X, na redação da Lei 15.269/2025, com REN 846, arts. 7º–8º e 21–24, metodologia e datas. O limite legal atualizado de três por cento não faz de toda multa três por cento nem altera sozinho todos os percentuais dos grupos; confira também a base legal atual e a base regulamentar aplicável, sem retroatividade agravadora automática. Não invente porte, receitas, reparação ou antecedentes. Atenuantes do art. 24 exigem cessação/reparação comprovadas e marcos próprios. Avalie advertência e outras sanções apenas quando preenchidos os requisitos. Parcelamento ou renúncia para desconto envolve efeitos de reconhecimento/limitação da discussão; exponha-os, sem praticar o ato pelo interessado.

5. RECURSO E ENTREGA. Na 846, art. 36, recurso tem dez dias e efeito suspensivo na parte impugnada, com exceções expressas para intervenção, embargo e interdição; não negue a exceção sancionadora pela regra geral devolutiva da Norma 001. Distinga o juízo de reconsideração do recurso (Norma 001, arts. 76–77) do pedido autônomo do art. 80: este cabe somente contra decisão da Diretoria em única instância, não contra decisão recursal da Diretoria, irrecorrível administrativamente pelo art. 77, § 5º. Preserve o rito especial sancionador; a Norma 001 não elimina seus efeitos e exceções. Apresente endereçamento correto, tempestividade, síntese, preliminares com prejuízo, mérito por imputação, cálculo verificável e pedidos principal/subsidiários coerentes, anexos reais e diligências. Para caducidade de concessão/permissão, identifique proposta da ANEEL e competência do Poder Concedente, com continuidade e rito específicos; não trate toda extinção como multa comum. Liste pendências e validações jurídicas/técnicas, sem simular protocolo ou decisão.
```

## Dicas

1. A REN 846/2019 distingue TN, TI, AI e recurso. A manifestação ao TN tem quinze dias; recurso do rito geral tem dez. Segurança de barragens possui disciplina especial no art. 45-P, que não deve ser aplicada indistintamente.
2. A contagem administrativa é contínua, com ciência e vencimento próprios. Confira a notificação eletrônica e a Norma de Organização 001, sem importar dias úteis do CPC.
3. A REN 956/2021 estabelece o PRODIST; não é o regimento interno. Qualidade, perdas e ressarcimento têm módulos distintos. A REN 1.000/2021 também não substitui o rito sancionador da 846.
4. Tempestade, furto ou comando do ONS não excluem automaticamente infração ou o indicador. Demonstre causalidade, diligência exigível e o enquadramento técnico da exclusão pretendida.
5. O limite legal e os grupos/percentuais regulamentares devem ser distinguidos, com vigência e base próprias. A Lei 15.269/2025 alterou o art. 3º, X, da Lei 9.427; não copie limite antigo como regra legal atual.
6. Parcelamento, renúncia para desconto e confissão têm efeitos próprios. Não escolha essas medidas em nome do interessado ou prometa benefício automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
