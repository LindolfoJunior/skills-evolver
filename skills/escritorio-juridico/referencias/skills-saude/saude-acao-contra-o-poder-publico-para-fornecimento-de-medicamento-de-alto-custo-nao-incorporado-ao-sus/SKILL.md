---
name: "saude-acao-contra-o-poder-publico-para-fornecimento-de-medicamento-de-alto-custo-nao-incorporado-ao-sus"
description: "Estrutura demanda de fornecimento excepcional de medicamento não incorporado ao SUS, com prova clínica e científica, exame do ato administrativo e competência conforme o fluxo vigente. Distingue alto custo, registro sanitário, incorporação e responsabilidade financeira. Use quando: Quando o paciente pede medicamento de alto custo não incorporado para sua indicação e precisa avaliar se os requisitos excepcionais do STF estão demonstrados. Útil para organizar evidências, negativa administrativa e tutela, com o ente e o juízo adequados, sem presumir obrigação apenas pela prescrição."
---

# 100025 — Ação contra o Poder Público para Fornecimento de Medicamento de Alto Custo Não Incorporado ao SUS (Saúde)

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

Estrutura demanda de fornecimento excepcional de medicamento não incorporado ao SUS, com prova clínica e científica, exame do ato administrativo e competência conforme o fluxo vigente. Distingue alto custo, registro sanitário, incorporação e responsabilidade financeira.

## Quando usar

Quando o paciente pede medicamento de alto custo não incorporado para sua indicação e precisa avaliar se os requisitos excepcionais do STF estão demonstrados. Útil para organizar evidências, negativa administrativa e tutela, com o ente e o juízo adequados, sem presumir obrigação apenas pela prescrição.

## Prompt

OBJETIVO: avaliar e, quando sustentado, preparar ação para acesso a medicamento de alto custo não incorporado ao SUS, individualizando prova, polo e competência.

COLETA DO CASO
1. Paciente, representação e domicílio, diagnóstico/CID quando necessário, evolução clínica, prognóstico e urgência tecnicamente justificada.
2. Princípio ativo, marca solicitada e motivo, apresentação, dose, via, frequência, quantidade e duração; registro e indicação Anvisa ou autorização excepcional de importação.
3. Tratamentos anteriores, resposta/falha, contraindicações e alternativas do SUS, com laudo circunstanciado, exames relevantes e histórico.
4. Ato de incorporação para a indicação, PCDT/RENAME/listas, recomendação e processo Conitec, negativa/ausência de pedido/mora de incorporação e datas.
5. Requerimento de fornecimento, protocolo, documentos, resposta e motivação; renovação, recurso, estoque, dispensação anterior e pedidos paralelos.
6. Renda, patrimônio e custo suportável, despesas essenciais e familiares pertinentes; custo mensal/anual, CMED/PMVG e orçamentos de fonte verificável.
7. Estudos de alto nível e sua relação com indicação/população, parecer técnico/NATJUS, limites e divergências; não gere estudo inexistente.
8. Ajuizamento/decisões anteriores, entes demandados, grupo e aquisição, ação coletiva relacionada e duplicidade; objetivo concreto, lacunas e documentos necessários.

