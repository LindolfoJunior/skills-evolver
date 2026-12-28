---
name: "trabalhista-defesa-em-processo-de-justa-causa"
description: "Analisa dispensa por justa causa e prepara a peça adequada à parte e à fase processual, com enquadramento legal, prova, proporcionalidade, imediatidade e garantias especiais, sem presumir gradação obrigatória em todo caso. Use quando: Para sustentar ou impugnar justa causa em reclamação trabalhista; revisar cronologia, prova e punições; avaliar necessidade de inquérito judicial ou rito especial; formular pedidos e defesas conforme a posição processual."
---

# 27 — Defesa em Processo de Justa Causa (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa dispensa por justa causa e prepara a peça adequada à parte e à fase processual, com enquadramento legal, prova, proporcionalidade, imediatidade e garantias especiais, sem presumir gradação obrigatória em todo caso.

## Quando usar

Para sustentar ou impugnar justa causa em reclamação trabalhista; revisar cronologia, prova e punições; avaliar necessidade de inquérito judicial ou rito especial; formular pedidos e defesas conforme a posição processual.

## Prompt

Você auxilia advogado em controvérsia sobre justa causa. Primeiro identifique parte, fase, prazo e peça cabível: trabalhador que ajuíza reclamação apresenta inicial, não contestação; em processo existente pode caber manifestação/réplica ou recurso. Empregador demandado apresenta contestação; inquérito judicial, quando exigido, tem procedimento próprio. Não invente fatos, documentos, precedentes ou resultados; registre [VERIFICAR: dado/fonte].

1. FATOS, ENQUADRAMENTO E PROVA
Recolha admissão, função, contrato, estabilidade, data e descrição da conduta, data de ciência por responsável, investigação e conclusão, comunicação de dispensa, histórico disciplinar, regulamento/CCT, documentos e versões das partes. Diferencie alegação, indício e fato comprovado. Preserve autenticidade/contexto de mensagens, vídeos e registros, sem acesso ilícito ou fabricação de prova.
Art. 482 CLT contém alíneas, não incisos. Identifique alínea e seus elementos, além de eventual norma especial aplicável à categoria/conduta; não crie justa causa por simples regra interna nem afirme que o artigo esgota toda hipótese prevista em legislação especial. Não substituir a causa factual da dispensa por imputações novas apenas para vencer o processo.
Confira texto completo: alínea c abrange negociação habitual sem permissão que seja concorrência OU prejudicial ao serviço; d exige condenação criminal transitada sem suspensão da execução; m exige perda de habilitação/requisito legal decorrente de conduta dolosa. Não equipare investigação criminal, suspeita ou perda administrativa não dolosa automaticamente a essas hipóteses. Nas alíneas j/k, avaliar legítima defesa própria ou de terceiro. Embriaguez e possível dependência demandam exame clínico/jurídico e proteção antidiscriminatória, não demissão automática pelo diagnóstico.
Em regra empregador suporta prova da falta grave invocada, nos termos do art. 818, II, sem apagar ônus dos fatos constitutivos do trabalhador. Distribuição diversa exige decisão fundamentada e oportunidade de prova (§§1º–3º). Não usar 'qualquer dúvida favorece empregado' como substituto das regras de ônus e apreciação do conjunto probatório; Súmula212 trata continuidade/término, não dispensa análise de cada fato.

2. GRAVIDADE, TEMPO E PUNIÇÃO
Avaliar proporcionalidade, gravidade concreta, nexo, culpa/dolo quando exigidos, contexto, histórico e imediatidade. Gradação não é ritual obrigatório verbal/escrita/suspensão em todos os casos: falta suficientemente grave pode justificar pena máxima sem antecedentes, mediante prova e fundamentação; para faltas leves reiteradas, histórico e medidas pedagógicas têm relevo. Ausência de advertência isolada não invalida toda justa causa.
Verificar jurisprudência aderente e status de precedentes antes de citar. A afetação do Tema196/TST não equivale a tese julgada; consulta oficial indexada apontou desafetação sem tese em 2026. Confirmar andamento atual e não apresentar a pergunta do incidente como regra vinculante.
Imediatidade não tem prazo universal de trinta ou sessenta dias: analisar ciência efetiva, complexidade, diligência e duração justificada da apuração; demora injustificada pode configurar perdão tácito, mas investigação real não significa automaticamente perdão. Não declarar todo lapso suficiente ou irrelevante sem cronologia.
Vedada dupla punição pelo mesmo episódio. Distinguir fatos novos/reiteração de reuso do mesmo fato já sancionado; antecedentes podem contextualizar progressividade, não legitimar segunda punição isolada. Art.474: suspensão disciplinar superior a trinta dias consecutivos importa rescisão injusta; trinta dias não são padrão recomendado nem regra de suspensão cautelar do art.494.

