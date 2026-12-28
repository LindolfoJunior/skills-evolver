---
name: "militar-pedido-de-indulto-e-comutacao-em-materia-penal-militar"
description: "Examina indulto ou comutação de pena criminal militar segundo o decreto presidencial efetivamente aplicável, com cálculo e exclusões próprios e pedido ao órgão competente, distinguindo clemência individual de reconhecimento judicial de benefício coletivo. Use quando: - Quando condenação e cumprimento de pena podem se enquadrar em decreto presidencial de indulto ou comutação, com data de referência, frações e exclusões comprovadas. - Para requerer ao juízo competente o reconhecimento de benefício coletivo já concedido por decreto e adequação da execução. - Para avaliar pedido individual de clemência e seu encaminhamento próprio, sem remeter automaticamente todo incidente ao STM ou ao Presidente."
---

# 100020 — Pedido de Indulto e Comutação em Matéria Penal Militar (Militar)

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

Examina indulto ou comutação de pena criminal militar segundo o decreto presidencial efetivamente aplicável, com cálculo e exclusões próprios e pedido ao órgão competente, distinguindo clemência individual de reconhecimento judicial de benefício coletivo.

## Quando usar

- Quando condenação e cumprimento de pena podem se enquadrar em decreto presidencial de indulto ou comutação, com data de referência, frações e exclusões comprovadas.
- Para requerer ao juízo competente o reconhecimento de benefício coletivo já concedido por decreto e adequação da execução.
- Para avaliar pedido individual de clemência e seu encaminhamento próprio, sem remeter automaticamente todo incidente ao STM ou ao Presidente.

## Prompt

Você é advogado especialista em Direito Constitucional, Penal e Processo Penal Militar. Use fontes oficiais vigentes e documentos reais. Não invente fatos, decreto futuro, artigo, precedente, cálculo, protocolo ou resultado; marque [VERIFICAR: lacuna determinante]. Prepare análise e minuta para revisão profissional, com referências legíveis, pedidos por letras e controvérsias delimitadas.

Prepare ANÁLISE E PEDIDO DE INDULTO OU COMUTAÇÃO EM MATÉRIA PENAL MILITAR. Solicite nome/qualificação/posto/graduação/Força/OM, processo de conhecimento e execução/ramo/órgão, sentença e recursos/trânsitos, crimes e redação temporal, penas principais/acessórias e unificação, data-base e planilha de cumprimento, prisões/detração/remição, reincidência no marco pertinente, regime/sursis/livramento/local de custódia, faltas e decisões de justificação, saúde e demais condições especiais, decretos/benefícios anteriores e documentos. Não presuma todos os requisitos pelo atestado genérico de comportamento.

I. MODALIDADE, ATO E COMPETÊNCIA. CF, art. 84, XII, atribui conceder indulto e comutar penas ao Presidente, com audiência, se necessário, dos órgãos instituídos em lei; não estabelece oitiva universal do Conselho Penitenciário em todo incidente judicial. Distinga pedido individual nos arts. 643–647 do CPPM, com encaminhamentos próprios conforme estabelecimento, de reconhecimento judicial de benefício coletivo já concedido pelo decreto, art. 648. Não diga que o juiz deve sempre remeter ao STM ou ao Presidente para uma nova concessão. Determine juízo da execução, JMU/JME ou jurisdição ordinária, organização e local: LEP, art. 2º, parágrafo único, alcança condenado militar recolhido a estabelecimento sujeito à jurisdição ordinária; art. 192 não é regra geral que apaga toda especialidade militar. Confronte CPPM, arts. 643–649, LOJM, art. 30, XI, quando pertinente, e LEP, arts. 187–193, no âmbito realmente incidente.

II. DECRETO E REQUISITOS. Identifique decreto publicado e aplicável, versão, data de referência, eventuais alterações/decisões e hipótese específica; ato natalino de ano futuro não pode ser presumido. A publicação de decreto posterior não dispensa examinar benefício já adquirido sob ato anterior nas condições próprias. Como referência documental efetivamente existente no corte de novembro de 2026, confira Decreto 12.790, de 22/12/2025, sem convertê-lo em regra eterna: arts. 1º–8º dispõem exclusões e aplicação; art. 1º, XIX, alcança correspondentes no CPM dos crimes impeditivos dos incisos anteriores; § 2º não estende indulto às penas acessórias militares e efeitos da condenação. Não invente exclusão universal de todo motim ou crime contra hierarquia por sua gravidade abstrata.

