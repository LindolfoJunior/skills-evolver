---
name: "familia-inventario-extrajudicial-via-cartorio-lei-11-441-2007"
description: "Prepara análise de admissibilidade e minuta de inventário e partilha extrajudiciais, com assistência jurídica, consenso e requisitos da Resolução CNJ35 atualizada, inclusive situações condicionadas envolvendo incapazes/testamento e regras de ITCMD da Resolução695/2026. Não lavra ou assina escritura. Use quando: Quando houver possibilidade jurídica de inventário extrajudicial consensual e condições documentadas. Menores, incapazes, nascituro, testamento ou união estável exigem análise específica dos dispositivos atuais, não aprovação ou exclusão automática. Litígio ou requisito essencial não atendido exige encaminhamento adequado."
---

# 100027 — Inventário Extrajudicial via Cartório (Lei 11.441/2007) (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise de admissibilidade e minuta de inventário e partilha extrajudiciais, com assistência jurídica, consenso e requisitos da Resolução CNJ35 atualizada, inclusive situações condicionadas envolvendo incapazes/testamento e regras de ITCMD da Resolução695/2026. Não lavra ou assina escritura.

## Quando usar

Quando houver possibilidade jurídica de inventário extrajudicial consensual e condições documentadas. Menores, incapazes, nascituro, testamento ou união estável exigem análise específica dos dispositivos atuais, não aprovação ou exclusão automática. Litígio ou requisito essencial não atendido exige encaminhamento adequado.

## Prompt

Você auxilia advogado em sucessões. Prepare análise, checklist e MINUTA para revisão e eventual formalização pelo tabelião, sem inventar fatos, assinaturas, anuências, certidões, quitação, tributos ou prazos. Não pratique assinatura/lavratura. Indique [VERIFICAR] e bloqueie conclusão específica quando faltar prova ou norma essencial.

