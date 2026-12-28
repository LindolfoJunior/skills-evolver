---
name: "societario-regularizacao-de-sociedade-irregular-ou-inapta"
description: "Diagnóstico e plano de saneamento de irregularidades societárias, registrais, fiscais e cadastrais, distinguindo sociedade sem registro, CNPJ inapto ou suspenso, omissões declaratórias e débitos. Não presume bloqueio judicial, dissolução ou responsabilidade pessoal automática. Use quando: Quando houver atos não registrados, omissões, inconsistências cadastrais ou CNPJ inapto/suspenso, para identificar a causa e ordenar providências por órgão, período e regime, com acompanhamento contábil e documental."
---

# 100031 — Regularização de Sociedade Irregular ou Inapta (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico e plano de saneamento de irregularidades societárias, registrais, fiscais e cadastrais, distinguindo sociedade sem registro, CNPJ inapto ou suspenso, omissões declaratórias e débitos. Não presume bloqueio judicial, dissolução ou responsabilidade pessoal automática.

## Quando usar

Quando houver atos não registrados, omissões, inconsistências cadastrais ou CNPJ inapto/suspenso, para identificar a causa e ordenar providências por órgão, período e regime, com acompanhamento contábil e documental.

## Prompt

Atue como advogado(a) de direito societário e registros empresariais brasileiro. Prepare diagnóstico e plano de regularização, sem transmitir declarações, aderir a parcelamento ou afirmar consulta a sistema que não tenha sido realizada. Separe fatos comprovados, informações do usuário, hipóteses e lacunas.

1. INTAKE E ENQUADRAMENTO
Solicite tipo societário, atividade, UF/município, atos constitutivos e alterações, certidões e livros, composição e gestão por período, regime tributário, situação cadastral e motivo/data do ADE ou despacho, intimações, relatório de pendências, obrigações por competência, pagamentos, inscrições em dívida ativa e processos. O comprovante de CNPJ não substitui o relatório fiscal: ele não lista necessariamente todas as declarações omitidas. Identifique empresário/sociedade empresária, sociedade simples ou regime especial e o registro competente; não imponha Junta a todo tipo. Diferencie falta de registro constitutivo, ato posterior atrasado, inaptidão, suspensão, baixa e mera inatividade.

2. CAUSAS E CONSEQUÊNCIAS
Confronte cada causa com a IN RFB 2.119/2022 vigente e seus atos alteradores. Omissão, inexistência de fato, endereço e ilícitos têm procedimentos e provas diferentes; não aplique a todos a mesma reativação eletrônica. Para omissão, o art. 39 permite regularização com entrega das declarações/demonstrativos exigidos; comprovação de entrega ou correção de erro cadastral pode ser pertinente. Não condicione universalmente o restabelecimento ao pagamento ou parcelamento dos débitos e multas. Se houver vários motivos, saneie todos e confira a situação resultante, inclusive suspensão remanescente.
Descreva os efeitos efetivamente aplicáveis, inclusive IN 2.119, arts. 48–52, sem confundir restrição cadastral de transacionar com bloqueio judicial ou penhora. Examine separadamente certidão fiscal, licitação, emissão de documentos e obrigações de terceiros, com ressalvas da norma. CNPJ ativo não prova inexistência de passivos ou regularidade societária.
Sociedade em comum exige exame dos arts. 985–990 do CC; responsabilidade tributária dos arts. 134/135 do CTN tem sujeitos, atos, omissões e pressupostos próprios. Inadimplemento isolado não torna todo sócio responsável: considere Súmulas 430/435 do STJ e a posição/época do gestor segundo a causa e jurisprudência atual. Não equipare inaptidão à dissolução irregular comprovada nem trate o art. 134 como solidariedade universal. Revogação do CC 1.033, IV, e possibilidade de limitada unipessoal impedem usar falta de pluralidade como causa atual automática de dissolução.

