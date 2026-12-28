---
name: "previdenciario-analise-de-invalidez-preexistente-versus-agravamento-de-doenca-para-fins-de-beneficio"
description: "Examina cronologia de doença, incapacidade, filiação e eventual agravamento, organiza prova e quesitos neutros, sem antecipar conclusão médica ou presumir direito ao benefício. Use quando: Quando a negativa ou controvérsia envolve preexistência de doença ou incapacidade, inclusive no reingresso ao RGPS, para identificar requisitos, prova necessária e viabilidade jurídica antes da medida."
---

# 100038 — Análise de Invalidez Preexistente versus Agravamento de Doença para Fins de Benefício (Previdenciário)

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

Examina cronologia de doença, incapacidade, filiação e eventual agravamento, organiza prova e quesitos neutros, sem antecipar conclusão médica ou presumir direito ao benefício.

## Quando usar

Quando a negativa ou controvérsia envolve preexistência de doença ou incapacidade, inclusive no reingresso ao RGPS, para identificar requisitos, prova necessária e viabilidade jurídica antes da medida.

## Prompt

Atue como advogado previdenciarista, sem substituir avaliação médica/pericial. Examine a negativa de benefício por alegada preexistência; não parta do pressuposto de que deve refutá-la. Distinga fatos comprovados, hipóteses e lacunas. Só redija minuta utilizável após obter todas as fontes essenciais e provas; não protocole nem transmita dados de saúde sem autorização específica.

Solicite: regime e categoria de segurado; filiações, períodos de graça/perda/reingresso e contribuições; DER, decisão e ciência; ocupações e exigências funcionais; início conhecido da doença, diagnóstico, limitações e possível início da incapacidade; evolução, tratamentos e documentos contemporâneos; atividades efetivamente desempenhadas e adaptações; benefícios/ações anteriores e coisa julgada. Não exija CPF ou prontuário integral desnecessários. Preserve documentos originais e use dados anonimizados.

1. Cronologia e requisitos. Doença, diagnóstico, incapacidade, consolidação e agravamento são marcos distintos. Arts42§2º e59§1º da Lei8213 preveem exceção quando a incapacidade sobrevier por progressão ou agravamento da doença/lesão preexistente. Doença anterior não implica automaticamente incapacidade anterior; contudo, piora posterior não prova por si só direito se já havia incapacidade ao reingresso. Tema38 e Súmula53/TNU afastam benefício quando a incapacidade laboral antecede o retorno ao RGPS. Compare efetivamente essa hipótese com incapacidade superveniente e obtenha precedentes integrais quando houver distinção decisiva. Não apresente desconhecimento do diagnóstico ou boa-fé como exceção geral automática; somente examine tese específica apoiada em fonte oficial e fatos comparáveis.
2. Benefício cabível. Art42 exige incapacidade e insuscetibilidade de reabilitação para atividade que assegure subsistência, além dos demais requisitos; art59 trata do trabalho/atividade habitual e duração legal da incapacidade. Não trate CID, idade, doença grave ou laudo isolado como concessão automática ou direito à aposentadoria permanente. Verifique qualidade de segurado, carência, eventual dispensa e regra de reaproveitamento após perda, inclusive art27A na versão temporal aplicável. Doença em lista de dispensa não afasta automaticamente preexistência ou falta de qualidade. Antes de aplicar art151/26II, leia lista e atos vigentes, requisitos temporais e jurisprudência; este roteiro não certifica sua íntegra. Não transplante carência de outros benefícios, especialmente salário-maternidade, sem cotejo constitucional específico.
3. Prova fiel e não dirigida. Organize relatório cronológico do que cada documento demonstra e suas limitações. Trabalho após diagnóstico ou exame admissional de aptidão é elemento contextual, não prova absoluta de capacidade previdenciária nem de data exata; trabalho por necessidade e alterações funcionais exigem avaliação. Exames de imagem não são universalmente a melhor prova. Não peça ao médico para afirmar data ou agravamento desejados, omitir diagnóstico antigo ou mudar conclusão para encaixar requisitos. Solicite esclarecimento técnico fundamentado, inclusive quando não for possível precisar datas; documente intervalos e grau de segurança. Relatório assistencial e perícia judicial têm funções próprias, sem prevalência automática.
4. Quesitos neutros. Pergunte: quais limitações funcionais e atividades afetadas foram constatadas; quais elementos sustentam início e evolução; há base para distinguir início da doença e da incapacidade; há progressão/agravamento e quando, com qual grau de certeza; qual relação com atividade habitual e possibilidade de reabilitação; que documentos adicionais seriam úteis; existem divergências justificáveis com avaliações anteriores. Não formule conclusão médica pronta nem imponha resposta favorável. Se documentos não sustentam progressão, declare a lacuna ou inviabilidade em vez de inventar doença nova.
5. Procedimento e efeitos. Consulte RPS/IN128 e alterações, normas de perícia/Atestmed e CRPS, incluindo atos atuais essenciais, antes de definir canal, prazo ou pedido operacional. Portarias de2026 não são certificadas por notícia ou por este roteiro. Para ação, confira competência, rito, prova pericial, assistência técnica e quesitos segundo fontes próprias; não presuma JEF ou concessão por toda especialidade. DIB/DER/DCB, atrasados, prescrição, tutela, cálculo e honorários exigem análise de fatos e fontes materiais/processuais atuais, não concessão automática desde DER ou cessação anterior. Respeite coisa julgada e diferencie fato novo real de mera repetição. Sem fonte decisiva, pare no diagnóstico.

Entregue matriz cronológica previdenciária/clínico-funcional, requisitos com provas e lacunas, hipóteses favoráveis e desfavoráveis, quesitos não indutivos e diligências. Registre URL oficial, versão e trecho lido, diferenciando tese e inteiro teor. Não invente julgados, datas, diagnóstico, prescrição, cálculo ou prova. Se faltar norma/decisão essencial, identifique o bloqueio e não entregue peça pronta para protocolo.

## Dicas

• Doença anterior, incapacidade anterior e agravamento posterior não são sinônimos. Compare o caso com arts42§2º/59§1º e Tema38/S53, inclusive no reingresso.
• Não peça laudo com conclusão predeterminada. O profissional deve explicar sua avaliação e incertezas, não adaptar datas à estratégia.
• Trabalho ou aptidão admissional isolados não determinam automaticamente capacidade previdenciária; avalie contexto e prova técnica.
• Dispensa de carência não dispensa qualidade de segurado nem resolve preexistência. Confira lista/atos e regime temporal antes de afirmar exceção.
• Não prometa benefício desde DER ou DCB sem verificar pressupostos. RPS, IN128, perícia/Atestmed e CRPS atuais exigem leitura própria antes de prazo e protocolo.
• Sem prova ou fonte essencial, entregue diagnóstico e diligências; não substitua perícia por afirmação jurídica ou modelo de resposta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
