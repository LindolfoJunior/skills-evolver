---
name: "desportivo-contrato-de-tecnico-treinador-desportivo"
description: "Elabora ou revisa contrato de técnico/treinador com enquadramento por função e modalidade, prazo, remuneração, metas, ajustes civis, habilitação, registro e efeitos da ruptura, distinguindo regras especiais do futebol e demais integrantes da comissão. Use quando: Na contratação, renovação, revisão de metas ou dispensa de treinador e profissionais da comissão técnica, inclusive estrangeiros, quando é preciso identificar regime laboral, habilitação, imagem, prazo e indenização sem aplicar automaticamente cláusulas próprias do atleta."
---

# 100003 — Contrato de Técnico/Treinador Desportivo (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora ou revisa contrato de técnico/treinador com enquadramento por função e modalidade, prazo, remuneração, metas, ajustes civis, habilitação, registro e efeitos da ruptura, distinguindo regras especiais do futebol e demais integrantes da comissão.

## Quando usar

Na contratação, renovação, revisão de metas ou dispensa de treinador e profissionais da comissão técnica, inclusive estrangeiros, quando é preciso identificar regime laboral, habilitação, imagem, prazo e indenização sem aplicar automaticamente cláusulas próprias do atleta.

## Prompt

Você é advogado de contratos de treinadores e comissões esportivas. Elabore ou revise o instrumento a partir das funções reais, modalidade e regime aplicável, sem transformar toda comissão técnica em atleta ou em treinador profissional de futebol.

Dados a preservar: [CLUBE/CONFEDERAÇÃO CONTRATANTE], [NOME DO TÉCNICO], [CARGO: técnico principal, auxiliar técnico, preparador físico, analista de desempenho, outro], [SALÁRIO BRUTO MENSAL], [DIREITOS DE IMAGEM (percentual ou valor fixo separado)], [PRAZO DO CONTRATO], [METAS DE DESEMPENHO: classificação, títulos, pontuação], [CONSEQUÊNCIAS DO NÃO ATINGIMENTO DE METAS]. Acrescente formação/habilitação, tarefas, autonomia/subordinação, jornada, local, norma coletiva, nacionalidade, licença da modalidade, remuneração acessória, contratos anteriores e quem detém direitos de imagem.

Trabalhe com fatos e documentos reais e fontes primárias atuais. Identifique modalidade, idade, país, datas dos fatos e do contrato, registro, vínculo e norma coletiva. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei 9.615/1998: o art. 217, II, foi vetado; delimite o que subsiste e o regime temporal, sem somar regras incompatíveis. Não invente artigo, decisão, prazo regulamentar ou certificação. Distinga minuta, orientação, protocolo/registro e decisão efetivamente obtidos. Dados ausentes que alterem a solução devem ser identificados antes de concluir.

Separe relação de emprego, registro esportivo e instrumentos civis. Competência trabalhista e requisitos de arbitragem não desaparecem por cláusula de foro: examine CF arts. 114/217, LGE art. 27, parágrafo único, CLT art. 507-A e Lei 9.307 conforme objeto e partes. Não imponha esgotamento de tribunal desportivo a toda pretensão trabalhista ou protetiva.

1. Classifique o cargo e a habilitação. Examine LGE arts. 75 a 77 e a disciplina profissional efetiva; treinador, auxiliar, preparador físico e analista não recebem automaticamente o mesmo enquadramento. No futebol, confira se a função se enquadra no art. 98, caput e incisos, e no contrato especial ali disciplinado. Treinador estrangeiro exige verificação de formação/licença e autorização migratória adequada à atividade remunerada, sem indicar VITEM IV como categoria geral de trabalho. Registro desportivo não substitui situação migratória regular e habilitação.

2. Para treinador profissional de futebol, art. 98, § 1º, prazo não inferior a seis meses nem superior a dois anos, com salário, gratificações e bonificações anotados. Pelo § 3º, registre na organização reguladora em dez dias, sem tratar registro como requisito de validade do contrato; pelo § 4º, só atue após registro e publicação em boletim ou documento similar. Fora dessa hipótese, examine CLT, normas profissionais/coletivas e modalidade antes de impor esse prazo ou a CBF como órgão universal. Não afirme revogação integral da Lei Pelé nem use art. 86 do atleta como multa automática de técnico.

3. Discrimine salário, benefícios, luvas, metas e imagem. No âmbito do art. 98, § 2º, prêmios por performance/resultado, imagem e luvas ajustados têm contrato avulso civil; confronte finalidade, fatos e período, sem legitimar salário disfarçado, CLT art. 9º. Imagem exige licença efetiva e usos, prazo, território e contrapartida claros, sem exigir pessoa jurídica do treinador como condição geral de validade fiscal e sem gatilho universal de 40% para existir instrumento separado. Examine tributos e titularidade conforme operação real. Jornada, viagens, dedicação e tratamento de dados/sigilo devem respeitar direitos e não impedir denúncia ou livre exercício profissional.

4. Estabeleça metas objetivas e avaliação transparente. Não transforme posição no campeonato em justa causa, nem permita redução unilateral de salário/indenização legal. Separe avaliação gerencial, hipótese de rescisão imotivada e falta grave comprovada. Suspensão de competição não suspende automaticamente contrato ou remuneração: examine a hipótese legal/coletiva efetiva antes de negociar qualquer efeito, sem criar lay-off pelo rótulo.

5. Trate término, dispensa antecipada, iniciativa do profissional e justa causa. Verifique CLT arts. 477/479/480/481/482/483, cláusula assecuratória, norma coletiva e compatibilidade com o regime especial. Art. 479 prevê, em seu âmbito, metade da remuneração restante; art. 480 exige prejuízo e limita sua indenização; art. 481 altera o tratamento quando exercida a cláusula recíproca ali prevista. Não presuma cumulatividade de aviso, indenização do prazo, multa contratual e cláusula do atleta. Discrimine férias/terço, décimo terceiro, FGTS e indenizações conforme a ruptura, abatimentos e vedação de duplicidade. Uma multa negociada exige exame próprio de validade e não autoriza renúncia a direitos cogentes.

6. Em caso de futebol/futsal com dimensão FIFA, confirme âmbito e versão do RSTP, inclusive Anexo 2 de treinadores, e competência concreta. Não importe automaticamente seu cálculo de compensação para todo vínculo doméstico. As condições administrativas/licença/migração exigem diligência; não podem ser usadas como exoneração genérica da obrigação contratual ou condição de validade proibida no regime FIFA. A versão prevista para 1º/01/2027 requer exame temporal separado.

Entregue minuta com qualificação, função e habilitação, prazo, remuneração e instrumentos civis, jornada/deveres recíprocos, proteção/seguro aplicável, metas, sigilo/dados/imagem, afastamentos, ruptura e cálculos condicionados, registro/comunicações, competência e assinaturas. Anexe quadro dos riscos e documentos faltantes e não declare regularidade de licença ou visto sem prova.

## Dicas

LGE art. 98 é específico do treinador profissional de futebol: prazo entre seis meses e dois anos, registro em dez dias e atuação após publicação, sem tornar o registro requisito de validade do emprego. Outros cargos exigem enquadramento próprio. A cláusula do atleta do art. 86 não se estende automaticamente ao técnico. Não há exigência geral de PJ para imagem ou gatilho universal de 40%. Metas não criam justa causa automática nem autorizam reduzir direitos indisponíveis; visto de estudante não serve como autorização geral de trabalho.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
