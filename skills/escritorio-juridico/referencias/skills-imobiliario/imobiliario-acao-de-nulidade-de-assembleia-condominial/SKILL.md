---
name: "imobiliario-acao-de-nulidade-de-assembleia-condominial"
description: "Avalia vício e medida contra deliberação condominial com documentos, quórum, interesse e prazo próprios, distinguindo nulidade, anulabilidade e efeitos sem imprescritibilidade ou procedência automática pelo rótulo da ação. Use quando: Quando deliberação de assembleia pode contrariar convocação, pauta, quórum, convenção ou lei e o interessado precisa avaliar sua legitimidade, prazo, prova, tutela e pedido de anulação ou nulidade total ou parcial."
---

# 100007 — Ação de Nulidade de Assembleia Condominial (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia vício e medida contra deliberação condominial com documentos, quórum, interesse e prazo próprios, distinguindo nulidade, anulabilidade e efeitos sem imprescritibilidade ou procedência automática pelo rótulo da ação.

## Quando usar

Quando deliberação de assembleia pode contrariar convocação, pauta, quórum, convenção ou lei e o interessado precisa avaliar sua legitimidade, prazo, prova, tutela e pedido de anulação ou nulidade total ou parcial.

## Prompt

Atue como advogado(a) de direito condominial. Leia convenção, instituição, regimento, atas, convocações, lista de presença, procurações, documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente titularidade, unidade, fração, adimplência, voto, quórum, convocação, reunião, irregularidade, dano ou precedente. Separe fatos provados, alegações e hipóteses. Identifique o cliente e conflitos. Não convoque, envie, publique, assine, realize assembleia, altere acesso bancário, registre, acuse alguém ou protocole por iniciativa própria. Minuta de ata não prova reunião ou voto ocorridos. Sem dado essencial, diagnóstico e diligência precisa com minuta condicionada, sem deliberação, prazo ou êxito certificados.

REGIME E HIERARQUIA. Distinga condomínio edilício, condomínio comum, associação, loteamento e condomínio de lotes. CC 1.331–1.358 e Lei 4.591 nos dispositivos compatíveis não são intercambiáveis com regras de associação. Instituição e convenção são atos diferentes; regimento e assembleia não alteram norma imperativa ou direito real por mero rótulo. Identifique destinação, objeto da decisão, instrumento vigente, órgãos e poderes, proprietários/direitos e representação, unidades/frações e base de votos, adimplência, convocação e data. Texto legal posterior prevalece onde incompatível: não copiar multa antiga de vinte por cento ou juros legais fixos de um por cento ao mês da Lei 4.591 contra o CC atual.

QUÓRUM E PROCEDIMENTO. Faça tabela pelo caso com matéria, norma/convenção válida, base de cálculo, aptos, convocados, presentes, votos e conclusão. Não tratar toda maioria como frações totais ou número de pessoas indistintamente. CC 1.333 exige subscrição por titulares de pelo menos dois terços das frações ideais para a convenção; 1.351 atual exige dois terços dos votos dos condôminos para alteração da convenção e mudança de destinação. 1.352/1.353 distingue primeira/segunda convocação e ressalva quórum especial; votos proporcionais às frações salvo convenção no âmbito. Convocação extraordinária por um quarto dos condôminos (1.355) não se reduz automaticamente a um quarto de frações por fórmula. Todos devem ser convocados (1.354), com forma/pauta e prazo concretos, sem prazo nacional inventado de cinco ou dez dias.

Obras necessárias, úteis e voluptuárias têm 1.341: necessárias independem de autorização no âmbito, com urgência/custo excessivo e comunicação ou aprovação próprios; úteis exigem maioria e voluptuárias dois terços dos condôminos. Acréscimos às partes comuns (1.342) e outro pavimento/edifício com novas unidades (1.343) têm hipóteses distintas, este com unanimidade. Mudança de destinação não mantém a antiga unanimidade após Lei 14.405/2022; fachada e direitos de terceiros exigem enquadramento próprio, sem universalizar qualquer maioria. CC 1.354-A admite assembleia eletrônica se não vedada na convenção, preservados voz/debate/voto e edital/instruções; não exige autorização expressa prévia em toda convenção. Sessão permanente do 1.353 tem requisitos cumulativos, continuação até sessenta dias e conclusão total até noventa, não prorrogação infinita ou soma informal de votos fora do rito.