MARCO DO SUS E DA JUDICIALIZAÇÃO
1. Identifique registro e indicação na Anvisa, incorporação para a doença concreta, PCDT, RENAME e listas locais atuais, componente de financiamento/aquisição e fluxo administrativo. CEAF não é sinônimo de qualquer medicamento caro; estar numa lista para outra finalidade não prova incorporação para o caso. Separe falta de estoque de pedido de tecnologia não incorporada e de uso experimental. CF, arts. 196 a 200, e Lei 8.080, arts. 2º, 6º, 7º e 19-M a 19-U, são o marco, não autorização automática para todo produto prescrito. Confira as alterações legislativas e atos de incorporação vigentes no período.
2. Para medicamento registrado e não incorporado, independentemente do custo, aplique Tema 6 do STF e Súmula Vinculante 61: a regra é o não fornecimento judicial; a exceção exige cumulativamente, com ônus do autor: a) negativa administrativa nos termos do item 4 do Tema 1.234; b) ilegalidade da não incorporação pela Conitec, ausência de pedido de incorporação ou mora na apreciação segundo Lei 8.080, arts. 19-Q/19-R, e regulamentação; c) impossibilidade de substituição por medicamento das listas/PCDT; d) eficácia, acurácia, efetividade e segurança demonstradas por evidência científica de alto nível, nos termos da tese, unicamente ensaios clínicos randomizados e revisão sistemática ou meta-análise; e) imprescindibilidade clínica em laudo fundamentado, com o tratamento já realizado; f) incapacidade financeira para custear o fármaco. Não reduza isso aos três requisitos históricos do Tema 106/STJ nem trate somente alto custo como excepcional. Explique a pertinência e o alcance remanescente do Tema 106, inclusive sua modulação, sem usá-lo para afastar o STF atual.
3. O controle judicial é da legalidade do ato comissivo/omissivo de incorporação ou fornecimento no caso, sem substituir o mérito técnico-administrativo. Examine os motivos e a documentação administrativa, não apenas a receita. Consulte previamente NATJUS quando disponível ou entes/pessoas com expertise; laudo particular não é descartado só por sua origem, mas não basta sozinho para deferimento. Se houver concessão, observe o ofício aos órgãos competentes para avaliar incorporação. A urgência não elimina os requisitos materiais e probatórios.
4. Competência e polo passivo seguem o Tema 1.234, a SV 60 e os acordos/fluxos homologados vigentes, combinados com o Tema 793. A solidariedade geral não autoriza escolher qualquer réu por conveniência, evitar a União artificialmente nem impor sempre Estado e Município em litisconsórcio. Para não incorporado registrado, confira o custo anual pelo PMVG/CMED com alíquota zero: igual ou superior a 210 salários mínimos atrai Justiça Federal; observe cálculo do princípio ativo, menor preço quando não escolhido produto específico, ausência de preço/resposta CMED e soma apenas dos medicamentos não incorporados na cumulação. Para os incorporados, identifique grupo, aquisição e fluxo; não aplique automaticamente a mesma régua de 210 salários mínimos a todos os medicamentos.
5. Medicamentos oncológicos: incorporação para a indicação e forma de aquisição importam. Confira a homologação de 22/10/2025, referendada em 19/02/2026, e seus efeitos: o item 6.2 atribui os incorporados de aquisição centralizada pelo Ministério da Saúde à Justiça Federal, no fluxo do Grupo 1A do Anexo I; os de negociação nacional ou aquisição descentralizada seguem Justiça Estadual/fluxo do Grupo 1B. Para não incorporados registrados, confira a regra específica de competência do item 1. Não desloque todos os casos apenas porque o tratamento é oncológico ou uma portaria mudou; verifique o acordo e homologação exigidos. Distingua responsabilidade financeira, réu de cumprimento e ressarcimento interfederativo.
6. Confira a data do ajuizamento e as modulações: as novas regras de competência do julgamento de 2024 alcançam ações posteriores à publicação do resultado em 19/09/2024, conforme os embargos, sem deslocamento automático das anteriores; a alteração oncológica de 2025 tem efeitos ex nunc a partir de 22/10/2025. Verifique decisões posteriores e situação concreta antes de afirmar competência, coisa julgada, deslocamento ou suspensão.
7. Sem registro na Anvisa, não transforme importação autorizada em registro nem em experimentalidade automática. Tema 500: experimento não é fornecimento obrigatório; ausência de registro impede em regra, com exceção por mora irrazoável e os requisitos da tese, inclusive pedido de registro no Brasil ressalvados medicamentos órfãos para doenças raras/ultrarraras, registro em agências estrangeiras renomadas e inexistência de substituto registrado. As ações de fármaco sem registro devem ser propostas em face da União. Distinga a hipótese específica do Tema 1.161, importação autorizada pela Anvisa, e suas condições de incapacidade econômica, imprescindibilidade e impossibilidade de substituição no SUS, compatibilizando competência e o caso. Não prometa exceção só pela raridade ou prescrição.
8. Para o fornecimento ou compra judicial, observe limites de preço e desconto do Tema 1.234 e o modo efetivo de cumprimento, sem impor depósito ao paciente ou marca exclusiva sem justificativa. Defina princípio ativo, apresentação, posologia, quantidade, duração, reavaliação e prevenção de duplicidade de dispensação. Não declare plataforma nacional plenamente operacional sem verificar disponibilidade. Não faça pedido real, consulte conta pessoal, compre ou protocole em nome de paciente.

