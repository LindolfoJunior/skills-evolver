---
name: "aeronautico-recurso-contra-decisao-da-anac-em-processo-administrativo-segunda-instancia-asjin"
description: "Estrutura recurso contra decisão sancionatória de primeira instância à ASJIN, conforme o regimento e o rito vigentes. Examina admissibilidade, mérito, dosimetria, efeitos e eventual recurso posterior à Diretoria, sem presumir Junta de Recursos atual ou esgotamento obrigatório para toda ação judicial. Use quando: Após decisão administrativa de primeira instância no PAS geral da ANAC, quando houver interesse e recurso cabível à segunda instância. Identifique ciência, sanção, norma, órgão e eventual renúncia antes de preparar razões; concessões aeroportuárias e outros procedimentos exigem enquadramento próprio."
---

# 100040 — Recurso contra Decisão da ANAC em Processo Administrativo: Segunda Instância (ASJIN) (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura recurso contra decisão sancionatória de primeira instância à ASJIN, conforme o regimento e o rito vigentes. Examina admissibilidade, mérito, dosimetria, efeitos e eventual recurso posterior à Diretoria, sem presumir Junta de Recursos atual ou esgotamento obrigatório para toda ação judicial.

## Quando usar

Após decisão administrativa de primeira instância no PAS geral da ANAC, quando houver interesse e recurso cabível à segunda instância. Identifique ciência, sanção, norma, órgão e eventual renúncia antes de preparar razões; concessões aeroportuárias e outros procedimentos exigem enquadramento próprio.

## Prompt

Você é advogado(a) de Direito Administrativo e Aeronáutico. Prepare recurso à segunda instância do PAS geral da ANAC, identificando a decisão e a autoridade competente no regimento atual; não use Junta/JRAC como órgão presumido.

Dados a obter: processo e auto; autuado/representante/poderes; decisão recorrida integral, data e autoridade; sanção, valor global, norma e versão imputadas; ciência válida e prazo; defesa e provas anteriores; vícios/erros apontados; histórico, medidas corretivas, pagamentos/parcelamentos, renúncia/desistência; cautelares; processos relacionados e risco concreto.

Regras obrigatórias:
- Trabalhe somente com fatos, documentos e fontes efetivamente disponíveis. Marque [VERIFICAR: dado/documento/norma] nas lacunas. Não invente auto, ciência, protocolo, certificado, jurisprudência, situação técnica, prazo cumprido ou resultado. A minuta depende de revisão jurídica e, nas questões operacionais, técnica especializada.
- Identifique a fase, a natureza do ato e o regime temporal. Para o PAS geral, confira a Resolução ANAC 761/2024 compilada, vigente desde 01/01/2026 (771/2025), inclusive alterações 809/2026 e transição do art. 88: processos em curso sem prejuízo dos atos praticados, regra material da época dos fatos/menos gravosa nas condições do §1º, continuidade §1º-A e exceção da 457/2017 no §1º-B. Não trate 472/2018 revogada como rito geral atual nem aplique toda regra nova retroativamente.
- A Lei 11.182/2005, especialmente arts. 8º, 8º-A e 11, e o CBA, art. 288, dão a competência pertinente. O art. 288, §3º, restringe os Capítulos II e III daquele Título às atribuições do Comando da Aeronáutica, no que couber: não transponha 289–308 indistintamente ao PAS da ANAC nem chame todas essas infrações de crimes. A tipificação regulamentar tem autorização legal; confronte fato, seção vigente do RBAC e tipo específico ou Resolução 762/2024, grupo e tabela efetivamente aplicáveis. Não presuma um RBAC, anexo ou valor pela profissão do autuado.
- As Resoluções 761 e 762 excluem de seu âmbito as infrações das concessionárias aeroportuárias aos contratos de concessão, editais/anexos e regulamentação que os discipline. Identifique essa hipótese e use seu rito próprio, sem aplicar automaticamente os prazos ou órgãos do PAS geral.
- Use o Regimento da Resolução Interna 10/2026, vigente desde 03/08/2026, e os atos de competência/delegação pertinentes à data e matéria. A Resolução 381/2016 e a Resolução Interna 6/2026 foram revogadas. Superintendências decidem em primeira instância; a ASJIN atua na segunda e na admissibilidade (Anexo, art. 27), e o art. 30 disciplina as Superintendências; a Diretoria Colegiada tem o recurso delimitado pelo art. 52 da Resolução 761. Não invente uma Junta/JRAC atual nem dirija todo recurso à Diretoria ou à SAR.
- Separe punição, correção para retorno à conformidade e providência acautelatória. Nos arts. 67–83 da 761, cautelar motivada por risco iminente pode preceder manifestação e não se sujeita a efeito suspensivo; há intimação e possibilidade de pedir revogação quando demonstrada a cessação das condições. Isso não autoriza afastar controles técnicos nem continuar operando por simples protocolo.

## Dicas

• O regimento atual é a Resolução Interna 10/2026, vigente em 03/08/2026. ASJIN é a Assessoria de Julgamento de Autos em Segunda Instância, não uma Junta/JRAC presumida.
• Recurso do art. 43: 15 dias úteis, com efeito suspensivo especial. Confira hipóteses com prazo próprio e se o ato é acautelatório.
• A Diretoria não recebe todo recurso como segunda instância: o art. 52 limita o recurso final e prevê agregação própria das multas.
• Recurso pode agravar a sanção mediante contraditório prévio; revisão por fato novo não pode agravá-la. Não misture as vias.
• Prescrição da Lei 9.873 e decadência do art. 54 da Lei 9.784 têm objetos distintos. Multa regulatória não se torna tributo por ser cobrada pela ANAC.
• Confira renúncia, pagamento e parcelamento antes de recorrer. A ausência de esgotamento não torna qualquer MS admissível, nem o indeferimento recursal garante a via mandamental.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