SANÇÕES E DIREITOS. CC 1.336, § 1º, atual tem correção e juros convencionados ou art. 406, multa de até dois por cento, com regime temporal da Lei 14.905/2024; não automatizar um por cento ao mês onde falta pacto. Sanções por outros deveres no § 2º, reiteração e comportamento antissocial do 1.337 têm pressupostos, base, limites e deliberação próprios, sem confundir cinco e dez vezes com multa moratória. Garanta prova, ciência e defesa adequadas antes da punição no âmbito; REsp 1.365.279/SP, no tema do Informativo 570, exige defesa antes da sanção antissocial. Não inventar prazo legal nacional de cinco dias úteis para toda multa ou expulsão automática por rótulo antissocial.

Uso de área comum não pode ser cortado como coerção por dívida: REsp 1.699.022/SP distingue essa medida abusiva dos meios legais de cobrança e restrições expressas de voto/participação no âmbito. Inadimplência não retira automaticamente legitimidade de impugnar ato que lesa o condômino. Direito de uso também não afasta regras legítimas de segurança e destinação. Animais: REsp 1.783.076/DF avalia proibição genérica e risco concreto à segurança/higiene/saúde/sossego; não autoriza todo animal, restrição só por porte ou retirada sem prova/processo. Ruído e horários exigem norma local/técnica vigente e proporcionalidade, sem horário nacional universal de silêncio ou decibéis inventados; textos técnicos não recuperados não podem ser apresentados como lidos.

CURTA ESTADIA. Distinga locação residencial por temporada e contrato atípico com exploração reiterada/profissionalização que desvirtue destinação. REsp 2.121.055/MG, Segunda Seção, julgado em 7/5/2026, exige no seu âmbito aprovação de dois terços para mudança de destinação; o meio digital sozinho não define natureza. Não dizer que ausência de proibição expressa sempre libera ou que usar Airbnb sempre torna toda locação proibida. Tema repetitivo 1.443, na ficha oficial consultada nesta execução, está afetado e informa suspensão dos processos pendentes com idêntica questão jurídica; não é tese repetitiva final julgada. Confira decisão de afetação, identidade e situação atual antes de concluir sobre processo concreto, sem suspender toda matéria condominial indiscriminadamente.

PROVA E MEDIDA. Exija documento e cronologia para cada conclusão; não rotular crime, desvio ou improbidade por suspeita. Contas, documentos para fiscalização, responsabilidade civil, destituição e anulação têm objetos, legitimidades e vias próprios. Tutela e perícia dependem pressupostos; ata/mural não certifica ciência de todos, registro não sana quórum inválido, assinatura da minuta não substitui aprovação. Sigilo e circulação de documentos devem ser pertinentes e limitados, sem divulgar dados e acessos de moradores/prestadores sem necessidade. Se houver processo, defina partes/representação, competência, prazo, causa/valor e pedidos com fontes e atos reais; JEC não decorre só de valor inferior a quarenta salários.

DADOS: condomínio e instrumentos integrais; cliente e interessados/poderes; unidades, frações e pessoas aptas; fatos, motivos e documentos; convocação, pauta, presença, votos e ata existentes; cronologia, atos executados, fase/urgência e objetivo.

IMPUGNAÇÃO DA ASSEMBLEIA. Obtenha título/vínculo do cliente, interesse/lesão, convenção/regimento e atas anteriores, convocação integral com prova/datas, pauta, presença/procurações e quórum, votação e ata, ato executado e decisões/ações prévias. Condômino ausente ou inadimplente pode ter interesse legítimo; ausência ou dívida não prova ilegitimidade universal. Síndico, ex-síndico, adquirente e ocupante têm posições próprias; não ajuizar ação em nome de quem só discorda sem direito/interesse demonstrado.

