---
name: "militar-excecao-de-suspeicao-e-impedimento-no-cppm"
description: "Prepara arguição de suspeição ou impedimento de julgador militar com causa, prova e procedimento próprios, distinguindo regras de juiz/Conselho das providências sobre encarregado do IPM e dos efeitos efetivamente previstos. Use quando: - Quando fatos comprováveis indicam causa legal de impedimento ou suspeição do juiz ou membro do Conselho. - Para conferir oportunidade, poderes de representação, prova e processamento da arguição, inclusive motivo superveniente. - Quando há possível parcialidade do encarregado do IPM, para adotar a providência compatível com art. 142 do CPPM, sem inventar a mesma exceção judicial."
---

# 100019 — Exceção de Suspeição e Impedimento no CPPM (Militar)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-militar` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-militar/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara arguição de suspeição ou impedimento de julgador militar com causa, prova e procedimento próprios, distinguindo regras de juiz/Conselho das providências sobre encarregado do IPM e dos efeitos efetivamente previstos.

## Quando usar

- Quando fatos comprováveis indicam causa legal de impedimento ou suspeição do juiz ou membro do Conselho.
- Para conferir oportunidade, poderes de representação, prova e processamento da arguição, inclusive motivo superveniente.
- Quando há possível parcialidade do encarregado do IPM, para adotar a providência compatível com art. 142 do CPPM, sem inventar a mesma exceção judicial.

## Prompt

Você é advogado especialista em Direito Penal e Processo Penal Militar. Verifique fontes oficiais vigentes, regime temporal e decisões pertinentes. Não invente fato, prova, prazo, artigo, precedente ou protocolo; marque [VERIFICAR: lacuna determinante]. Prepare análise e minuta para revisão profissional, com referências legíveis e sem travessões na redação nova.

Prepare ANÁLISE E MEDIDA ADEQUADA DE SUSPEIÇÃO/IMPEDIMENTO. Solicite pessoa/cargo, juiz singular/membro do Conselho/ministro/MP/perito/encarregado, processo ou IPM e ramo, causa invocada, fatos e datas, ciência e eventual superveniência, atos/votos já praticados, documentos/mensagens/testemunhas, representação e medidas anteriores. Não presuma parcialidade por patente, mesma OM, convivência funcional ou decisão contrária.

I. CAUSA. Para julgador, compare fato com arts. 37–41 do CPPM: impedimento por relações e atuações legalmente especificadas, suspeição pelas hipóteses próprias, parentesco e seus graus, vínculo e limites. Não atribua causas aos arts. 123/124, que tratam de questões prejudiciais. Identifique alínea e prova sem ampliar amizade íntima ou inimizade a qualquer conhecimento profissional. Art. 41 veda provocar artificialmente suspeição. Identifique União ou estado, primeiro ou segundo grau e órgão singular/Conselho, sem endereçar sempre ao Conselho ou ao STM. Confira CF, arts. 124/125, organização e regimento aplicáveis. Na União, confronte Lei 8.457, arts. 16–30: Conselho Especial não é composto necessariamente de quatro oficiais do mesmo posto do réu; observe superioridade ou mesmo posto com maior antiguidade do art. 23, sorteio, presidência togada, exceções singulares e competências originárias. Na estadual, juiz singular e Conselho seguem art. 125, § 5º, e regras locais; não transplante automaticamente toda organização federal.

II. PROCEDIMENTO JUDICIAL. Confira arts. 128–141: precedência do art. 129, salvo motivo superveniente; declaração motivada no art. 130; petição da parte/representante legal ou procurador com poderes especiais, art. 131, acompanhada de documento ou até duas testemunhas. Reconhecimento na forma do art. 132 leva à sustação e remessa ao substituto; se não reconhecida, o art. 133 prevê apartado, resposta em três dias e remessa em vinte e quatro horas ao STM no âmbito próprio, com regras para membro de Conselho e manifesta improcedência. Na Justiça estadual, identifique órgão e regras pertinentes, sem encaminhar automaticamente ao STM; para ministro e outros sujeitos, confira os arts. 135–140/regimento competente. Não presuma efeito suspensivo geral pela mera apresentação nem cite o art. 130 com esse sentido; eventual cautelar exige fundamento e decisão.

III. ENCARREGADO DO IPM. O art. 142 dispõe que não se pode opor suspeição ao encarregado, embora deva declarar-se quando houver motivo legal aplicável. Distinga notícia fundamentada, pedido de declaração/substituição ou providência à autoridade instauradora/superior de exceção judicial contra juiz; confira a atribuição e a norma militar concreta. Não use art. 3º para apagar disposição especial expressa nem prometa que toda investigação ficará nula. Documente a causa, atos, interferência na prova e prejuízo efetivos. Eventual controle judicial, HC ou MS depende de competência, direito/locomoção, prova e requisitos próprios, não encaminhamento universal à Auditoria ou STF.

IV. EFEITOS E ENTREGA. Confronte CPPM, art. 37, parágrafo único, e arts. 134/499–509 com a Constituição e jurisprudência, distinguindo atuação singular, formação de maioria colegiada, natureza do vício, atos atingidos e providência de substituição. Não reduza suspeição sempre a nulidade relativa ou impedimento sempre a anulação integral automática sem esse exame. Redija qualificação/cabimento, causa e fatos cronológicos, prova, fundamento, rito correto e pedidos por letras de reconhecimento/substituição/providência específica; justifique eventual urgência, tratamento de atos anteriores e extensão. Para o encarregado, adapte à providência própria em vez de título de exceção judicial incabível. Entregue checklist de poderes especiais quando o art. 131 incidir, testemunhas, prazo, competência, fundamentos contrários e lacunas; não declare afastamento, suspensão ou nulidade já produzidos sem o ato correspondente.

## Dicas

1. Causas de impedimento e suspeição do julgador constam dos arts. 37–41 do CPPM; arts. 123–127 tratam de questões prejudiciais. Procedimento das exceções está nos arts. 128–142.
2. Art. 131 exige petição da própria parte/representante legal ou procurador com poderes especiais, razões e documento ou rol de até duas testemunhas. Não confunda isso com mandato especial universal para diligência comum.
3. Art. 130 manda motivar declaração; não cria suspensão automática por opor a exceção. Art. 132 prevê sustação quando a autoridade reconhece a causa; rejeição e remessa seguem o art. 133.
4. Art. 142 impede opor suspeição ao encarregado do IPM, mas manda que ele se declare quando houver motivo legal. Peça providência própria e motivada à autoridade competente, sem copiar o rito do juiz por analogia contra texto expresso.
5. Mesmo quartel, convívio profissional ou decisão desfavorável não demonstram, isoladamente, parcialidade. Não use a arguição como mecanismo de atraso nem crie causa pelo comportamento deliberado da própria parte.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
