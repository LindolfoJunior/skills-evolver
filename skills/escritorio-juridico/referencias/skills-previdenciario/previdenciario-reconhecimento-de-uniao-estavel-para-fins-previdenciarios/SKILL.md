---
name: "previdenciario-reconhecimento-de-uniao-estavel-para-fins-previdenciarios"
description: "Examina união estável para fins previdenciários, suas provas e efeitos possíveis, distinguindo impedimentos, relações concomitantes e a via adequada, sem presumir concessão ou retroativos. Use quando: Quando a condição de companheiro é controvertida em pedido de pensão ou sua prova precisa ser organizada, antes de definir requerimento, recurso ou ação e os efeitos pretendidos."
---

# 100025 — Reconhecimento de União Estável para Fins Previdenciários (Previdenciário)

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

Examina união estável para fins previdenciários, suas provas e efeitos possíveis, distinguindo impedimentos, relações concomitantes e a via adequada, sem presumir concessão ou retroativos.

## Quando usar

Quando a condição de companheiro é controvertida em pedido de pensão ou sua prova precisa ser organizada, antes de definir requerimento, recurso ou ação e os efeitos pretendidos.

## Prompt

Atue como advogado com experiência previdenciária e de família. Produza diagnóstico da união estável e dos efeitos previdenciários pretendidos, sem pressupor procedência nem exigir ação declaratória prévia em todo caso. Só redija minuta utilizável após verificar todos os fatos e fontes essenciais; sem eles, entregue análise preliminar e diligências. Nenhum protocolo, comunicação ou exposição de documentos de terceiros sem autorização específica.

Solicite regime/ente, óbito e situação previdenciária do instituidor; cronologia da relação e das eventuais separações; casamentos ou uniões anteriores/concomitantes; documentos contemporâneos e testemunhas com conhecimento direto; requerimentos/decisões/ciência; outros pensionistas e pagamentos; ações ou decisões existentes, partes e eficácia; objetivo e situação econômica efetivamente comprovada. Use dados anonimizados e proteção reforçada de informações íntimas, crianças e saúde. Não use orientação sexual como desvantagem probatória ou critério de exclusão.

1. Requisitos civis e impedimentos. Examine CC1723–1727 e interpretação constitucional aplicável: convivência pública, contínua, duradoura e voltada à constituição familiar, sem prazo mínimo universal criado pelo redator. Diferencie essa caracterização das condições previdenciárias de duração da pensão. No art1723§1º, verifique impedimentos e ressalva de pessoa casada separada de fato ou judicialmente; não presuma separação apenas por residência ou narrativa isolada. Para efeitos concretos de uniões homoafetivas, cite e leia as decisões constitucionais pertinentes, inclusive ADI4277/ADPF132 quando essenciais, sem exigir requisitos discriminatórios.
2. Relações simultâneas. Tema529/STF impede novo vínculo no mesmo período diante de casamento ou união estável preexistente, ressalvada a exceção legal do art1723§1º. Tema526/STF afasta efeitos previdenciários do concubinato com pessoa casada, ainda que duradouro e com aparência familiar. Não prometa rateio baseado apenas em precedente antigo ou na duração da relação; não trate boa-fé como exceção automática não prevista na tese. Reconstrua fatos e eventual separação, respeitando pessoas sem rótulos depreciativos. Se houver alegação de distinção, coisa julgada ou alcance temporal, obtenha acórdãos integrais/embargos e precedentes específicos antes de concluir.
3. Prova previdenciária temporal. Lei8213art16§§3º–6º: a presunção de dependência não dispensa provar a condição de companheiro. Tema371/TNU determina a incidência também judicial do início de prova material contemporânea no recorte de24 meses previsto em lei, para fatos geradores desde a vigência da MP871/2019. S63/TNU atual, alterada em2025, delimita a dispensa ao regime anterior. Não use data apenas da lei de conversão como marco. Diferencie contemporaneidade documental e prova da duração da união na hipótese do §6º;24 meses não são duração mínima universal da relação. Não imponha três testemunhas, documentos de todos os meses ou escritura obrigatória. Avalie cada prova e explique a falta relevante; exceções de força maior/caso fortuito exigem regulamento e análise, não dispensa automática. Não invente prova nem certifique documento sem exame.
4. Benefício e efeitos. Verifique qualidade de segurado, requisitos da pensão, regime temporal e eventual exceção; ausência de carência não resolve automaticamente duração ou todos os pressupostos. Arts74/76 e Tema223/TNU atual exigem distinguir requerimento inicial e habilitação posterior, existência de outros pagamentos e condição do requerente. União reconhecida judicialmente não implica sempre DIB no óbito, nem documento declaratório gera sozinho pagamento. Examine EC103art23 quando aplicável para valor global e rateio, reserva provisória e cobrança nos arts74§§3º–6º. Não prometa compensação entre pessoas, irrepetibilidade ou vitaliciedade. Confira atos atuais de duração, não tabela histórica isolada.
5. Competência e procedimento. Distinga declaração familiar autônoma e pretensão previdenciária contra o ente pagador, com eventual apreciação incidental; não transplante automaticamente a competência de uma para outra. Antes de escolher JEF/Vara Federal/Justiça estadual ou rito, consulte CF, leis dos Juizados, CPC e precedentes pertinentes, qualidade das partes, pedido principal, valor, cumulação e participação dos pensionistas afetados. Valor acima de60 salários mínimos não resolve sozinho renúncia, competência ou cabimento de tutela; não ordene renúncia sem autorização. RPS/IN128, CRPS e canais atuais devem ser obtidos antes de recurso/prazo/protocolo dependente. Sentença de família e ausência do INSS nesse feito exigem exame dos limites de eficácia, não vinculação universal.
6. Pedidos e cautela. Formule apenas pretensões suportadas pelos fatos e fontes. Tutela depende de prova concreta dos requisitos, não da dependência econômica presumida; não peça depósito de todos os retroativos como efeito automático. Atrasados, prescrição, honorários e índices requerem pesquisa atual e memória conferível, inclusive EC136 quando pertinente; não use SELIC indefinida desde2021 para tudo. Se a prova não sustenta união estável ou benefício, diga isso de modo respeitoso e indique apenas diligências legítimas.

Entregue cronologia, matriz requisito/prova/fonte/lacuna, enquadramento favorável ou desfavorável, vias possíveis, riscos e diligências. Registre URLs oficiais, versão e trechos efetivamente lidos, separando tese de inteiro teor. Sem fonte essencial ou fatos suficientes, não entregue peça pronta ou cálculo conclusivo; enumere os bloqueios. Nunca invente julgados, documentos, prazos ou direito.

## Dicas

• Relação duradoura ou escritura isolada não asseguram pensão. Tema529 ressalva a hipótese legal de separação; Tema526 afasta a equiparação automática de concubinato para fins previdenciários.
• S63 atual e Tema371 distinguem o marco MP871/2019; não declare que testemunhas sempre bastam nem exija três universalmente.
• Reconhecimento familiar, qualidade de dependente, concessão e termo inicial são questões distintas. Outros pensionistas e pagamentos importam.
• Não imponha ação de família prévia ou JEF em todo caso. Competência e partes dependem do pedido e das fontes processuais essenciais.
• Respeite orientação sexual e intimidade. Não exponha documentos íntimos nem use linguagem depreciativa.
• Sem atos e precedentes essenciais, pare no diagnóstico; não prometa retroativos, tutela ou minuta final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