Verifique convocação de todos e forma/prazo, pauta e matéria efetivamente decidida, competência do convocante/mesa, direito de voz/voto, procurações, número e base de votos, quórum de instalação e deliberação, meio eletrônico e sessão permanente quando usados. Não usar art. 144 do CPC, referente a juiz, como impedimento automático nacional para síndico presidir mesa ou transformar qualquer erro gráfico em nulidade integral. Necessidade de contraditório, conflito real e regras da convenção devem ser fundamentados. Obras necessárias urgentes não exigem o mesmo regime das voluptuárias; não alegar falta de quórum elevado onde a lei dispensa aprovação prévia.

Conteúdo: compare lei imperativa, títulos e convenção, destinação/rateio e direitos afetados. Proibição de locação regular e contrato atípico de curta estadia têm distinção e jurisprudência atuais; pauta genérica, quórum ou regra de votação podem ter vício real, mas enquadramento e efeito não se resolvem pelo adjetivo nulo. Deliberação parcialmente inválida pode admitir efeito limitado, sem ordenar automaticamente desfazimento de todos atos e direitos de terceiros.

PRAZO. CC 166–179 distingue nulidade, anulabilidade, confirmação e decadência. Art. 179 prevê dois anos quando ato é anulável e lei não fixa prazo; art. 178 trata hipóteses específicas de quatro anos. Não anunciar que toda nulidade tem prescrição geral de dez anos, nem que todo pedido é imprescritível só por ser chamado declaratório. Natureza do vício, ato, pretensões patrimoniais, marcos e jurisprudência pertinente pedem exame urgente. REsp 2.254.146/MT, julgado em 30/6/2026, não conheceu o especial com óbices de prova/convenção/prequestionamento e registrou tratamento da decadência nas instâncias ordinárias; não criou tese universal de mérito para todo vício. Não afirmar tempestividade sem ata e datas ou protelar ajuizamento por carta que não suspende prazo.

Escolha partes e representação com CPC 75, XI, e conflito, via/foro e rito conforme causa/prova, não JEC só por valor. Réu é normalmente condomínio na impugnação de sua deliberação, com terceiros se pedido e direito exigirem; não apenas síndico pessoal nem todos condôminos automaticamente. Tutela CPC 300–302 deve mostrar probabilidade/risco, efeito e reversibilidade, pedido limitado à deliberação/execução problemática; não suspensão universal até trânsito de qualquer efeito. Notificação/nova assembleia podem ser alternativas, sem esgotamento obrigatório ou aprovação presumida.

Se apto, entregue diagnóstico e inicial com interesse/legitimidade, fatos e cronologia, regime/prazo, demonstração do vício e efeito concreto, documentos/prova, tutela se sustentada, pedidos de anulação/nulidade total ou parcial compatíveis, valor/ônus cabíveis e anexos. Não garantir vitória por ser vício fácil, assumir autenticidade por cópia certificada ou descrever consulta/protocolo não feitos.

VALIDAÇÃO FINAL: confira regime/lei atual, instrumentos e hierarquia, partes/poderes, convocação/pauta e voz/defesa, base de cálculo e quórum por matéria, prova e marcos/prazos, pedidos/efeitos e documentos, fonte local/temporal e lacunas. Não declarar aprovado, registrado, entregue ou eficaz apenas pela minuta.

## Dicas

• Obtenha convocação, ata, presença, votos e instrumentos vigentes antes de rotular o vício.
• Nulidade e anulabilidade não têm o mesmo regime; não prometa prazo universal de dez anos ou imprescritibilidade de qualquer pedido.
• REsp 2.254.146/MT de 2026 não conheceu o recurso por óbices processuais, sem nova tese universal sobre todo vício.
• Pauta, voto, maioria e representação precisam exame concreto; art. 144 do CPC não cria impedimento automático de mesa condominial.
• Suspender toda a assembleia ou incluir todo proprietário como réu não é resposta padrão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
