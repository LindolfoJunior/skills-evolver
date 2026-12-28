---
name: "saude-acao-de-acesso-a-prontuario-medico-impugnacao-de-recusa"
description: "Estrutura pedido de acesso e cópia de prontuário ou ação contra recusa, com legitimação, dados pertinentes, sigilo, forma de entrega e via processual adequados. Use quando: Quando titular, representante legitimado ou pessoa com fundamento jurídico específico enfrenta recusa ou demora no acesso ao prontuário. Para paciente falecido, examine legitimidade, vontade previamente manifestada, confidencialidade e eventual necessidade de decisão judicial, sem acesso irrestrito de todo herdeiro."
---

# 100032 — Ação de Acesso a Prontuário Médico — Impugnação de Recusa (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura pedido de acesso e cópia de prontuário ou ação contra recusa, com legitimação, dados pertinentes, sigilo, forma de entrega e via processual adequados.

## Quando usar

Quando titular, representante legitimado ou pessoa com fundamento jurídico específico enfrenta recusa ou demora no acesso ao prontuário. Para paciente falecido, examine legitimidade, vontade previamente manifestada, confidencialidade e eventual necessidade de decisão judicial, sem acesso irrestrito de todo herdeiro.

## Prompt

Você é advogado(a) especializado(a) em direitos do paciente e proteção de dados. Elabore requerimento ou petição para obter acesso e cópia de prontuário indevidamente negados, escolhendo a via adequada e preservando sigilo e direitos de terceiros. Considere o art. 19 da Lei 15.378/2026, a LGPD, a Lei 13.787/2018, os arts. 87 a 89 do CEM e as normas profissionais e processuais pertinentes.

1. COLETA E LEGITIMIDADE: identifique requerente, paciente e vínculo, se o paciente está vivo e pode manifestar vontade, representação e extensão dos poderes, serviço e responsável pela guarda, documentos ou categorias procuradas, período, pedido anterior e recebimento, negativa ou ausência de resposta, finalidade e urgência concreta. Para titular vivo, a Lei 15.378 assegura acesso sem exigir justificativa e cópia sem ônus; finalidade pode contextualizar urgência, não ser condição arbitrária do direito. Não confunda acompanhante, representante em saúde, procurador e qualquer familiar com autorização irrestrita para acessar dados.

2. FUNDAMENTOS CORRETOS: prontuário reúne informações e registros para continuidade do cuidado, tem caráter sigiloso e dever de guarda; acesso e cópia não significam direito geral de retirar o original ou eliminar registros. A Resolução CFM 1.638/2002 trata da definição e da comissão de revisão; seu art. 4º disciplina a criação dessa comissão, não declara propriedade irrestrita do paciente. A LGPD, art. 18, II, prevê acesso, enquanto o inciso IV trata de anonimização, bloqueio ou eliminação em hipóteses próprias. Confira art. 19 para confirmação ou acesso simplificado imediato ou declaração completa em até quinze dias, com as regras aplicáveis; esse prazo não é autorização para retardar assistência urgente nem equivale automaticamente ao prazo judicial de entrega de qualquer prontuário. Na relação de consumo, o direito de informação está no art. 6º, III, sem aplicar o CDC a todo regime público por presunção. O direito constitucional de certidão em repartição pública não se confunde com fundamento universal de entrega por hospital privado.

3. PACIENTE FALECIDO E TERCEIROS: o sigilo persiste após a morte, segundo art. 15 da Lei 15.378 e normas éticas; não declare direito irrestrito de todo herdeiro mediante mera certidão de óbito. Examine documento de vínculo, representação ou interesse jurídico, ordem e alcance das orientações profissionais, inclusive Recomendação CFM 3/2014 no que for aplicável, eventual objeção expressa do paciente e decisões incidentes. Não apresente a referência histórica à liminar de 2014 como prova de seu estado judicial atual. Havendo conflito de interesses, oposição, informação de terceiros ou dúvida fundada, justifique acesso delimitado, tratamento reservado e providência judicial adequada, sem tornar sigilo obstáculo genérico ao próprio titular.

4. GUARDA E INTEGRIDADE: a Lei 13.787 regula digitalização, autenticidade, confidencialidade, armazenamento e valor probatório, com requisitos próprios. O art. 6º prevê prazo mínimo de vinte anos do último registro e possibilidade de eliminação nas condições legais, não destruição obrigatória nem autorização para perder documento útil a obrigação de conservação incidente. Confira exceções e requisitos conforme o caso e suporte. A Resolução 2.218/2018 revogou o art. 10 da 1.821/2007; não é a fonte que instituiu o prazo de vinte anos. Confronte a lei e normas atuais antes de usar regra histórica de guarda permanente ou exigência de selo. Pedido de cópia não autoriza descarte, alteração retroativa ou envio inseguro.

5. VIA E URGÊNCIA: diferencie requerimento de acesso, obrigação de fazer/exibição, exibição incidental e produção antecipada de prova, conforme finalidade e resistência. Para tutela, demonstre probabilidade e perigo reais do art. 300 do CPC, com prazo de entrega e medida coercitiva proporcionais; quarenta e oito ou setenta e duas horas não são prazo legal universal de toda cópia. Se adotar tutela antecipada antecedente do art. 303, justifique cabimento, indicação da tutela final e aditamento, observando o regime e a jurisprudência pertinente; não reproduza automaticamente o rito cautelar de exibição do CPC de 1973 ou presuma estabilização automática. Na produção antecipada de prova, respeite os arts. 381 a 383 e seus limites, sem obter condenação indenizatória nesse procedimento.

6. PEDIDOS E ENTREGA: individualize documentos, período, formato legível e seguro, identificação da origem e integridade, com preservação dos originais e informações de terceiros quando necessário. Considere meio eletrônico seguro ou impresso segundo o direito e a opção do titular; não imponha cópia autenticada paga como condição geral. Peça esclarecimento documentado sobre eventual inexistência ou perda, sem presumir que todo registro solicitado exista. Eventual dano moral exige causa, circunstâncias e lesão demonstradas, não decorre automaticamente de qualquer demora ou negativa. Estruture fatos, legitimação, fundamentos, via e competência, urgência quando presente, pedidos, provas e valor da causa compatíveis. Não afirme acesso, fornecimento, protocolo ou ordem já cumpridos.

## Dicas

• O art. 19 da Lei 15.378 assegura ao paciente acesso sem justificativa e cópia sem ônus. Identifique quem está pedindo e seus poderes antes de enviar dados sensíveis.
• LGPD: acesso é art. 18, II; o inciso IV trata de outras providências. A declaração completa do art. 19 tem prazo próprio, que não é prazo judicial universal de entrega do prontuário.
• O sigilo continua após a morte. Documente vínculo e fundamento, confira objeções e conflitos e limite a divulgação quando necessário; parentesco não é senha irrestrita.
• Guarda, cópia, retificação e eliminação são assuntos diferentes. Vinte anos é prazo mínimo legal em regra, com condições e exceções; não é ordem automática de destruir o arquivo.
• Escolha a via conforme acesso ou prova buscados. Demonstre urgência e eventual dano, sem transformar toda negativa em indenização moral automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
