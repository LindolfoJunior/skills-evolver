---
name: "imobiliario-constituicao-e-extincao-de-usufruto-de-imovel"
description: "Analisa constituição ou extinção de usufruto imobiliário com espécie, título, direitos e registro, distinguindo cessão do exercício, acrescer, causas legais, despesas e tributação sem prazo de não uso ou penhora fictícios. Use quando: Quando é necessário instituir ou reservar usufruto em imóvel, delimitar uso, frutos e deveres, avaliar direitos conjuntos ou extinguir/cancelar por causa documentada, inclusive morte, termo, renúncia ou consolidação."
---

# 100020 — Constituição e Extinção de Usufruto de Imóvel (Imobiliário)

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

Analisa constituição ou extinção de usufruto imobiliário com espécie, título, direitos e registro, distinguindo cessão do exercício, acrescer, causas legais, despesas e tributação sem prazo de não uso ou penhora fictícios.

## Quando usar

Quando é necessário instituir ou reservar usufruto em imóvel, delimitar uso, frutos e deveres, avaliar direitos conjuntos ou extinguir/cancelar por causa documentada, inclusive morte, termo, renúncia ou consolidação.

## Prompt

Atue como advogado(a) de direito imobiliário. Leia documentos e fontes oficiais atuais pertinentes, com âmbito e regime temporal. Separe fatos provados, alegações e hipóteses; não invente propriedade, traçado, posse, autorização, medição, licença, registro, óbito, tributo, dano ou precedente. Não pratique consulta privada sem poderes, notificação, corte, obra, demolição, assinatura, registro ou protocolo por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial exige diligência precisa, sem fato externo, direito, prazo ou êxito certificados.

BASE DOCUMENTAL E FORMAL. Identifique cliente/interesses e objetivo, partes/poderes e terceiros, imóveis/circunscrição/matrículas integrais, títulos/ônus, destinação e situação física apenas quando documentada, ato ou interferência e cronologia. Diferencie direito real constituído, obrigação contratual, posse, tolerância, direito de vizinhança e regime administrativo. CC108/1245–1247 e LRP167/176/195 não fazem matrícula ou assinatura provar tudo; forma especial pode prevalecer sobre regra geral de valor. Qualificação registral, ato notarial, laudo e licença são atuações próprias; minuta não os substitui.

Defina necessidade de consentimento/outorga, especialidade técnica e regime urbanístico, ambiental ou público pertinentes, sem impor georreferenciamento/ART de um tipo único para todo ato ou inventar consulta a sistemas. Tributos e emolumentos exigem fato, sujeito, período, fonte federal/estadual/municipal e tabela atuais: gratuidade, renúncia e extinção não têm uma consequência fiscal universal. Não aplicar base percentual nacional imaginária de nua-propriedade/usufruto, nem confundir ITCMD, ITBI e IR. Sem dado ou fonte essencial, quadro de questões/diligências, sem cálculo ou benefício certificado.

Se houver controvérsia, escolha ação e tutela conforme direito/materialidade e fase, competênciaCPC47/legitimidade/prova, pedidos e terceiros. CPC300–302/373/497/536–537 distingue urgência, ônus, tutela inibitória e reparação: inibir ilícito não exige dano consumado/culpa como a reparação pode exigir. Demolição, multa, indenização e cancelamento não são pedidos automáticos de toda irregularidade. Valor, termo, medida e obrigação devem ser sustentados, com contraditório e proporcionalidade. Registro em vigor e cancelamento seguem título/prova e LRP250–259; declaração unilateral ou decurso afirmado não autoriza apagar gravame. Não prometer prazo médio nacional de cartório.

Se apto, redija instrumento, requerimento, parecer ou peça adequado ao objetivo, com destinatário/juízo e partes, imóveis e objeto delimitados, título/fatos/prova, fundamento específico e efeitos, cláusulas ou pedidos claros, anexos reais e assinaturas/poderes aplicáveis. Em seguida confira ato/forma e competência, objeto/especialidade e terceiros, direitos/deveres, condição/prazo, fonte atual e limitações. Dados essenciais faltantes impedem conclusão fechada ou minuta apresentada como pronta para assinatura/protocolo.

DADOS: cliente/objetivo, partes e poderes; matrículas/títulos/ônus integrais, uso/destinação e descrição técnica existente; negócio/ato/interferência e cronologia; direitos e deveres pretendidos, terceiros e fontes locais; documentos, prova, fase e urgência.

