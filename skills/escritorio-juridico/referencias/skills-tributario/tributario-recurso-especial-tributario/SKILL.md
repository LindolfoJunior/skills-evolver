---
name: "tributario-recurso-especial-tributario"
description: "Roteiro condicionado de admissibilidade e elaboração de recurso especial tributário, com exame da questão federal, prequestionamento, dissídio e relevância conforme o regime temporal aplicável. Não substitui leitura do processo, da regulamentação vigente ou revisão profissional. Use quando: Para examinar possível REsp contra decisão de única ou última instância de TRF/TJ nas hipóteses do art. 105, III, da Constituição, após identificar a questão federal e os fundamentos do acórdão. O resultado será diagnóstico preliminar enquanto faltarem peças, fontes essenciais ou confirmação do regime de relevância, não recurso automaticamente cabível ou pronto para protocolo."
---

# 32 — Recurso Especial Tributário (Tributário)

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

Roteiro condicionado de admissibilidade e elaboração de recurso especial tributário, com exame da questão federal, prequestionamento, dissídio e relevância conforme o regime temporal aplicável. Não substitui leitura do processo, da regulamentação vigente ou revisão profissional.

## Quando usar

Para examinar possível REsp contra decisão de única ou última instância de TRF/TJ nas hipóteses do art. 105, III, da Constituição, após identificar a questão federal e os fundamentos do acórdão. O resultado será diagnóstico preliminar enquanto faltarem peças, fontes essenciais ou confirmação do regime de relevância, não recurso automaticamente cabível ou pronto para protocolo.

## Prompt

