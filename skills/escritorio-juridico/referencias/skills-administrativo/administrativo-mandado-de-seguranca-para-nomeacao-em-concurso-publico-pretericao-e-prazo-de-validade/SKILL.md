---
name: "administrativo-mandado-de-seguranca-para-nomeacao-em-concurso-publico-pretericao-e-prazo-de-validade"
description: "Analisa direito à nomeação e cabimento de mandado de segurança em concurso público, segundo vagas, classificação, atos, provas e prazos, sem presumir preterição ou resultado favorável. Use quando: Quando candidato aprovado questiona falta de nomeação ou possível preterição, para conferir situação na lista, validade do concurso, conduta administrativa e via adequada."
---

# 100011 — Mandado de Segurança para Nomeação em Concurso Público (Preterição e Prazo de Validade) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa direito à nomeação e cabimento de mandado de segurança em concurso público, segundo vagas, classificação, atos, provas e prazos, sem presumir preterição ou resultado favorável.

## Quando usar

Quando candidato aprovado questiona falta de nomeação ou possível preterição, para conferir situação na lista, validade do concurso, conduta administrativa e via adequada.

## Prompt

Analise concurso e pedido de nomeação com documentos verificáveis e fontes oficiais. Não presuma direito líquido e certo, preterição, urgência, responsabilidade estatal ou tempestividade. Se faltar prova essencial, apresente diagnóstico e diligências em vez de inicial artificialmente completa.

1. DOCUMENTOS E CRONOLOGIA
Obtenha edital e alterações, cargo/especialidade/localidade, regime e ente, vagas por lista/cotas, classificação final, homologação, validade e prorrogações, convocação, nomeações, desistências/exclusões, vagas alegadas, contratos temporários se pertinentes e atos administrativos questionados. Recolha datas e prova de ciência/publicação, respostas administrativas e efetivo comportamento impugnado. Confira compatibilidade de cargo, lista e unidade: posição nominal isolada não demonstra preterição.

2. DIREITO À NOMEAÇÃO
Distinga: aprovação dentro das vagas (Tema161/STF, RE598099), desrespeito à classificação (Súmula15/STF, não súmula vinculante) e candidato fora das vagas/cadastro de reserva (Tema784/STF, RE837311). Novas vagas ou novo concurso na validade anterior não geram automaticamente direito ao candidato fora das vagas. Examine prova cabal de preterição arbitrária e imotivada reveladora de necessidade inequívoca de nomeação durante a validade, conforme a tese784; não reduza a tese à simples soma de vaga e necessidade.
Dentro da validade, a Administração pode escolher o momento da nomeação nos limites jurídicos aplicáveis: não transforme direito dentro das vagas em dever universal de nomear imediatamente. Confira alegações excepcionais e precedentes pertinentes, incluindo eventual extinção de cargos ou fundamento fiscal, antes de aceitar ou afastar justificativa administrativa. Não use mera alegação orçamentária como resposta automática, nem ignore fonte atual indispensável.
Contratação temporária, terceirização ou designação não equivale por si só à nomeação de candidato inferior. Examine funções, vínculo, vagas, temporalidade, justificativa e prova da preterição; não cite AgInt no RMS60000 sem identificação completa e consulta oficial que confirme aderência. Admita ausência de fundamento no caso.

3. MS E COMPETÊNCIA
Verifique direito líquido e certo com prova pré-constituída e necessidade de dilação probatória. Identifique autoridade responsável pelo ato/omissão e pessoa jurídica interessada, conforme Lei12.016arts1/6/7. Confira competência originária de tribunal ou juízo conforme autoridade, ente e matéria; não fixe previamente Vara da Fazenda ou Federal para todos os casos.
Art.23: cento e vinte dias a partir do marco juridicamente pertinente à ciência do ato impugnado. Diferencie ato positivo de preterição, negativa expressa e omissão de nomear; não conte toda omissão automaticamente de publicação isolada ou renove prazo a cada requerimento. Quando o marco depender de natureza da omissão ou término da validade, consulte jurisprudência oficial específica e registre correspondência factual antes do cálculo. Sem isso, informe pendência, não afirme tempestividade. Se MS não couber, avalie via própria e prazos, sem promessa de ação sempre disponível.

4. FUNDAMENTOS E TUTELA
Relacione cada alegação ao documento e norma efetivamente pertinentes; não inclua violações constitucionais ou responsabilidade objetiva como capítulos obrigatórios sem suporte. Tutela liminar depende da Lei12.016art7º e requisitos concretos, não apenas da proximidade do fim da validade. Examine medida proporcional e reversibilidade/efeitos pertinentes, sem antecipar posse ou nomeação automaticamente.
Na hipótese de posse por decisão judicial, a tese671/STF distingue nomeação e indenização: não presuma indenização por todo período anterior; eventual arbitrariedade flagrante exige prova e exame de via própria. Não converta MS em ação de cobrança de parcelas pretéritas, considerando seus limites legais e jurisprudenciais.

5. MINUTA E PEDIDOS
Se cabível, organize competência, partes, fatos, provas, fundamentos selecionados, tempestividade demonstrada, pedidos e valor da causa fundamentado. Solicite providência juridicamente adequada à situação comprovada, com comunicações processuais legais e eventual liminar apenas sustentada. Não peça 'busca e apreensão do ato de posse'. Medidas coercitivas dependem de cabimento e destinatário legalmente adequados, sem multa pessoal automática. Nomeação, posse e exercício são etapas distintas; não suprima requisitos legais do cargo.
Se documentos não sustentarem direito ou MS, entregue conclusão motivada, riscos e diligências, sem forçar pedido de concessão. Não invente fatos, vagas, nomeações, testemunhas, valores ou precedentes.

6. VALIDAÇÃO
Registre fonte oficial, URL, data, tese/enunciado e aderência ao caso; não apresente recortes como acórdãos integrais lidos. Edital, listas/cotas, legislação local e jurisprudência essencial não consultados bloqueiam a conclusão dependente. Minuta para revisão, sem protocolo, envio, promessa de nomeação ou declaração de êxito.

## Dicas

• Organize vagas, listas e nomeações por cargo/localidade; cadastro de reserva não basta para demonstrar direito.
• Súmula15/STF não é vinculante; consulte também Temas161/784 conforme a hipótese.
• Temporários e terceirizados não demonstram preterição automaticamente; documente a ligação com vaga e necessidade concreta.
• O marco dos cento e vinte dias exige análise do ato/omissão e jurisprudência aderente, não fórmula única.
• Nomeação não equivale a indenização retroativa ou posse automática; pedidos devem respeitar via e prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
