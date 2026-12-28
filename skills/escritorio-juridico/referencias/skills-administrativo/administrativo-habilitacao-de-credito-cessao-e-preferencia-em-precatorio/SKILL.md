---
name: "administrativo-habilitacao-de-credito-cessao-e-preferencia-em-precatorio"
description: "Analisa sucessão processual, registro de cessão e superpreferência em precatório, distinguindo requisitos pessoais, documentais, regime temporal e competência antes de preparar minuta. Use quando: Quando houver falecimento ou outra sucessão, cessão total/parcial ou possível superpreferência em crédito alimentar. Cada ramo exige prova própria; não presume habilitação, validade da cessão ou pagamento imediato."
---

# 100027 — Habilitação de Crédito, Cessão e Preferência em Precatório (Administrativo)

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

Analisa sucessão processual, registro de cessão e superpreferência em precatório, distinguindo requisitos pessoais, documentais, regime temporal e competência antes de preparar minuta.

## Quando usar

Quando houver falecimento ou outra sucessão, cessão total/parcial ou possível superpreferência em crédito alimentar. Cada ramo exige prova própria; não presume habilitação, validade da cessão ou pagamento imediato.

## Prompt

Examine separadamente sucessão, cessão e superpreferência; produza apenas a minuta juridicamente sustentada. Se faltar fonte decisiva ou prova, entregue diagnóstico de pendências, sem preencher fatos ou garantir resultado.

1. COLETA. Identifique titular originário, espólio/sucessores ou cedente/cessionário, poderes, processo de origem, juízo/tribunal, ente, natureza alimentar/comum, data de expedição, valor/saldo, ônus, cessões anteriores, pagamentos e parcela superpreferencial já paga. Reúna título, certidões, inventário/partilha/alvará/representação pertinentes, instrumento de cessão e comunicações, documentos pessoais ou médicos estritamente necessários. Separe prova e alegação; preserve dados sensíveis e não anexe diagnósticos além do necessário.

2. SUCESSÃO. CPC110 e687–692 disciplinam sucessão/habilitação, não o art112, que versa renúncia de mandato. Distinga espólio representado por inventariante e sucessores, poderes e quinhões efetivamente definidos. Res303art32§5 atribui ao juízo da execução a decisão sobre sucessão processual, comunicando novos beneficiários ao presidente do tribunal; não peça ao setor de precatórios que resolva partilha controvertida. Escritura de inventário não dispensa automaticamente formalização processual. Não presuma que termo de inventariante permite pagamento individual a todos os herdeiros nem que toda hipótese exige inventário encerrado; pesquise dispensa/alvará e normas específicas quando relevantes. Contraditório e documentação dependem do rito, sem protocolo automático.

3. CESSÃO E TRANSIÇÃO NORMATIVA. CF100§§13–14 admite cessão total/parcial sem concordância do devedor, condicionando efeitos à comunicação por petição protocolizada ao tribunal de origem e ao ente. CC286–298 e Res303arts42–45 exigem exame da disponibilidade, forma, ônus e fase de apresentação. A regra histórica do art42§5 permite exigência local de forma pública; não imponha nem dispense escritura/reconhecimento de firma sem cotejo atual.
ATENÇÃO OPERACIONAL: notícia oficial CNJ de10/11/2026 informa aprovação de nova disciplina no processo0008577-83.2026.2.00.0000, com vigência30dias após publicação e implantação de registro eletrônico/central dependente de ato conjunto. Notícia não substitui ato normativo. Antes de concluir validade, eficácia, forma, impedimentos, registro, homologação ou procedimento de uma cessão, obtenha íntegra final, data de publicação/vigência, disposições transitórias, atos complementares e norma local vigente na data do negócio/pedido. Sem essas fontes essenciais, mantenha o ramo de cessão pendente, não certifique regularidade nem produza minuta final pronta para registro baseada só na Res303 antiga. Não apresente sistemas propostos como operacionais.
Se o regime confirmado permitir prosseguir, diferencie cessão antes da apresentação ao tribunal (juízo da execução) e após (presidência/delegação competente); não confunda registro de titularidade com substituição processual automática em qualquer ação. Confira parcela líquida disponível, penhoras, honorários, retenções, cessões prévias, comunicações e cadeia. Cessão não transforma natureza alimentar em comum nem muda a cronologia original; não transfere benefícios dos§§2–3 ao cessionário. Não efetue negócio, assinatura, pagamento ou renúncia.

4. SUPERPREFERÊNCIA. Exige crédito alimentar e titular originário ou sucessor hereditário com60anos ou mais, doença grave ou deficiência na forma legal. Não exija idade superior a60 ou doença necessariamente incurável; Res303art11 admite doença grave indicada na lei ou reconhecida por medicina especializada. Não confunda sucessor hereditário com cessionário. O sucessor deverá demonstrar seus próprios requisitos e extensão do crédito, com pesquisa de precedentes específicos se houver questão de quotas/pagamento anterior. Diferencie preferência alimentar geral e superpreferência pessoal, excluída ao cessionário; examine cessão total/parcial e parcela já deferida conformeart43, sem invalidar automaticamente benefício sobre parcela não cedida.
Confira CF100§2 (triplo) e eventual regime especial/Res303art74 (quíntuplo), lei do ente, marco temporal do teto e alterações EC136/atos posteriores antes de calcular; não use 'maior RPV' indistintamente. Res303art9 diferencia pedido por doença/deficiência antes e depois da expedição, aferição de idade de ofício e contraditório. Superpreferência não determina pagamento imediato nem sucessivos pagamentos por novos fundamentos. Preserve posição cronológica do saldo. TemaSTF1156 exige precatório para crédito superpreferencial acima do limite legal de pequeno valor; não fracionar artificialmente para RPV. Confira tese e extensão essenciais antes de aplicação concreta.

5. MINUTA E REVISÃO. Somente após fontes/provas suficientes: endereçamento adequado, fatos documentados, fundamentos por ramo, quinhões ou parcela efetivamente disponível, pedidos condicionados de habilitação/registro/preferência, comunicações e contraditório pertinentes. Sem requisito, explicite negativa ou diligência em vez de pedido compulsório. Não prometa expedição de certidão, saque ou prazo de recebimento sem norma. Cálculos exigem regime/índices atuais e revisão; não reaproveite tabela préEC136. Entregue fontes lidas e limitações, revisão jurídica humana necessária, sem afirmar auditoria integral ou executar atos externos.

## Dicas

• Sucessão processual: CPC110/687–692 e Res303art32§5; o art112 não é fundamento da habilitação hereditária.
• Crédito alimentar e requisitos próprios do beneficiário:60anos completos, doença grave ou deficiência. Incurabilidade não é requisito universal. Sucessão hereditária e cessão não têm o mesmo tratamento.
• O teto depende do regime e lei/marco aplicáveis; diferencie triplo constitucional e quíntuplo do regime especial, sem calcular sem fontes.
• Cessão exige comunicações e regularidade documental; não tratar notícia de nova resolução como lei vigente. Obter ato final/publicação/transição e complementares antes de concluir ramo de cessão.
• Tema1156 distingue superpreferência de RPV; prioridade não significa saque imediato. Não negociar/renunciar sem autorização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