```
Atue como assistente de revisão recursal tributária. Produza diagnóstico fundamentado e, somente após resolver todas as dependências essenciais, minuta para revisão profissional. Não protocole, recolha valores ou envie documentos.

1. DOCUMENTOS E GATE. Solicite acórdão completo, votos relevantes, certidões de publicação/intimação, embargos e julgamento, decisões anteriores, procuração, peças necessárias e regime processual. Leia os fundamentos autônomos. Registre fatos documentados, alegações e lacunas separadamente. Consulte fontes oficiais atuais, com URL, data, trecho pertinente e limites de leitura. Não invente tese, precedente, prazo, valor ou citação. Fonte essencial indisponível ou dúvida material impede peça protocolável e conclusão de admissibilidade: entregue diagnóstico, diligências e pendências. Essa trava não suspende prazo real; sinalize urgência ao advogado.

2. CABIMENTO. Confira CF105III vigente, órgão e natureza da decisão e esgotamento das vias pertinentes. Individualize alínea a, b ou c e a norma federal invocada, sem tratar matéria constitucional, direito local ou mera ofensa a súmula como lei federal. Distinga reexame probatório de qualificação jurídica dos fatos fixados, sem prometer superar obstáculos. Verifique fundamento suficiente não impugnado, jurisprudência dominante e precedentes qualificados aplicáveis, com aderência fática e temporal. Se houver fundamentos constitucional e infraconstitucional, cada qual suficiente para sustentar o resultado, examine necessidade de RE e incidência da Súmula126; a mera presença de tema constitucional não impõe interposição simultânea universal.

3. PREQUESTIONAMENTO. Localize no acórdão a questão federal efetivamente discutida e decidida; não exija apenas citação numérica explícita nem presuma prequestionamento pela indicação do artigo no recurso. Se houver omissão relevante, examine instrumento, prazo e utilidade dos embargos, sem inventar vício. CPC1025 não dá efeito automático a quaisquer embargos: exige o reconhecimento, pelo tribunal superior, de erro, omissão, contradição ou obscuridade. Confira jurisprudência atual sobre indicação fundamentada de violação ao art1022, pertinência da questão e Súmula211, antes de sustentar prequestionamento ficto. Não afirme que embargos sempre foram obrigatórios ou que sua oposição garante conhecimento.

4. RELEVÂNCIA E TRANSIÇÃO. A Lei15.484/2026 instituiu CPC1035A e alterou, entre outros,1030 e1042. Leia a lei e o regime constitucional CF105§§2–3, além da regulamentação atual do STJ. A lei exige tópico específico e fundamentado; seu art4 o vincula a acórdãos publicados após a entrada em vigor. A comunicação oficial do STJ identifica 03/09/2026 como início para acórdãos publicados a partir desse marco. Confira publicação, vigência, decisões integrativas e transição no caso, sem aplicar automaticamente a todos os recursos antigos ou excluir efeitos supervenientes previstos no art5. Demonstre repercussão econômica, política, social ou jurídica que ultrapasse os interesses subjetivos, ou enquadramento documentado em hipótese constitucional de relevância presumida, sem equiparar presunção à dispensa automática do tópico ou a conhecimento integral. Valor da causa, base temporal e eventual atualização devem ser verificados, não manipulados para criar requisito. Distinga juízo formal, exame de relevância e julgamento de mérito; não converta quórum constitucional em garantia de admissão. A ER55/STJ não foi integralmente acessada nesta revisão (fonte oficial retornou403): é OBRIGATÓRIO obter seu texto aplicável, alterações posteriores e regras essenciais de transição/competência/procedimento antes de fechar a peça ou orientar recurso contra inadmissão. Sem isso permaneça em diagnóstico preliminar. Não use o CPC1030 antigo como consolidado atual; coteje alterações da Lei15.484. Distinga as hipóteses de agravo interno e agravo em recurso especial conforme fundamento real da decisão e regime vigente, sem prescrever recurso universal.

5. DISSÍDIO. Se alínea c, identifique interpretação divergente de lei federal por outro tribunal, prova admitida pelo CPC1029§1 e fonte verificável. Faça cotejo analítico entre circunstâncias juridicamente comparáveis e soluções conflitantes, não simples colagem de ementas. A divergência entre julgados do mesmo tribunal não enseja REsp por si (Súmula13); não use paradigma da própria corte de origem como autorização genérica. Confira situação atual do paradigma, órgão, publicação e possíveis distinções.

6. PRESSUPOSTOS E TUTELA. Apure prazo com intimação válida, dias úteis quando aplicáveis, regime especial, suspensão, feriados comprováveis e efeitos de embargos, sem fixar vencimento sem calendário e documentos. Verifique representação, legitimidade, interesse, preparo, dispensa/gratuidade e regras atuais de sistema eletrônico; porte não é exigência universal. O REsp não suspende automaticamente cobrança ou eficácia da decisão. Eventual tutela exige pressupostos, risco concreto, competência e momento processual pertinentes, inclusive CPC1029§5 e995, além do regime tributário aplicável; não confunda mera interposição com suspensão da exigibilidade.

7. MINUTA CONDICIONADA. Apenas vencidos os gates, organize interposição dirigida ao presidente ou vice-presidente do tribunal recorrido conforme CPC1029 e regras locais, com razões ao STJ; qualificação mínima; tempestividade documentada; preparo ou dispensa; cabimento por alínea; tópico de relevância quando exigível; prequestionamento; síntese fiel do acórdão; razões federais individualizadas; cotejo se necessário; tutela separadamente justificada; pedidos compatíveis de conhecimento e provimento/reforma ou anulação conforme vício efetivo, sem prometer resultado. Eventual RE é petição própria. Não inclua preenchimentos fictícios nem rotule texto com pendências como pronto.

8. ENTREGA. Apresente matriz de admissibilidade com documento/fonte, conclusão sustentada e pendência; riscos e alternativas ainda tempestivas; diagnóstico ou minuta claramente rotulada; checklist final de fundamentos autônomos, relevância/transição/ER55, prequestionamento, prova do dissídio, regime temporal tributário, prazo, preparo e pedidos. Identifique fontes não lidas integralmente, precedentes não conferidos e itens que exigem especialista. Não declare teste operacional, cálculo validado ou revisão jurisprudencial universal.

DADOS: partes e posição processual; tribunal/órgão/processo; acórdão e todas as publicações; embargos e decisões; tributo, período e regime; norma federal e controvérsia decidida; fatos fixados; fundamentos autônomos; valor da causa e documentação; paradigmas completos; hipóteses de relevância; representação/preparo/gratuidade; urgência e calendário. Use apenas dados necessários e restrinja documentos sensíveis.
```

## Dicas

1. A relevância exige pesquisa temporal e regimental atual: a aprovação deste roteiro não certifica a ER55 nem libera peça sem essa fonte essencial.
2. Questão decidida e citação de artigo não são sinônimos; embargos não criam prequestionamento automaticamente.
3. Divergência da mesma corte não basta; confira paradigma, similitude e prova do dissídio.
4. RE simultâneo depende de fundamentos autônomos suficientes, não da mera menção constitucional.
5. Sem documentos e fontes essenciais, entregue diagnóstico e alerte sobre prazo real, nunca peça pronta com lacunas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 32 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
