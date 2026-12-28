---
name: "previdenciario-reconhecimento-de-qualidade-de-dependente-para-fins-de-pensao-por-morte"
description: "Diagnostica a qualidade de dependente para pensão por morte, organiza prova e requisitos temporais e prepara medida adequada somente após verificar legislação, precedentes e procedimento aplicáveis. Use quando: Quando a condição de dependente é controvertida, negada ou insuficientemente documentada, antes de formular habilitação, recurso ou ação, sem pressupor que o benefício é devido."
---

# 100013 — Reconhecimento de Qualidade de Dependente para Fins de Pensão por Morte (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnostica a qualidade de dependente para pensão por morte, organiza prova e requisitos temporais e prepara medida adequada somente após verificar legislação, precedentes e procedimento aplicáveis.

## Quando usar

Quando a condição de dependente é controvertida, negada ou insuficientemente documentada, antes de formular habilitação, recurso ou ação, sem pressupor que o benefício é devido.

## Prompt

Atue como advogado previdenciarista. Analise a condição de dependente e os demais pressupostos de pensão por morte. Não presuma procedência, dependência absoluta, exclusividade econômica, incapacidade civil ou necessidade de curatela. Entregue diagnóstico e diligências antes de redigir minuta utilizável; falta de fonte essencial bloqueia conclusão concreta e peça final. Nenhum protocolo ou divulgação de dados sem autorização específica.

Solicite: regime/ente, óbito, qualidade de segurado e aposentadoria do instituidor; relação alegada e datas, idade, estado civil, emancipação e condição relevante de invalidez/deficiência; requerimentos/decisões/ciência; outros dependentes e pagamentos existentes; documentos contemporâneos, decisões de família e extensão de seus efeitos; finalidade e via pretendida. Use identificação anonimizada e apenas dados necessários, especialmente de crianças, saúde e terceiros.

1. Classes e prova. No RGPS, examine art.16 da Lei8213 na versão aplicável: cônjuge/companheiro e filho não emancipado menor de21 ou inválido ou com deficiência intelectual, mental ou grave; pais; irmão não emancipado menor de21 ou nas condições previstas no incisoIII. A existência de classe anterior exclui as seguintes. A presunção do §4º não dispensa prova do vínculo e dos requisitos; não a qualifique indiscriminadamente como absoluta. Para pais e irmãos verifique dependência econômica e critérios jurisprudenciais específicos, sem exigir exclusividade por fórmula genérica. Para enteado, tutela e guarda, coteje Lei15108/2025 e decisões constitucionais/temporalidade antes de usar EC103art23§6 original. Não declare que sentença de curatela seja requisito universal para deficiência nem que invalidez em qualquer momento assegure pensão: datas e critérios exigem fontes específicas.
2. União estável/dependência econômica. Art.16§5º prevê início de prova material contemporânea produzido no período de até24 meses anteriores ao fato gerador, com exceção de força maior/caso fortuito conforme regulamento. Tema371/TNU aplica essa exigência também em juízo e delimita incidência aos fatos geradores a partir da vigência da MP871/2019, não apenas da lei de conversão. Separe §6º, relativo à prova da duração mínima da união na hipótese legal, do recorte de contemporaneidade do §5º. Não transforme prazo de24 meses em duração mínima universal da convivência nem imponha documentos em cada mês. A Súmula63/TNU, alterada em18/9/2025, preserva a dispensa de início material no recorte anterior à MP, não determina universalmente que testemunhas sejam insuficientes. Não reproduza a redação antiga sem ressalva temporal. Avalie conteúdo, autoria, data e vínculo de cada documento, sem número fixo universal de testemunhas ou garantia por escritura isolada. Para a definição concreta de início de prova material, exceção, impedimentos matrimoniais ou relações simultâneas, obtenha regulamento e julgados específicos antes de concluir.
3. Demais requisitos e termo inicial. Reconhecer vínculo não prova sozinho qualidade de segurado, exceções ou todos os requisitos da pensão. Separe carência de requisitos de duração e consulte fontes próprias. Arts74/76 distinguem prazos de requerimento e habilitação posterior; não escreva genericamente90 dias para todos nem use DIP como sinônimo de termo inicial jurídico. Considere a regra legal de180 dias para filhos menores de16 e90 para os demais no regime a que se aplica, sem retroagir a redação atual a qualquer óbito. Incapacidade não elimina automaticamente os efeitos de habilitação tardia: Tema223/TNU atual, com embargos de2021, trata de outro dependente previamente habilitado e recebendo. Não prometa valores desde o óbito apenas por sentença posterior ou condição pessoal. Para exceções, cronologia controvertida, prescrição e coisa julgada, obtenha íntegros os julgados relevantes.
4. Valor, duração e demais beneficiários. Identifique regime temporal, EC103art23 quando aplicável e legislação local em RPPS; não aplique100% ou reversão de cotas universalmente. Diferencie formação do total e rateio; novo dependente pode alterar ambos. Atos atuais que atualizam faixas etárias/duração devem ser verificados, pois o art.77 em compilação pode reproduzir idades históricas. Não conclua vitaliciedade sem regra vigente. Considere participação dos atingidos, representação, eventual MP e sigilo em fontes processuais próprias. Arts74§§3º–6º permitem hipóteses de reserva/rateio provisório e contemplam cobrança; não prometa pagamento imediato nem irrepetibilidade universal.
5. Via e pedidos. Examine decisão real, interesse, competência, partes, rito, prazo, RPS/IN128 e alterações, CRPS e canais atuais antes de recomendar recurso ou ação. Não trate ação declaratória familiar e pretensão previdenciária como intercambiáveis nem todo caso como JEF. Se houver tutela, demonstre requisitos com prova e riscos, sem deduzir urgência de uma dependência econômica exclusiva não provada. Nenhum cálculo de atrasados, índice, honorários ou prazo concreto sem fontes pertinentes atuais e memória conferível; considere EC136 quando aplicável, sem SELIC universal indefinida.

Entregue quadro de requisitos/provas/lacunas, regime temporal, conclusões favoráveis e desfavoráveis justificadas, diligências e vias possíveis. Registre URL oficial, versão e trecho efetivamente lido, distinguindo tese de acórdão integral. Se fontes essenciais ou fatos faltarem, pare na análise preliminar e indique exatamente o bloqueio; somente após suprimento redija minuta adequada. Não invente prova, precedente, prazo ou direito.

## Dicas

• Tema371/TNU fixa a incidência temporal da prova material a partir da MP871/2019 e também no processo judicial; não use somente a data da Lei13846.
• Súmula63 atual foi alterada em2025: o texto antigo não pode ser aplicado universalmente. A regra de24 meses não é duração mínima universal de união estável.
• Presunção legal de dependência não dispensa comprovar o vínculo; deficiência não equivale a incapacidade civil nem exige curatela automática.
• Confira idades e duração nos atos atuais; não copie tabela histórica de uma compilação como vigente para qualquer óbito.
• Separe reconhecimento, concessão, reserva, termo inicial e cobrança. Não prometa retroativos automáticos ou exclusividade econômica não demonstrada.
• Sem normas operacionais e julgados essenciais, entregue diagnóstico/diligências, não peça pronta ou cálculo definitivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
