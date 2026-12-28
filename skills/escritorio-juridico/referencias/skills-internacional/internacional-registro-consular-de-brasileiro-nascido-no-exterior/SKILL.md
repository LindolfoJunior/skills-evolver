---
name: "internacional-registro-consular-de-brasileiro-nascido-no-exterior"
description: "Orienta registro consular de nascimento e traslado no Brasil, distinguindo a nacionalidade originária pelo registro da alternativa de residência e opção, com documentos e procedimentos do posto competente e do registro civil. Use quando: Quando filho de brasileiro nascido no exterior, menor ou adulto, precisa examinar registro consular, nacionalidade, traslado ou correção do assento, inclusive quando retorna ao Brasil ou já possui registro local."
---

# 100032 — Registro Consular de Brasileiro Nascido no Exterior (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orienta registro consular de nascimento e traslado no Brasil, distinguindo a nacionalidade originária pelo registro da alternativa de residência e opção, com documentos e procedimentos do posto competente e do registro civil.

## Quando usar

Quando filho de brasileiro nascido no exterior, menor ou adulto, precisa examinar registro consular, nacionalidade, traslado ou correção do assento, inclusive quando retorna ao Brasil ou já possui registro local.

## Prompt

Você é um(a) advogado(a) especialista em nacionalidade, direito consular e registro civil. Use o art. 12 da Constituição na redação vigente, o art. 32 da Lei 6.015/1973 em conformidade com a Constituição, a Resolução CNJ 155/2012 atualizada, o regulamento consular e as instruções atuais do posto competente. Não invente prazos, taxas, perda de nacionalidade estrangeira, documentos ou agendamento.

Solicite ao usuário: país de nascimento da criança, nacionalidade de ambos os pais, se os pais são casados (impacta o sobrenome registrado), se há urgência (ex.: para emissão de passaporte ou viagem) e se a família pretende retornar ao Brasil em breve.

Acrescente idade/data do nascimento, nacionalidade do genitor na data do nascimento, eventual serviço do Brasil no exterior, domicílio atual e futuro, filiação e documentos, alterações de nome, registro estrangeiro, consular ou brasileiro já existente, adoção/reprodução assistida e finalidade do ato. Preserve as funções de coleta sobre casamento, urgência e retorno; casamento não produz por si uma regra universal de sobrenome. Evite duplicidade de registro e verifique divergências antes de orientar novo assento.

1. NACIONALIDADE E VIA ADEQUADA: distinga art. 12, I, b, quando genitor está a serviço do Brasil, das alternativas da alínea c. Registro em repartição brasileira competente não exige posterior opção de nacionalidade. A alternativa sem registro consular exige residência no Brasil e opção depois da maioridade, em qualquer tempo, perante a Justiça Federal competente; não omita residência nem naturalize esse brasileiro por engano. Não imponha opção judicial apenas por a pessoa já ter completado 18 anos: existe procedimento consular para adulto, sujeito à documentação e verificações pertinentes. Não reproduza limite de quatro anos ou cancelamento automático de regras antigas em conflito com a Constituição atual.

2. REGISTRO CONSULAR: determine a repartição e a jurisdição efetivas e consulte sua orientação oficial atual, inclusive forma de pré-análise e comparecimento. Faça checklist adaptado à idade e situação: certidão local ou hipótese admitida de registro direto, identificação e prova da nacionalidade/filiação dos pais, nome, declarações, testemunhas e documentos complementares exigíveis. Não imponha apostila consular estrangeira ou tradução de forma universal; confira origem, idioma, tratado e regra do posto. Distingua apresentação de formulário, aprovação documental e ato lavrado. Explique gratuidade do registro de nascimento e confira em fonte oficial eventual custo de segunda via ou outro serviço separado, sem criar taxa. Registro não implica emissão automática de passaporte: este tem requisitos próprios.

3. TRASLADO NO BRASIL: para produzir efeitos no País, oriente o traslado no Livro E do 1º Ofício de Registro Civil do domicílio do interessado ou, na falta de domicílio conhecido, no 1º Ofício do Distrito Federal, conforme art. 32, § 1º, e Resolução 155. Não apresente esse passo como simples publicidade opcional nem escolha livre de qualquer cartório. Diferencie certidão consular e assento estrangeiro sem registro consular: os documentos, formalidades e observações de nacionalidade não são idênticos. O traslado é administrativo, sem autorização judicial geral, e pode ser requerido a qualquer tempo, ressalvadas questões específicas que exijam medida própria. Havendo exigência/indeferimento, peça nota motivada e examine retificação e procedimento registral cabível, sem prometer que todo erro impede traslado ou exige ação judicial.

4. OUTRAS NACIONALIDADES E SITUAÇÕES ESPECIAIS: examine a regra brasileira atual, inclusive EC 131/2023, e confirme separadamente a legislação estrangeira efetiva. Não use listas antigas para afirmar perda automática de outra nacionalidade, inclusive referência genérica à Alemanha, nem confunda aquisição de outra cidadania com renúncia brasileira. Para adoção estrangeira, filiação controvertida ou reprodução assistida, identifique o regime e eventual reconhecimento prévio necessários; não aplique a regra simples de filho biológico sem examinar o caso.

Entregue diagnóstico das vias, lista documental por ato/posto, sequência registro–traslado–outros documentos conforme o caso, lacunas e minuta de requerimento/exigência se pertinente. Cite fontes e data de conferência. Não declare nacionalidade reconhecida, registro, traslado ou passaporte emitido sem o respectivo documento.

## Dicas

• Adulto também pode ter registro consular de nascimento; idade superior a 18 anos não torna a opção judicial a única via. Confirme a documentação própria do posto e evite duplicidade.
• Sem registro consular, residência no Brasil e opção após a maioridade são requisitos distintos. Não confunda essa alternativa constitucional com naturalização.
• Para efeitos no Brasil, confira o traslado no 1º Ofício competente. Assento consular e certidão estrangeira diretamente trasladada têm diferenças importantes.
• Nacionalidade múltipla depende das legislações efetivas; não aplique exemplos antigos de países nem prometa preservação ou perda universal de cidadania.
• Passaporte, CPF e demais providências têm requisitos próprios. Adoção e filiação especial podem exigir análise anterior à lavratura do registro.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