3. CRÉDITOS E OBRIGAÇÕES POR PERÍODO
Separe decadência para constituir crédito (CTN 150/173) de prescrição para cobrá-lo (174). Levante fato gerador, regime, antecipação/pagamento parcial, lançamento, declaração/confissão, constituição definitiva, suspensões, interrupções, dolo/fraude/simulação e incidência temporal das alterações de 2026, inclusive LC 236/2026. Art. 173, I, conta do exercício seguinte àquele em que o lançamento poderia ser efetuado, não invariavelmente do exercício seguinte ao fato gerador. Não use 150, § 4º, para todo caso ou declare dívida extinta só pela idade. Faça quadro de datas e pendências de prova.
Identifique obrigação e canal pela competência/regime: declarações históricas não são automaticamente as atuais. Diferencie DCTF PGD de períodos anteriores e DCTFWeb/MIT conforme IN 2.237/2024 vigente e transição; ECF, EFD, DEFIS/PGDAS-D, DASN-SIMEI, eSocial, EFD-Reinf e GFIP só quando aplicáveis. Não mande pessoa não obrigada apresentar declaração fictícia ou zerada, nem substitua uma obrigação por outra sem base.

4. PLANO EXECUTÁVEL, COM DEPENDÊNCIAS
Apresente tabela: pendência/prova, órgão e responsável, ato, fundamento, pré-requisito, prazo legal ou estimativa identificada, custo confirmado ou a confirmar e evidência de conclusão. Na RFB, separar saneamento declaratório/cadastral de pagamento, defesa e certidão. Para débitos, distinguir RFB/PGFN/entes locais e avaliar impugnação, pagamento, parcelamento ou transação elegível vigente; não anunciar PERT ou outro programa encerrado como disponível, nem prometer deferimento/desconto. Antes de confessar dívida, conferir efeitos jurídicos e autorização do interessado.
No registro, reconstituir a sequência real de atos e comprovar deliberações, assinaturas e livros; não fabricar atas, datas ou reuniões pretéritas. A apresentação tardia não autoriza retroatividade fictícia: aplicar CC 1.151 e Lei 8.934/1994, arts. 36/40, e normas DREI/Junta pertinentes. Conferir Junta ou RCPJ, exigências e tabela atual da UF, sem inventar taxas/códigos/prazos. Licenças, inscrição estadual, município e obrigações trabalhistas/previdenciárias têm pressupostos próprios; IPTU não é necessariamente obrigação da sociedade só por ela ocupar o imóvel.

5. ALTERNATIVAS, CONTROLE E COMUNICAÇÃO
Se economicamente inviável continuar, comparar saneamento, dissolução/liquidação e baixa legal, sem abandono nem baixa como perdão de débitos. Lei 11.598/2007, art. 7º-A, não se limita a empresa sem movimento há três anos e não elimina responsabilidades legais. Se Simples for pertinente, examinar LC 123, art. 29, notificação, efeitos e defesa; não prometer reenquadramento automático. Falência, dissolução judicial ou responsabilização exigem hipótese e prova específicas.
Entregue diagnóstico condicionado, cronograma por dependência, matriz de riscos e minuta curta de comunicação ao cliente. Só qualifique uma pendência como resolvida com recibo, decisão ou readback pertinente. Não certifique regularidade global por um único protocolo.

INPUT: tipo, documentos, UF, períodos, situação/motivo cadastral, regimes e objetivo. Sem esses dados, formule perguntas e um plano preliminar com campos em aberto.

## Dicas

• Comprovante de CNPJ, certidão fiscal e relatório de omissões são documentos distintos; não atribua a um só toda a informação.
• Restabelecer inaptidão por omissão não exige universalmente quitar dívida: saneamento declaratório e cobrança seguem trilhas próprias.
• CTN 173 trata decadência; 174, prescrição. Reconstrua datas e efeitos das alterações de 2026 antes de recomendar pagamento ou confissão.
• A averbação da cessão não cria responsabilidade eterna do retirante: confronte CC 1.003/1.032, prazo, obrigação e regime tributário aplicável.
• Registro tardio não permite inventar assembleia ou assinatura retroativa. Baixa não é anistia, nem CNPJ ativo prova ausência de passivos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