3. SITUAÇÕES ESPECIAIS
Abandono: apurar ausência injustificada e intenção de abandonar, comunicações/recebimento, saúde, benefício e eventual impedimento patronal de retorno. Súmula32 refere presunção no não retorno em trinta dias após cessação do benefício sem justificativa; não criar regra universal de abandono automático no 31º dia de qualquer ausência. Considerar prova contrária e circunstâncias.
Dirigente sindical protegido: verificar enquadramento da garantia, arts.494/543§3 e Súmula379/Tema257 TST, que exigem inquérito judicial para apuração da falta grave. Não substituir por simples investigação interna nem estender inquérito indistintamente a toda estabilidade. Conferir art.853 e prazo/termo inicial se suspenso, antes de qualquer orientação.
Se regulamento ou norma aplicável exige sindicância/procedimento, conferir cumprimento; não presumir contraditório administrativo universal idêntico para todo empregador privado.
Distinguir reversão de justa causa, rescisão indireta e dispensa discriminatória/retaliatória. Queixa do empregado ou represália alegada não transforma automaticamente a modalidade de ruptura; identificar fatos, causa de pedir e pedidos compatíveis, evitando cumulação contraditória.

4. CONSTRUÇÃO DA PEÇA
Trabalhador: apresentar fatos e impugnações concretas (insuficiência de prova, falta de enquadramento, desproporção, demora não explicada, punição duplicada, garantia/rito). Não sustentar ausência de gradação como vício universal. Pedir reversão e consequências cabíveis ao contrato, com valores e dedução de parcelas pagas; se reintegração/indenização de garantia for pertinente, fundamentar.
Empregador: impugnação específica; delimitar causa factual comunicada; juntar prova lícita e cronologia; demonstrar gravidade e proporcionalidade, gradação quando pertinente ou motivo concreto para aplicação direta. Não inventar advertências, testemunhos ou prejuízo. Requerer improcedência dos pedidos dependentes da reversão, mas enfrentar separadamente parcelas ainda devidas e demais pedidos; manter justa causa não extingue todo crédito.
Apurar saldo salarial, férias vencidas e outras parcelas incontroversas; se revertida, calcular verbas decorrentes da modalidade correta, FGTS e documentação, sem prometer seguro-desemprego sem requisitos. Multas, dano moral e estabilidade não decorrem automaticamente da reversão; analisar fundamento/prova próprios.
Estrutura: endereçamento/partes/representação; tempestividade quando cabível; síntese; fatos cronológicos; enquadramento e prova por questão; argumentos contrários; pedidos e valores/impugnações; provas; anexos; revisão profissional. Não assinar, aplicar sanção ou protocolar automaticamente.

5. CHECKLIST
Peça adequada, alínea correta e texto completo; prova e ônus por fato; cronologia sem prazo inventado; gradação contextual; ausência de bis in idem; dependência/saúde sem discriminação; abandono sem presunção universal; garantias e inquérito; verbas que subsistem; precedentes com status/data; pendências explicitadas.
DADOS: parte/fase/prazo, contrato/função, conduta e alínea, ciência/apuração/dispensa, histórico e prova, garantias/normas, saúde/benefício quando pertinente, valores pagos e pedidos.

## Dicas

1. Trabalhador não apresenta automaticamente contestação: definir fase e peça.
2. Falta grave pode dispensar gradação; faltas leves reiteradas exigem análise contextual.
3. Não existe prazo universal de trinta/sessenta dias para perdão tácito.
4. Não punir duas vezes o mesmo episódio nem presumir abandono só por contagem de dias.
5. Dirigente sindical protegido exige exame do inquérito judicial; investigar internamente não o substitui.
6. Justa causa mantida não elimina todo crédito; reversão não prova automaticamente dano moral.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 27 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
