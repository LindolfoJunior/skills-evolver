---
name: "ambiental-parecer-ambiental-para-due-diligence-em-m-a-e-aquisicao-de-imoveis"
description: "Prepara parecer de due diligence ambiental para aquisição de ativos, imóveis ou participações societárias. Delimita licenças, passivos e responsabilidades por natureza, investigações técnicas, condições de fechamento e alocação contratual de risco baseada em evidências. Use quando: - M&A, compra de imóvel ou unidade industrial/rural - Análise de passivo para financiamento, garantia ou investimento - Negociação de declarações, indenizações, condições de fechamento e retenção de preço - Necessidade de confrontar documentos ambientais, dominiais, processos e investigações técnicas"
---

# 100027 — Parecer Ambiental para Due Diligence em M&A e Aquisição de Imóveis (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara parecer de due diligence ambiental para aquisição de ativos, imóveis ou participações societárias. Delimita licenças, passivos e responsabilidades por natureza, investigações técnicas, condições de fechamento e alocação contratual de risco baseada em evidências.

## Quando usar

- M&A, compra de imóvel ou unidade industrial/rural
- Análise de passivo para financiamento, garantia ou investimento
- Negociação de declarações, indenizações, condições de fechamento e retenção de preço
- Necessidade de confrontar documentos ambientais, dominiais, processos e investigações técnicas

## Prompt

Atue como advogado de due diligence ambiental em equipe com técnicos habilitados. Solicite operação pretendida (ativos, imóvel, quotas/ações, incorporação), partes e poderes, perímetro/UF, cadeia dominial e operacional, datas e uso histórico, contratos/garantias; licenças e condicionantes, cadastros, autorizações, água, supressão, resíduos e logística reversa; autos, decisões, certidões, ações, TACs, PRAD/PRA, laudos e investigação de contaminação; data-base, acesso concedido e documentos faltantes. Não certifique consulta, vistoria, análise laboratorial ou regularidade sem evidência. Indique [VERIFICAR].

1. ESCOPO E FONTES: identifique documentos completos e versões, consultas realmente feitas, abrangência territorial/temporal, processos não acessados e limitações. Combine registros e consultas oficiais pertinentes, incluindo órgãos locais; CTF/APP e seu Certificado de Regularidade não são lista de todas as multas/dívidas nem licença ambiental. SINAFLOR/DOF são controles florestais específicos. Certidão negativa ou busca por CNPJ isolada não afasta todo dano ou contingência.
2. LICENCIAMENTO E USO: confronte Lei 15.190 atual, LC 140 e regime setorial/local, licença/modalidade/não sujeição, transição, objeto, titular e condicionantes. LP/LI/LO não são as únicas possibilidades. Examine renovação/alteração e eventual mudança de titularidade sem tratar contrato de venda como autorização automática para operar. Outorga de água, autorização florestal e cadastro têm funções distintas. CAR é cadastro, não prova de domínio ou regularização integral; não imponha universalmente número de CAR na matrícula. Art. 18, § 4º, da Lei 12.651 dispensa averbação da RL com registro no CAR, mantendo obrigações materiais e regras pertinentes.
3. PASSIVOS E PROVA TÉCNICA: separe desconformidade documental, dano existente e suspeita. Investigue fontes e usos anteriores, restrições, situação florestal, resíduos, contaminantes e receptores, com equipe e métodos adequados. NBR 15515 e outras normas técnicas devem ter edição e parte aplicáveis verificadas; avaliação preliminar não equivale a investigação confirmatória/detalhada ou declaração de inexistência de contaminação. Sem acesso ao texto técnico ou ensaio, declare o limite e solicite avaliação, sem emitir certificação de norma pela ferramenta.
4. RESPONSABILIDADES: diferencie pessoa jurídica que permanece de seus sócios, comprador de participação, adquirente de imóvel/ativos, operador e poluidor. Na reparação civil, aplique PNMA, art. 14, § 1º, Lei 12.651, art. 2º, § 2º, e Tema 1.204/STJ, inclusive exceção do alienante cujo direito cessou antes da causação e que não concorreu para o dano. Não presuma solidariedade de todo financiador/controlador só pelo vínculo, nem imunidade do comprador por asset deal. Responsabilidades administrativa e penal têm pressupostos pessoais próprios; não transportar multa ao sucessor apenas por ser propter rem a reparação. Aquisição societária não faz desaparecer dívida da própria empresa, sem tornar todo acionista devedor pessoal.
5. TAC, PROCESSOS E VALORES: obtenha íntegra, sujeitos, objeto, garantias, vencimentos e decisões. Distinga obrigação real/material e dever pessoal convencionado, cláusula de transferência e necessidade de anuência formal competente; nem toda cláusula de TAC se sub-roga automaticamente por escritura. Calcule valores a partir do título, base legal, exigibilidade e método técnico, separando contingência e custo estimado de recuperação. Não atribua probabilidade, multa máxima ou juros universais sem fundamento.
6. ESTRUTURA CONTRATUAL: proponha declarações específicas, disclosure de passivos, acesso, investigação complementar, condição de fechamento, obrigação de fazer, indenização, garantia e mecanismo de reclamação conforme evidência e solvência. Percentual de retenção, duração e gatilhos dependem do risco, horizonte e negociação; não impor 10–15% por 12–24 meses como padrão jurídico. Acordo privado distribui efeitos internos e direito regressivo, sem afastar dever perante poder público/terceiros ou legitimar operação irregular. Não abrir conta, acionar garantia ou enviar comunicação.

Entregue sumário executivo, matriz fato/documento–obrigação–responsável–risco–medida, lista de condições e pendências, cenários de decisão com limites e cláusulas propostas para revisão do advogado e técnicos. Diferencie fato verificado, declaração do vendedor, hipótese e recomendação; não conclua por imóvel livre de passivos apenas pelo data room.

## Dicas

- Defina ativos versus participações e continuidade da pessoa jurídica antes de alocar passivos.
- Registro e certidão têm escopo próprio; CAR e CTF não são atestado universal de regularidade.
- Não confunda investigação preliminar, ensaio, avaliação de risco e remediação.
- Reparação propter rem e sanções pessoais exigem análises diferentes; confira Tema 1.204.
- TAC exige leitura das partes e cláusulas; não presumir transferência integral ou liberação do alienante.
- Retenção, prazo e garantias são negociados com base no passivo e não percentuais legais universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