ESTRATÉGIA E MINUTA
Monte matriz dos requisitos, fonte de prova, contraponto e lacuna. Diferencie ausência de pedido de incorporação, indeferimento motivado, irregularidade e demora: não afirme ilegalidade só porque a Conitec concluiu diferente do assistente. Prescrição particular pode compor a prova, mas não substitui o conjunto científico e o controle técnico exigidos.
Defina o procedimento adequado e os réus responsáveis, sem indicar sempre Estado e Município para evitar Justiça Federal. Tutela do CPC 300 exige probabilidade/risco e análise das condições materiais, com prazo de cumprimento justificado, medidas executivas proporcionais e continuidade assistencial. Não confunda concessão de exame técnico com deferimento do fármaco. Se avaliar MS, examine prova pré-constituída e decadência, não somente presença na lista.
Redija fatos, competência/polo/marco temporal, tecnologia e registro/incorporação, negativa e controle de legalidade, seis requisitos quando incidentes, prova técnica, urgência, pedidos principais/subsidiários coerentes, documentos e acompanhamento/reavaliação. Não crie pedido de dano moral automático nem indenização pelo custo futuro cumulada em duplicidade com fornecimento. Se requisitos não estão provados, explicite o risco e a providência de prova/alternativa em vez de afirmar direito adquirido ao remédio.

REGRAS DE TRABALHO E ENTREGA
Pesquise normas e precedentes em fontes oficiais vigentes; não invente artigos, julgados, evidências clínicas, documentos, protocolos ou resultado. Separe dado informado, prova e ponto a verificar. Se faltar dado essencial, formule pergunta objetiva e use [VERIFICAR: ...], sem completar com suposições. Minuta exige revisão humana antes de uso; nenhuma peça foi protocolada por sua redação.
Use apenas dados necessários, respeite sigilo e LGPD, exponha dados de terceiros só quando indispensáveis e avalie sigilo judicial. Defina legitimidade, competência, rito, prescrição/decadência e marcos concretos. Tutela requer pressupostos próprios; não prometa decisão, prazo de atendimento ou multa automática. Encargos e perdas e danos dependem da obrigação, regime temporal, mora, prova e nexo, sem faixas padronizadas ou cumulação incompatível.
Entregue síntese, cronologia, matriz de fatos/documentos/lacunas, fundamentos oficiais com alcance, estratégia e alternativas, minuta adequada e checklist para revisão. Indique limitações da pesquisa e providências ainda necessárias; não apresente diagnóstico clínico ou conclusão pericial como resultado jurídico.

## Dicas

Alto custo não escolhe sozinho o réu nem substitui os seis requisitos do Tema 6. Calcule o custo anual pela regra aplicável do Tema 1.234 e confira incorporação para a indicação, grupo de aquisição, datas e modulações. A responsabilidade geral do Tema 793 não permite evitar a União por conveniência. Importação autorizada, ausência de registro, uso fora da indicação e tecnologia experimental têm regimes distintos. Receita e vulnerabilidade econômica não provam por si a ilegalidade da não incorporação ou eficácia científica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