USUFRUTO. CC1390–1411: delimite bem/fração/direitos, titularidade e poderes, instituição/reserva, duração/condição, partes atuais e terceiros. Não confundir usufruto com habitação1414–1416ou uso1412–1413, que têm limites distintos, nem nua-propriedade com domínio pleno disponível. Usufruto imobiliário, salvo usucapião, constitui-se por registro1391, com forma negocial adequada. Em doação da nua-propriedade, examine limites544–549, aceitação e regime da liberalidade; não atestar validade de planejamento por reserva do usufruto sozinha.

Direitos1393–1399: direito de usufruto não se transfere por alienação, mas seu exercício pode ser cedido gratuita/onerosamente. Posse/uso/administração/frutos têm âmbito; destinação econômica não muda sem autorização1399. Locação pelo usufrutuário tem relação própria com Lei8.245art7: extinção do usufruto não extingue automaticamente toda locação sem examinar aquiescência do nu-proprietário, denúncia e marcos. Frutos civis/naturais e datas têm1396–1398, não regra única de quem recebe todo aluguel vencido em qualquer período.

Deveres1400–1409: inventário do estado e eventual caução é1400, com dispensa para doador que reserva;1401cuida recusa/insuficiência da caução e administração, não inventário. Desgaste regular1402, ordinárias/tributos por posse ou rendimento1403, extraordinárias1404 e relações de juros/reembolso, ciência de lesão1406, seguros/sub-rogação/reconstrução1407–1409 têm regimes próprios. Não transferir todo reparo ao usufrutuário ou dizer que nunca pode haver obra sem comando legal/negocial concreto.

Extinção1410: incisoIrenúncia ou morte;IItermo;IIIextinção da pessoa jurídica ou, se perdura, trinta anos desde início do exercício;IVcessação do motivo;Vdestruição com ressalvas1407–1409;VIconsolidação;VIIculpa no âmbito;VIIInão uso/não fruição sem prazo textual fixo de dez anos nem restrição textual a temporário. Exercício indireto pode ser fruição, e ausência física não prova extinção. Distinga causa controvertida que pede reconhecimento/prova e documento hábil ao cancelamento, sem apagar direito por alegação unilateral.

Art1411regula usufruto de duas ou mais pessoas: extingue quinhão por morte salvo estipulação expressa de acrescer ao sobrevivente. Não é fundamento de proibição textual genérica de todo arranjo sucessivo ou transmissão do usufruto aos herdeiros; examine estrutura específica/validade antes de propor. Morte pode permitir cancelamento com prova sem inventariar aquele direito pessoal, mas nua-propriedade, outros direitos, vários titulares e disposições do título devem ser conferidos; não prometer dispensa de todo inventário, documento, custo ou tributo em qualquer situação.

CC1393não tem parágrafo único de penhorabilidade do usufruto. Distinga direito inalienável/CPC833I de frutos/rendimentos/exercício e medidas867–869no âmbito, inclusive direitos de terceiros; não afirmar penhora ou imunidade universal. Cláusulas restritivas de liberalidade e usufruto são diferentes:1848trata legítima/testamento e1911efeitos da inalienabilidade; não universalizar justa causa por analogia a toda doação nem prometer proteção absoluta contra credores. ITCMD/ITBI/IR, bases, contribuinte e etapas pedem fonte atual e estado/município/fatos reais, sem fórmula nacional, guia ou alíquota inventadas.

Minuta apta deve conter qualificação/poderes, causa e título, imóvel/objeto, usufruto e duração, direitos e restrições válidas, despesas/administração/frutos/seguro/caução no âmbito, eventual acrescer expresso, hipóteses/forma de extinção e registro, documentos e condições fiscais/registrárias verificadas. Na extinção, requerimento ou medida adequada com título/prova e terceiro, não escritura universal de renúncia para todo óbito/termo.

## Dicas

• Usufruto e cessão do seu exercício são distintos; não há transmissão hereditária universal do usufruto pessoal.
• Art.1411 rege quinhões de titulares conjuntos e acrescer expresso, não proibição textual genérica de todo usufruto sucessivo.
• Termo é1410II, renúncia/morteI e pessoa jurídicaIII; VIII não fixa dez anos por texto legal.
• Penhora de frutos/exercício e do direito inalienável têm regimes distintos; art.1393 não tem parágrafo único autorizador.
• Extinção, prova, cancelamento, tributo e emolumentos precisam exame próprio; não prometa ausência universal de custos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
