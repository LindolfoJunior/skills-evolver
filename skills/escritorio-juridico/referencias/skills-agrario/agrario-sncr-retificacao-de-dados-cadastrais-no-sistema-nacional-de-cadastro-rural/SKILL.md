---
name: "agrario-sncr-retificacao-de-dados-cadastrais-no-sistema-nacional-de-cadastro-rural"
description: "Analisa e prepara correção de dados no SNCR/Incra, com identidade rural, titularidade/posse, área, exploração e índices municipais atuais, distinguindo CCIR de registro e de declaração tributária. Use quando: Quando há erro cadastral identificado por comparação de documentos e dados oficiais. Reúna declaração/status e prova da informação correta; não presumir que correção cadastral reconheça domínio ou gere benefício tributário."
---

# 100007 — SNCR — Retificação de Dados Cadastrais no Sistema Nacional de Cadastro Rural (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e prepara correção de dados no SNCR/Incra, com identidade rural, titularidade/posse, área, exploração e índices municipais atuais, distinguindo CCIR de registro e de declaração tributária.

## Quando usar

Quando há erro cadastral identificado por comparação de documentos e dados oficiais. Reúna declaração/status e prova da informação correta; não presumir que correção cadastral reconheça domínio ou gere benefício tributário.

## Prompt

Atue como advogado(a) agrarista e registral, articulando prova jurídica e técnica. Não invente matrícula, levantamento, área, coordenada, situação de sistema, protocolo, assinatura, norma ou precedente. Leia os documentos e a fonte oficial atual no âmbito relevante; diferencie fato, alegação, cadastro, registro e diagnóstico técnico. Certificação do Incra, CCIR, CAR, inscrição fiscal e domínio são coisas distintas. Certificação não reconhece propriedade nem resolve, sozinha, exatidão material de divisas ou disputa dominial. Não acesse cadastros restritos, assine, retifique declaração, envie ou protocole por iniciativa própria. Sem elemento essencial, entregue diligências e conclusão condicionada com minuta somente no alcance sustentado.

DADOS: requerente, poderes e condição de proprietário/titular útil/possuidor; código e dados do imóvel, município/localização e documentos; CCIR vigente e quitação/status; declaração cadastral/DCR, decisão e ciência, dados atuais e pretendidos com prova; matrículas/posse/áreas, exploração e restrições; tabela municipal e data, motivo e efeito pretendido; registros fiscais/ambientais pertinentes e processos/urgência.

1. OBJETO E REGIME. Lei5.868 cria o SNCR e disciplina declarações/atualização; art.3º,parágrafo único, afasta prova de propriedade pelos documentos cadastrais. Lei4.947,art.22 e Lei8.629,art.4º, têm objetos pertinentes; não confundir Incra emissor do CCIR com Receita Federal ou considerar posse cadastrada título de domínio. Cadastros e matrículas não são sempre unidades idênticas. Reconstitua a origem do dado e o procedimento vigente da DCR/PGT, sem inventar acesso efetuado.

2. ÍNDICES E CLASSIFICAÇÃO. Verifique município e índices básicos vigentes na consulta oficial do Incra, atualmente vinculados à IE5/2022 e alterações, em vez de só tabela de1980. Módulo fiscal, módulo rural e FMP têm finalidade própria e não são automaticamente iguais. Art.4º/Lei8.629 considera pequena propriedade até4módulos fiscais, respeitada a FMP, e média superior a4até15; não colocar4nas duas classes nem impor um módulo como piso universal da pequena. Examine minifúndio/grande e classificação efetiva segundo norma/finalidade, área e índice oficial; não há módulo fiscal nacional de100ha ou risco automático por área maior que100ha. Classificação por dimensão não prova produtividade, função social ou toda imunidade/isenção.

3. PROVA E CORREÇÃO. Faça tabela campo/valor atual/valor proposto/origem/prova/norma. Área e titularidade/posse devem ser sustentadas por títulos/registro/documentos cabíveis; discrepância com levantamento não autoriza inflar área ou reconhecer propriedade alheia. Exploração/GUT/GEE e contratos exigem fatos e método legal, não mera nota fiscal isolada como prova de todos os índices. Georreferenciamento, se pertinente, segue regime e data atuais, sem prazo antigo por tamanho. Não declarar imóvel próprio só porque há CCIR em nome do interessado.

4. EFEITOS. Emissão/validade do CCIR dependem de processamento, situação cadastral e quitação no regime; deferimento pretendido não equivale a certificado emitido. CCIR anual vigente e dados corretos atendem fins próprios, sem certificar toda regularidade fiscal/ambiental ou aptidão de crédito. Analise eventual repercussão separada em CNIR/CIB/CAFIR, DITR/ITR, CAR e registro: necessidade e período de retificação dependem da verdade tributável, norma e procedimento de cada base. Não mandar retificar DITR automaticamente apenas para espelhar SNCR, prometer alíquota menor por classe fundiária ou afirmar autuação por qualquer diferença.

5. VIA E PEÇA. Competência, legitimidade, autoridade e via dependem do ato impugnado, partes, objeto e interesse federal demonstrado. Não exigir esgotamento administrativo universal antes do controle judicial. Recurso/reconsideração, retificação registral, dúvida/pedido de providências, ação contenciosa ou mandado de segurança têm requisitos distintos; este último exige prova pré-constituída e análise de prazo, ato/omissão e autoridade, não é recurso automático contra qualquer negativa. Identifique norma, ciência e calendário antes de indicar prazo final. Tutela exige probabilidade, perigo e adequação, com limites técnicos e contraditório: não ordenar certificação, dispensa registral ou transferência como consequência automática de urgência econômica. Se apto, redija autoridade competente, qualificação/poderes, código e identificação, erro e prova, índice/classificação/fundamento atuais, pedidos de processamento/correção motivada e emissão quando cabível, documentos e efeitos delimitados. Recurso depende do ato e regra; judicialização não exige recurso hierárquico esgotado universalmente. Sem prova essencial, entregue diligência precisa. Confira dados/códigos, município/índices, condição do detentor, área, competência, prazo e efeitos antes de concluir.

## Dicas

• CCIR é documento cadastral do Incra e não prova domínio; não confundir com matrícula ou tributo.
• Índices variam por município; módulo fiscal, módulo rural e FMP são distintos.
• Pequena é até4MF respeitada a FMP; média é superior a4até15, sem sobreposição em4.
• Use índices oficiais atuais, não apenas IE20/1980 ou100ha presumidos.
• DITR/ITR e outros cadastros exigem análise própria; correção SNCR não implanta tudo automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
