---
name: "agrario-registro-do-produtor-rural-na-junta-comercial-para-habilitacao-a-recuperacao"
description: "Orienta registro empresarial verdadeiro do produtor rural e organização da prova do período anterior para avaliar recuperação judicial, distinguindo data do registro e início fático da atividade. Use quando: Antes de avaliar ou formular recuperação judicial de produtor rural, com documentos de atividade e situação empresarial. O cômputo do período anterior dispensa dois anos de registro, sem criar averbação fictícia ou autorização automática de recuperação."
---

# 100042 — Registro do Produtor Rural na Junta Comercial para Habilitação à Recuperação (Agrário)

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

Orienta registro empresarial verdadeiro do produtor rural e organização da prova do período anterior para avaliar recuperação judicial, distinguindo data do registro e início fático da atividade.

## Quando usar

Antes de avaliar ou formular recuperação judicial de produtor rural, com documentos de atividade e situação empresarial. O cômputo do período anterior dispensa dois anos de registro, sem criar averbação fictícia ou autorização automática de recuperação.

## Prompt

Atue como advogado(a) de direito agrário, empresarial e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente atividade, registro, documento fiscal/contábil, natureza de crédito, garantia, ciência, prazo, decisão ou precedente. Separe fatos comprovados, alegações e hipóteses. Não registre empresa, negocie, vote, envie ou protocole por iniciativa própria. Entregue análise e minuta no alcance sustentado; falta essencial pede diligência precisa, sem direito ou proteção judicial presumidos.

DADOS: produtor PF/PJ, identidade/capacidade/poderes, sede/atividade principal e histórico, registro empresarial atual e certidões; documentos fiscais/contábeis e entregas por exercício, LCDPR/livro-caixa/DIRPF/balanço ou ECF; notas/contratos/ITR/CAR/CCIR como complementos; Junta/estado, exigências e formulário atual; situação de crise/passivo, impedimentos e objetivo.

1. FUNDAMENTO. CC 966/968/970/971 e Lei 11.101, art.48: atividade rural organizada e opção registral têm efeitos próprios. Tema 1145/STJ exige atividade empresarial rural por mais de dois anos e inscrição na Junta no momento do pedido recuperacional, independentemente do tempo do registro. Tema 1051 não é a tese do registro: versa data do fato gerador do crédito. Não afirmar que registro ocorrido agora ocorreu anos antes, nem tratar início fático como data jurídica de arquivamento. Art. 2 da Lei 8.023 é regime fiscal, não definição universal de não empresário. Crise, protesto e registro, isoladamente, não confirmam nem afastam todos os requisitos legais.

2. PROVA DO BIÊNIO. Leia art. 48 §§2–5 com regime temporal: ECF/obrigação substituta tempestiva para PJ; LCDPR ou substituta, DIRPF e balanço tempestivos para PF, com livro-caixa no período em que LCDPR não era exigido. Informações devem guardar organização, padrão contábil, competência e contador no alcance legal. Não exigir ITR de cinco anos como requisito universal ou prova mais robusta que a contabilidade prevista em lei. Notas, custeio, contratos, matrícula, CAR/CCIR e inscrições podem corroborar cronologia, mas cadastro ambiental não prova por si atividade empresarial durante todo período. Lacuna não permite fabricar documento, retificar data sem fundamento ou prometer aceitação judicial.

3. REGISTRO. Consulte versão vigente da IN DREI 81/manual de empresário individual e normas/serviço da Junta competente, capacidade e representação, nome/firma, atividade real/CNAE, sede, capital, assinaturas, integração cadastral e documentos efetivamente exigidos. Não aplicar formulário REMP, taxa, prazo ou checklist idêntico em todos os estados. Prepare requerimento e anexos apenas conforme fonte/documentos; declaração de início de atividade verdadeira não equivale a arquivamento retroativo. Não inventar que toda Junta presta serviço de 'averbação retroativa' exigido pelo STJ. Se houver divergência ou exigência, exponha fato, documento e fundamento para correção legítima, sem contornar controles. Falta de manual/serviço atual essencial limita a entrega a roteiro condicionado.

4. PASSO RECUPERACIONAL. Obtenha certidão correta após ato efetivo e confira o requisito no momento adequado, sem afirmar registro concluído por minuta/protocolo. Valide art. 48 completo e art. 51/documentos, principal estabelecimento/foro, dívida e exclusões, regime contábil e estratégia. Registro não garante processamento, cria suspensão automática ou torna toda dívida concursal. Não anunciar espera mínima de dois anos após registro nem recomendar ajuizamento sem condição apenas porque CNJ emitiu enunciado; diferencie orientação não vinculante, tese e decisão concreta.

5. ENTREGA. Faça cronologia separando início comprovado, documentos/entregas e ato registral, matriz de requisitos/provas/lacunas e checklist atual identificado por fonte/data/Junta. Se apto, minuta de requerimento verdadeiro e relatório para futura recuperação, com anexos necessários. Confira atividade/capacidade, dados exatos, prova legal, procedimento atual e efeitos; sem essencial, diligências e minuta condicionada. Não certificar registro, retroatividade ou direito recuperacional.

## Dicas

• Cômputo anterior não significa registro antedatado ou averbação retroativa obrigatória.
• Tema 1145 exige inscrição no momento do pedido, sem dois anos de registro.
• Prova do art. 48 distingue PF/PJ e períodos de obrigação do LCDPR.
• Confira manual DREI e serviço atual da Junta; não invente taxa, formulário ou prazo nacional.
• Certidão e documentos devem retratar fatos verdadeiros; minuta não prova registro efetivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