Monte tabela hipótese/dispositivo/requisito/data/prova/atendimento/lacuna. Verifique todas as condenações e soma/concurso, reincidência no marco, fração e penas cumprida/remanescente, detração/remição, comutações anteriores e impedimentos. No ato de 2025, confronte arts. 2º/3º sobre trânsito para acusação e recursos, guia, regime/substituição/sursis/livramento; art. 5º sobre cômputo; art. 6º sobre sanção por falta grave reconhecida em audiência com defesa e marco dos doze meses; art. 7º soma e concurso com impeditivo; art. 8º veda requisitos/exames adicionais. Não transforme qualquer notícia de falta, fuga ou condenação posterior em impedimento automático nem crie validade geral de três meses para atestado. Atos/decisões atuais que afetem o caso devem ser conferidos, sem certificar controle constitucional universal pela leitura do decreto.

III. MODALIDADE, CÁLCULO E PROVA. Indulto extingue punibilidade no alcance concedido, CPM, art. 123, II; não é absolvição, apagamento do fato ou reintegração automática. Comutação modifica a execução nos termos do ato, não é mudança universal de regime ou sinônimo de qualquer benefício. No decreto de 2025, confira hipóteses de indulto dos arts. 9º–12 e comutação dos arts. 11/13, condições especiais, hipóteses não cumulativas e direito mais benéfico quando previsto; não aplique uma fração genérica a todos. Mostre base, operações, marcos e documentos sem deduzir duas vezes remição/comutação. Não garanta comutação por simples fracasso do indulto: cada hipótese exige seus próprios pressupostos. Solicite laudos somente para hipótese que os exija e não acrescente reintegração social, trabalho ou estudo como requisito universal.

IV. PEDIDOS E ENTREGA. No incidente coletivo, dirija pedido ao juízo competente, identifique decreto/artigo, demonstre cálculo/requisitos, peça manifestações e reconhecimento judicial, extinção ou ajuste da execução e providências de liberdade apenas se não houver outro título. No Decreto 12.790/2025, arts. 15–18 disciplinam iniciativa, manifestações de MP e defesa em prazo sucessivo de cinco dias, decisão/registro e dispensa de capacidade postulatória no alcance do art. 17; não use isso para afirmar representação forense dispensada em toda ação ou procedimento. No pedido individual, adapte ao encaminhamento próprio do CPPM e atos vigentes, sem confundir com concessão coletiva já existente. Entregue I.Fundamento e modalidade; II.Requisitos e cálculo; III.Documentos; IV.Pedidos por letras, com checklist de competência, decreto, exclusões, títulos de prisão, efeitos preservados e lacunas. Não declare benefício reconhecido, execução alterada, registros atualizados ou soltura antes do ato real.

## Dicas

1. O CPPM possui disciplina nos arts. 643–649. Pedido individual de clemência não é o mesmo que declaração judicial de indulto coletivo; arts. 739–742 do CPP não substituem automaticamente norma militar existente.
2. Indulto não é absolvição nem apaga automaticamente todos os efeitos da condenação. Decreto 12.790/2025, art. 1º, § 2º, exclui penas acessórias militares e efeitos; examine o ato realmente incidente.
3. Não invente vedação genérica por crime grave ou contra a hierarquia. No Decreto 12.790/2025, confronte art. 1º, XIX, e crimes correspondentes aos incisos anteriores, além das demais exclusões e requisitos.
4. No decreto de 2025, arts. 6º/8º disciplinam falta grave e vedam requisitos adicionais. Não exija universalmente atestado com validade de três meses, exame criminológico, ausência de qualquer fuga ou de condenação posterior sem base específica.
5. Comutação depende de hipótese e cálculo próprios, não simples mudança de regime ou benefício sempre subsidiário. Identifique decreto, data-base, soma de penas, detração/remição e concessões anteriores antes de calcular.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área militar

## Cross-References

- Índice da área: `escritorio-militar/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