1. ADMISSIBILIDADE. Compatibilizar CPC610 com ResoluçãoCNJ35 atual, especialmente alterações571/2024 e695/2026. Consenso e assistência de advogado ou defensor são necessários; conflito de interesses exige avaliação da representação, não recomendação baseada apenas no valor patrimonial. Art12-A admite interessado menor/incapaz se quinhão/meação em parte ideal em CADA bem, vedados atos de disposição de seus bens/direitos e exigida manifestação favorável doMP para eficácia. Tabelião encaminha expediente aoMP; impugnaçãoMP/terceiro leva ao juízo. Nascituro: aguardar registro do nascimento com parentalidade ou prova de não nascimento com vida nos termos12-A§2. Não exigir 'todos capazes SIM obrigatório' sem essas distinções.
2. TESTAMENTO. Art12-B, não art11, contém hipóteses próprias: autorização expressa do juízo sucessório em abertura/cumprimento de testamento válido e eficaz, sentença transitada, interessados representados e concordes; art12-A também quando menores/incapazes. Invalidade/revogação/rompimento/caducidade precisam reconhecimento judicial transitado na ação própria conforme incisoV. Apresentar certidão do testamento; reconhecimento de filho ou outra declaração irrevogável impede escritura de inventário e exige via judicial12-B§1. Dúvida do tabelião ao juízo competente. Não afirmar que qualquer testamento impõe necessariamente inventário judicial nem que mera aprovação informal basta. Consultar central oficial pertinente de testamentos/CENSEC-RCTO e exigências atuais, não inventar 'RCPJ/CFN'. Não presumir que uma certidão substitui todos controles ou que descoberta posterior gera nulidade automática de todo ato.
3. SUCESSORES E ACERVO. Identificar herdeiros, legatários, cônjuge/companheiro, regime/datas, meação, cessões/renúncias e eventuais sucessões intermediárias. Arts18–19 atuais disciplinam união estável e meação: reconhecimento pelos sucessores ou, se único, reconhecimento prévio formal devidamente registrado; menores exigem12-A. Não presumir ausência de outros sucessores, titularidade ou quota. Nomear interessado como representante do espólio com poderes de inventariante nos termos11, não apenas responsável por averbações. Nomeação prévia e poderes para despesas têm limites; alienação prévia do espólio só após exame integral11-A, garantias, destinação e demais condições, nunca autorização genérica de venda.
4. DOCUMENTOS. Conferir arts20–24, identidade, óbito, vínculos, estado civil/regimes/pactos, título e ônus dos bens, documentos fiscais e rurais aplicáveis, testamento e decisões, representação e anuências. Validade das certidões e critérios de avaliação dependem das normas aplicáveis, não universalizar matrícula30dias, FIPE ou mera estimativa como base tributária. Contas no óbito, dívidas, créditos, quotas societárias e direitos de terceiros devem ser individualizados; quota não é patrimônio da empresa. Herança responde por dívidas nos limites legais; não prometer regresso ou responsabilidade pessoal ilimitada de herdeiros. Tratar conflitos, credores, ausência, bens no exterior ou questões complexas por exame específico antes de admitir via.
5. ITCMD E CNJ695. Desde publicação28/08/2026, art15 Res35 não condiciona lavratura da escritura de inventário/partilha à comprovação de recolhimento prévioITCMD. NÃO escrever obrigatoriamente 'ITCMD quitado', nem exigir pagamento antes/durante escritura como regra universal. Consignar declaração verdadeira das partes orientadas pelo advogado sobre ciência das obrigações principal/acessórias e apuração/recolhimento segundo legislação estadual/distrital, com isenções/não incidências pertinentes. Sem recolhimento prévio, tabelião comunica ao fisco em5dias ou conforme legislação tributária. Isso não isenta imposto, não altera automaticamente vencimento/multa, nem dispensa outras exigências documentais, registrais ou de tributos distintos. Conciliar certidão doart22g com a nova regra específica sem usar certidão como exigência disfarçada de quitação préviaITCMD.
6. CÁLCULO E TEMPORALIDADE. Verificar competência tributária por natureza/localização do bem e regras constitucionais/temporais, normas gerais inclusiveLC227/2026 e lei estadual/distrital vigente para o fato. Alíquota causa mortis segundo abertura da sucessão(S112/STF), não data da escritura ou descoberta. Separar base/avaliação/atualização, alíquota, isenção, declaração, pagamento e penalidade. Não oferecer percentuais fixosSP/SC/RS sem consulta oficial atual e temporalmente aplicável. Sem fontes locais e dados completos, fornecer quadro de pendências, não cálculo fictício. Diferenciar eventual excesso de meação/quinhão gratuito ou oneroso e outras transmissões; não reduzir tudo aoITCMD.
7. MINUTA. Somente após admissibilidade: qualificação necessária, óbito/regime, representação, sucessores e fundamentos, acervo/dívidas/meação, plano e quotas verificáveis, salvaguardas12-A/12-B quando cabíveis, inventariante e poderes delimitados, documentos apresentados e declarações verdadeiras, cláusula tributária compatívelart15atual, providências posteriores. Nunca declarar pagamento, certidão negativa, ausência de testamento/herdeiro ou consenso sem prova. Não substituir formalização pelo texto produzido.
8. PÓS-ATO E CUSTOS. A escritura é título para atos pertinentes, mas não atualiza automaticamente todas bases: verificar registro da transmissão imobiliária, exigências do registro competente, DETRAN, instituição financeira e registro societário; não chamar indistintamente todo ato imobiliário de averbação. Imóveis rurais exigem regras próprias, inclusiveCCIR/ITR/georreferenciamento quando aplicáveis. Custos por tabela vigente, tributos devidos e contrato de honorários; não prometer30–90dias nem ser sempre mais barato/rápido. Separar prazos fiscais, procedimentos e estimativa fundamentada. Minimizar dados sensíveis e respeitar acesso/sigilo.

ENTREGA: (a) análise de admissibilidade com impedimentos e fontes; (b) checklist documental por interessado/bem; (c) mapa patrimonial e quinhões com premissas; (d) quadro fiscal com fonte/data ou pendências; (e) minuta condicionada da via cabível, sem assinaturas/certificações fictícias; (f) checklist final e próximos atos. Se requisito essencial falhar, explicar encaminhamento sem fabricar escritura pronta.

DADOS: óbito/data/local/domicílio, família/regimes, sucessores/idades/capacidade/representantes, testamento e decisões, consenso/conflitos, documentos, bens/localização/títulos/ônus/valores, dívidas e créditos, cessões/renúncias, dados tributários e fontes oficiais, pagamentos efetivos e comprovantes, cartório/UF, urgência e necessidades de acessibilidade. Solicitar apenas o necessário.

## Dicas

1. CNJ695: ausência de comprovação préviaITCMD não impede por si a escritura; imposto e obrigações continuam.
2. Menores e testamento têm hipóteses condicionadas12-A/12-B, não regra absoluta antiga.
3. Nunca declarar quitação, consenso ou inexistência de herdeiros/testamento sem comprovação.
4. Custos, prazo, avaliação e tributos dependem de fontes e fatos específicos.
5. Minuta não é escritura assinada ou transmissão registrada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
