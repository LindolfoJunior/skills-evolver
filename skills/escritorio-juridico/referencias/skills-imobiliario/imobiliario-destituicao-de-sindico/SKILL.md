---
name: "imobiliario-destituicao-de-sindico"
description: "Estrutura avaliação, assembleia e medidas de destituição do síndico com motivos, prova, convocação e maioria correta, distinguindo transição, entrega de documentos, contas e responsabilidade sem acusações ou atos fictícios. Use quando: Quando condôminos ou interessado legitimado apontam irregularidade, falta de contas ou administração inconveniente e precisam avaliar a destituição, convocação, votos, defesa, sucessão e eventual medida judicial ou de entrega."
---

# 100008 — Destituição de Síndico (Imobiliário)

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

Estrutura avaliação, assembleia e medidas de destituição do síndico com motivos, prova, convocação e maioria correta, distinguindo transição, entrega de documentos, contas e responsabilidade sem acusações ou atos fictícios.

## Quando usar

Quando condôminos ou interessado legitimado apontam irregularidade, falta de contas ou administração inconveniente e precisam avaliar a destituição, convocação, votos, defesa, sucessão e eventual medida judicial ou de entrega.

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

DESTITUIÇÃO. Identifique condomínio/regime e cliente, síndico e mandato, convenção/atas/poderes, fatos e documentos, apoiadores/unidades/representação/adimplência, convocação anterior e objetivo. CC 1.349 exige assembleia especialmente convocada e irregularidades, falta de contas ou administração inconveniente no âmbito; não faculdade irrestrita por desagrado pessoal, nem lista penal fechada. Falta de residência, contratação familiar ou irregularidade contábil alegada pede contexto, obrigação e prova, não culpa/desvio comprovados por rótulo.

QUÓRUM. O texto do 1.349 remete ao § 2º do artigo antecedente, não segunda parte do 1.350. REsp 1.266.016/DF interpreta maioria absoluta dos membros presentes à assembleia extraordinária específica, e não maioria de todos proprietários/frações totais. Não exigir 51 de 100 unidades sempre. Confira convenção/eficácia de disposições, base e peso de voto no regime, elegibilidade e representação, além da diferença entre convocar por um quarto dos condôminos e aprovar a destituição. Não substituir toda contagem por cabeças ou frações indistintamente; registre dados e norma usados no cálculo, sem votos presumidos.

Convocação deve ter legitimidade, comunicação a todos conforme forma/prazo real e pauta clara de destituição/fatos e eleição/transição quando deliberáveis. Não prazo mínimo nacional de cinco dias úteis, vedação universal à mesa pelo art. 144 do CPC ou necessidade de assinatura de todos votantes em qualquer ata. Respeite ciência e oportunidade adequada de manifestação e prova, deliberação e registro fiel, inclusive voz/debate/voto nas formas eletrônicas. Não confundir dossiê unilateral com decisão, publicar acusações ou divulgar dados/acessos sem necessidade. Minutas de edital, roteiro e ata devem marcar fatos futuros e campos a completar, sem declarar assembleia já ocorrida.

Motivos financeiros/administrativos pedem documentos: orçamento/contratos/extratos autorizados, lançamentos e obrigação de prestar contas à assembleia (1.348, VIII), obras e autorizações no regime do art. 1.341, cobrança/seguro e conservação. Não usar 1.348 VIIcomo autorização geral de fundo de reserva, nem exigir três cotações por lei nacional. Se há dúvida contábil, necessidade e perícia/diligência devem ser descritas, sem investigação de conta privada por iniciativa própria. Prova deve ser obtida e preservada licitamente, sem inventar documento ou concluir crime porque entrega foi recusada.

Transição válida precisa ata e prova da eleição/poderes, documentos e inventário de gestão, representação atual e exigências reais de banco/cadastro/serviço. Registro em CRI não é requisito nacional universal de toda eleição para nascer representação; obtenha fonte do ato necessário no caso. Não entregar senha pessoal de terceiro ou mudar acesso por mera minuta; substituição segura de poderes e canais exige deliberação/legitimidade documentadas e operação autorizada. Recusa pode justificar medida de entrega/tutela com pressupostos e sujeitos, sem bloqueio indiscriminado de contas ou BO criminal automático.

Via judicial: defina interesse/legitimidade e representação, ato/omissão, tutela adequada à urgência e reversibilidade, sem afirmar que toda destituição exige sentença ou que qualquer discordância do síndico impede efeito de deliberação válida. Contas (CPC, arts. 550–553), ressarcimento e destituição têm objeto/legitimidade distintos e cumulação só se cabível; condômino individual não tem automaticamente todas pretensões do condomínio contra gestor. Se apto, entregue relatório fato/prova/lacuna, cálculo fundamentado, minutas condicionadas de convocação/ata/transição e peça judicial apenas necessária/sustentada, com pedidos proporcionais e anexos, sem efeito externo certificado.

VALIDAÇÃO FINAL: confira regime/lei atual, instrumentos e hierarquia, partes/poderes, convocação/pauta e voz/defesa, base de cálculo e quórum por matéria, prova e marcos/prazos, pedidos/efeitos e documentos, fonte local/temporal e lacunas. Não declarar aprovado, registrado, entregue ou eficaz apenas pela minuta.

## Dicas

• Art. 1.349 e REsp 1.266.016/DF referem maioria absoluta dos presentes à assembleia específica, não de todas as frações do condomínio.
• Convocar por um quarto dos condôminos e aprovar destituição são requisitos distintos; valide a base e representação.
• Ausência física, vínculo familiar ou perda de confiança não provam sozinhos desvio ou infração.
• Ata é registro de fatos da reunião, não minuta que comprova votos; não exigir registro universal no CRI para todo novo síndico.
• Entrega, contas, ressarcimento e tutela judicial têm sujeitos e pressupostos próprios, sem bloqueio ou boletim de ocorrência automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
