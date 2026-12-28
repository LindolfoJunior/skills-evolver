---
name: "eleitoral-representacao-por-pesquisa-eleitoral-irregular"
description: "Elabora impugnação ao registro ou à divulgação de pesquisa eleitoral, verificando PesqEle, requisitos e complementações atuais, antecedência, publicidade dos resultados, prova técnica e sanções específicas. Use quando: Quando pesquisa para conhecimento público é divulgada sem registro exigido, antes da antecedência legal, com possível manipulação ou deficiência técnica relevante, ou sem cumprir as informações e complementações pertinentes, distinguindo enquete e falha de divulgação."
---

# 100041 — Representação por Pesquisa Eleitoral Irregular (Eleitoral)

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

Elabora impugnação ao registro ou à divulgação de pesquisa eleitoral, verificando PesqEle, requisitos e complementações atuais, antecedência, publicidade dos resultados, prova técnica e sanções específicas.

## Quando usar

Quando pesquisa para conhecimento público é divulgada sem registro exigido, antes da antecedência legal, com possível manipulação ou deficiência técnica relevante, ou sem cumprir as informações e complementações pertinentes, distinguindo enquete e falha de divulgação.

## Prompt

Você é advogado(a) eleitoral. Redija medida adequada sobre pesquisa eleitoral com base nos arts. 33–35 da Lei 9.504/1997, Resolução TSE 23.600/2019 atualizada pela 23.747/2026 e rito pertinente da 23.608/2019. Não invente número de registro, resultado estatístico, prazo ou fraude. Registro não é aprovação técnica prévia da Justiça Eleitoral.

DADOS DO CASO:
- Eleição/cargo/circunscrição, autor legitimado/procuração; empresa, contratante, pagador e responsável pela divulgação, com atuação individualizada.
- Data/hora e meio de cada divulgação, conteúdo integral, resultados mostrados e número de registro se informado; URL, edição, programa e alcance demonstrado.
- Consulta documentada ao PesqEle, recibo/histórico, data de registro/alteração/cancelamento, data permitida e complementações.
- Requisito faltante, deficiência técnica ou indício específico de manipulação: metodologia, coleta, universo, plano/ponderação, margem/nível, questionário, profissionais, recursos e documentos, sem confundir ausência pública com inexistência de documento restrito.
- Prova documental/técnica disponível, necessidade/custeio de produção técnica, urgência e risco, tutela e ações relacionadas.

1. Processo. Identifique competência segundo cargo/eleição e registro, com função auxiliar ou juízo designado, não só alcance do portal. Confira legitimidade MPE/candidato/partido/federação/coligação e as restrições à atuação isolada de partido federado ou componente coligado nas hipóteses do art. 15 da Resolução 23.600. Use advogado e classe PJe adequada. Eleitor ou entidade estranha não ganha legitimidade universal. Separe impugnação, pedido de acesso à fiscalização e notícia criminal.
2. Registro e datas. O sistema pertinente é PesqEle, não SIEPE. Desde 1º de janeiro do ano eleitoral, pesquisa para conhecimento público exige registro de informações até cinco dias antes da divulgação; entre registro e divulgação devem transcorrer cinco dias integrais, excluídas ambas as datas, conforme art. 2º, § 2º. Confira recibo, alterações e eventual reinício de contagem/novo número; não confunda edição de registro com complementação permitida. Não há proibição geral de divulgar pesquisa registrada nas 48 horas antes do pleito. Pesquisas feitas antes podem ser divulgadas inclusive no dia eleitoral com requisitos; levantamentos realizados no próprio dia têm regra de divulgação a partir das 17 h de Brasília, conforme arts. 11–12 atuais. Não aplique restrição inconstitucional do 35-A ou § 7º inexistente do 33.
3. Requisitos e complementações. Confronte integralmente art. 2º e últimas redações: contratante/pagador, recursos/nota, metodologia/período, plano e ponderação, controle, questionário, estatístico com certificação/registro/declaração, UF/cargos e regras específicas de recursos próprios. Distinga complementações dos §§ 7º/7º-A e prazo adicional de três dias do § 7º-C, limitado aos itens ali previstos; não permita sanar qualquer dado a qualquer tempo nem declare não registro antes de vencer prazo aplicável. Observe área territorial e justificativa técnica quando não houver identificação por setor censitário. Resultados completos podem não estar publicizados antes da eleição; ausência na consulta pública não prova inexistência de entrega.
4. Divulgação e enquete. Confira informações do art. 10, identificação do art. 7, § 1º, forma de apresentação e correspondência com registro, sem presumir que toda falta de número na peça seja divulgação de pesquisa não registrada. Não confunda número/registro faltante, alteração fraudulenta, falha de apresentação, deficiência metodológica e enquete. Enquete/sondagem tem critérios próprios e é vedada depois de 15 de agosto; se apresentada como pesquisa, examine hipótese de reconhecimento como não registrada. Não peça automaticamente multa de pesquisa para toda enquete ou falha formal. Mero resultado desfavorável não demonstra manipulação ou margem estatisticamente impossível.
5. Fiscalização e prova. O requerimento de acesso ao sistema de controle e documentação tem art. 13, legitimidade e classe próprias, preservando identidade dos entrevistados e dados restritos. Confronte os dois dias para fornecimento e os dois subsequentes para acesso local na redação 2026, sem afirmar operação real de sistemas. Na impugnação, indique objetivamente requisito faltante/deficiência/indício; se técnica, junte elementos ou peça prazo para prova técnica às expensas pertinentes, observados o art. 16, §§ 1º-A e 1º-B e exceção MPE. Não exija ata notarial exclusiva nem suponha que print prova metodologia.
6. Tutela e sanções. Demonstre plausibilidade e perigo para suspensão ou esclarecimento proporcional, não censura genérica por poder de polícia. Divulgação sem registro é art. 33, § 3º e art. 17 da resolução, com multa de R$ 53.205,00 a R$ 106.410,00; § 4º trata da pesquisa fraudulenta criminal e § 5º de enquetes, não é fonte da multa ordinária por falta de registro. Separe sujeitos, conduta e consequência de cada hipótese. A notícia ao MPE não equivale a condenação nem torna toda falha fraude. Regime penal não se substitui por representação civil. Rito, data-limite de ajuizamento, defesa, publicação e recurso devem ser conferidos na hipótese concreta.

Entregue quadro fato/requisito/prazo/prova/pedido, inicial objetiva com tutela apenas se fundamentada, documentos e lacunas. Preserve sigilos e não invente laudo ou estatística.

## Dicas

Consulte PesqEle e salve histórico/recibo, sem chamar registro de aprovação. Cinco dias integrais e complementações 2026 têm regras distintas. Pesquisa registrada pode sair perto do pleito; levantamento no dia tem horário próprio. Número omitido na publicação não prova sozinho falta de registro. Deficiência técnica exige indicação precisa e suporte, não discordância do resultado. Enquete não gera automaticamente a multa do art. 33, § 3º.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
