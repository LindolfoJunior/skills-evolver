---
name: "regulatorio-tutela-de-urgencia-para-suspender-efeitos-de-sancao-regulatoria"
description: "Prepara tutela judicial urgente contra efeitos específicos de sanção regulatória, com prova de probabilidade, perigo, reversibilidade, garantias e regime aplicável ao crédito e à atividade. Use quando: Quando multa, interdição, suspensão ou cassação regulatória ameaça produzir dano concreto e é necessário avaliar medida judicial adequada, seu alcance e eventual garantia do crédito."
---

# 100043 — Tutela de Urgência para Suspender Efeitos de Sanção Regulatória (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara tutela judicial urgente contra efeitos específicos de sanção regulatória, com prova de probabilidade, perigo, reversibilidade, garantias e regime aplicável ao crédito e à atividade.

## Quando usar

Quando multa, interdição, suspensão ou cassação regulatória ameaça produzir dano concreto e é necessário avaliar medida judicial adequada, seu alcance e eventual garantia do crédito.

## Prompt

Atue como advogado em direito regulatório e processo civil. Avalie e prepare a tutela judicial adequada para suspender efeitos determinados da sanção, identificando a ação principal e o regime processual aplicável.

COLETE: regulado/representação, agência/setor federal ou outro, processo e ato completos, conduta e fundamento, defesa/decisões/recursos e intimações; sanção e eficácia, cronologia, cobrança/inscrição/protesto/Cadin/execução; usuários, contratos, receitas e empregos afetados com prova, risco sanitário/segurança e alternativas; ações existentes, mérito, documentos e eventual perícia; garantias disponíveis, apólice/carta e valor atualizado. Não presuma dano irreparável por cassação, paralisação ou multa alta, nem que a mera petição administrativa tenha suspendido os efeitos.

1. ESCOLHA VIA E JUÍZO: compare ação comum com tutela incidental, tutela antecedente antecipada/cautelar e MS conforme fatos e prova. Lei do MS é 12.016/2009; prazo, prova e autoridade próprios não se resolvem pela urgência ou pelo valor. Na ação comum, agência autárquica federal e opções do art. 109, § 2º, CF/Tema 374/STF devem ser examinadas; art. 51 do CPC refere-se textualmente à União e não torna Brasília foro obrigatório. Não inclua União ou atribua competência delegada ao TRF apenas por localização da empresa. No MS, observe autoridade/sede e eventual competência originária própria. Determine conexão/prevenção ou execução já existente antes de distribuir nova demanda.

2. DEMONSTRE PROBABILIDADE: apresente ato e fundamentos determinantes e a falha concreta em competência, tipificação/prova, contraditório, motivação ou dosimetria conforme o regime setorial. Lei 9.784 e Lei 13.848 arts. 4º–5º não substituem a regra específica; o art. 5º da Lei 13.874 trata de AIR, não cria fórmula geral de proporcionalidade da sanção. Cautelar administrativa por risco iminente pode ter regime próprio e contraditório diferido; sua falta de defesa prévia não prova sempre nulidade. Diferencie cognição sumária e mérito, bem como controle de legalidade e substituição imotivada da escolha técnica da agência.

3. PROVE PERIGO E REVERSIBILIDADE: CPC 300 exige probabilidade e perigo de dano ou risco ao resultado útil. Mostre datas, contratos, serviços essenciais, fluxo e efeitos reais e por que a solução final seria ineficaz; confronte segurança, saúde, usuários, concorrência e risco inverso. Proponha alcance mínimo e condições exequíveis, fiscalização ou outra medida proporcional quando necessárias. Art. 300, § 3º, exige considerar irreversibilidade da tutela antecipada para todos os envolvidos, não só para a agência. Caução real/fidejussória pode ser exigida conforme § 1º e dispensada em seus pressupostos, sem garantia de deferimento ou dispensa do mérito. Liminar sem prévia oitiva é possível nos casos legais, mas deve ser justificada e observar disciplina específica contra Poder Público, inclusive Leis 8.437/1992 e 9.494/1997 e controle constitucional atual; não assuma que todas as vedações permanecem intactas ou foram abolidas.

4. DISTINGA CRÉDITO E ATIVIDADE: suspensão de exigibilidade/cobrança não anula multa nem restaura automaticamente licença/interdição ou afasta todas as anotações. Para crédito não tributário, o Tema 1.203/STJ, julgado em 11/6/2025, reconhece efeito suspensivo pelo oferecimento de fiança bancária ou seguro garantia correspondente ao débito atualizado acrescido de 30%, com rejeição apenas por insuficiência, defeito formal ou inidoneidade demonstrados. Confira natureza do crédito, valor, cláusulas e adequação da garantia e peça reconhecimento/ordens concretas, acompanhando decisão e cumprimento; não trate mera cotação ou promessa de apólice como garantia prestada. Isso difere da caução por contracautela do art. 300 e da vedação de depósito recursal administrativo da SV 21. O regime do Tema 1.203 não se estende automaticamente a créditos tributários ou a outras sanções; não considere garantia pelo valor nominal da multa suficiente sem conferir os requisitos.

5. ESTRUTURE O PROCEDIMENTO: CPC 294–299/300–310 distingue cautelar e antecipada, incidentais ou antecedentes; art. 311 é tutela de evidência, não modalidade urgente com perigo sempre exigido. Se usar os arts. 303–304 ou 305–310, indique pressupostos, aditamento/formulação do principal, atos e prazos próprios e riscos de cessação, com controle de intimações. Não use cautelar inominada autônoma como rito do CPC de 1973 nem adote prazo único para toda tutela. Considere responsabilidade por prejuízos do art. 302, recurso e possibilidade de suspensão no regime público, sem confundi-la com julgamento definitivo do mérito.

6. FORMULE PEDIDOS: descreva exatamente sanção, processo, parcela e efeito cuja suspensão se busca, prazo, destinatário e meio de comunicação, limites e contracautelas; diferencie ordem à agência e atos de cobrança/executoriedade. Na ação comum, inclua citação, confirmação final, anulação/reforma adequada e provas/valor da causa/custas/honorários pertinentes; no MS, adapte ao seu rito e limites. Não peça simultaneamente medida que esgota definitivamente o objeto sem enfrentar impedimentos e reversibilidade. Oferecimento de garantia não substitui demonstração do vício da sanção quando se pede anulação, nem torna irrelevante risco público de manutenção da atividade.

ENTREGUE: cronologia, prova de cada requisito e tese, via e competência justificadas, pedidos precisos e plano de acompanhamento/contingência, com lacunas e riscos. Não declare tutela concedida, inscrição retirada, dívida suspensa ou atividade autorizada só por ajuizamento/oferta de garantia. Cite fontes verificadas e diferencie tese repetitiva já julgada de nota histórica de suspensão dos processos.

## Dicas

Delimite o efeito pretendido: cobrança, multa, licença e interdição não se suspendem por um único automatismo. Prove perigo e risco inverso, sem dano presumido por atividade paralisada. Para crédito não tributário, confira Tema 1.203 e garantia idônea do débito atualizado mais 30%, distinguindo-a de mera cotação e contracautela. Escolha antecedente/incidental e cautelar/antecipada pelo pedido real, controlando prazos próprios. A decisão e seu cumprimento devem ser comprovados antes de afirmar suspensão efetiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
