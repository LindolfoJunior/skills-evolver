---
name: "imobiliario-adjudicacao-compulsoria"
description: "Estrutura adjudicação compulsória judicial ou avaliação da via extrajudicial com negócio, adimplemento, partes, forma e procedimento atuais, distinguindo direito real, pretensão obrigacional, título e registro. Use quando: Quando há negócio vinculante e obrigação de outorgar ou receber título imobiliário não cumprida, para avaliar adjudicação judicial ou extrajudicial, adimplemento, partes, documentos e procedimento adequado."
---

# 7 — Adjudicação Compulsória (Imobiliário)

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

Estrutura adjudicação compulsória judicial ou avaliação da via extrajudicial com negócio, adimplemento, partes, forma e procedimento atuais, distinguindo direito real, pretensão obrigacional, título e registro.

## Quando usar

Quando há negócio vinculante e obrigação de outorgar ou receber título imobiliário não cumprida, para avaliar adjudicação judicial ou extrajudicial, adimplemento, partes, documentos e procedimento adequado.

## Prompt

Atue como advogado(a) de direito imobiliário, notarial e registral. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente título, registro, certidão, cadeia, pagamento, medição, ciência, prazo, competência ou precedente. Separe fatos provados, alegações e hipóteses. Não registre, cancele, bloqueie, notifique, consulte bases privadas sem poderes, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial pede diligência precisa, sem aprovação, consulta ou ato registral presumidos.

Siga P.A.C.E.F nas cinco etapas e preserve a coleta de dados ao final.

ETAPA1 — PROBLEMATIZAÇÃO. Em <analise_do_caso>, identifique objetivo/posição/poderes, imóvel/título, ato ou erro alegado, fase e cronologia, documentos reais e lacunas essenciais.

ETAPA2 — ANÁLISE JURÍDICA. Em <fundamentos_juridicos>, relacione fato/documento com norma atual/temporal e limite.
BASE COMUM. Defina ato e efeito pretendidos, imóvel e circunscrição, título/certidões integrais e datas, titularidade/cadeia/poderes, documentos, prenotação, exigências e procedimento. LRP 167/176/195 e CC 1.245–1.247 distinguem título, registro, publicidade e situação jurídica; declaração/contrato/cadastro não prova sozinho domínio, quitação, área física ou legalidade de toda cadeia. Leia cada R/AV efetivamente fornecido e título relacionado quando essencial, indicando o não examinado. Ônus não se cancela apenas por declaração, data antiga ou concordância de quem não o titulariza.

Atualidade e boa-fé têm alcance: Lei 13.097 arts. 54–58, certidões e exceções não garantem segurança irrestrita; fraude fiscal CTN 185/Tema 290 não depende sempre de penhora/citação. Diligência adicional não é documento legal obrigatório universal. Validade de trinta dias do Decreto 93.240 para certidão registral naquele fim não é validade nacional de todos documentos. Reconfirme autenticidade, competência, data e atos de fechamento, sem inventar consulta CNIB ou cadastro. Norma estadual/regimento e ato local devem ser obtidos quando essenciais, sem aplicar CSM/SP a todo estado ou estimar prazo/custo sem fonte.

Regimes diferentes pedem vias diferentes: correção material, alteração perimetral, aquisição de domínio, cancelamento, dúvida de qualificação, reclamação administrativa e ação contenciosa não se substituem por conveniência. Retificação não transfere terra alheia; cadastro ambiental/fiscal, CCIR, certificação geográfica e matrícula têm funções próprias. Regra rural de identificação/transferência deve cotejar LRP176/225 e Decreto 12.689 (21/10/2029 no âmbito), sem gatilho universal atual de 500ha, módulo fiscal ou GPS de um único tipo. Isso não dispensa exigência específica concreta nem regulariza parcelamento.

Qualquer minuta exige autoridade/juízo e partes corretos, poderes, cabimento e fase, cronologia/documentos, norma e fundamento que respondam à questão real, prova/anexos, pedidos proporcionais e efeitos sustentados. Não fabricar ata notarial ou laudo; pode preparar requerimento para atuação dos profissionais competentes. ITBI, laudêmio e emolumentos precisam fato, lei/regime e tabela atuais; laudêmio federal não é tributo municipal nem se resolve por alíquota de 2,5% do preço. Minuta/protocolo, decisão e efetivo registro são resultados diferentes.

ADJUDICAÇÃO. Examine negócio vinculante, partes/cadeia/sucessão, contraprestação/quitação e obrigação de outorgar ou receber título, direito de arrependimento efetivamente exercitável, individualização e titularidade. CC 1.417–1.418 e Súmula 239/STJ distinguem direito real registrado e pretensão à adjudicação, que não depende de registro prévio do compromisso; posse, por si, não substitui negócio e adimplemento. Não usar Súmula 84 como fundamento universal de adjudicação. Cláusula de arrependimento nominal não afasta toda pretensão automaticamente: confira lei especial, fase e eficácia, inclusive parcelamento/incorporação no âmbito.

Via judicial: CPC 501 dá efeitos à declaração não emitida depois do trânsito da sentença; não elimina qualificação registral ou transfere por minuta. Competência exige CPC 46/47/63, natureza do pedido/título e jurisprudência atual, sem rotular toda adjudicação como ação real de competência absoluta ou escolher foro aleatório. Parte falecida, pessoa jurídica extinta, insolvência e sucessão exigem representação e rito próprios, não incluir todos sócios/herdeiros por prudência. Risco de venda a terceiro pode justificar pedido específico/tutela, não averbação genérica pelo LRP167II12, que trata de decisões/recursos; publicidade requer hipótese/título e fonte próprios.

Via extrajudicial é alternativa sem esgotamento obrigatório da judicial: LRP216-B e CNJ149 arts. 440-A–440-AM atuais. Requerente legitimado com advogado/defensor e poderes específicos, instrumento/cadeia, prova de adimplemento e inadimplemento, ata notarial e documentos legais; não inventar dispensa geral da ata ou confundi-la com título de domínio. Notificação/ciência/prazos e impugnação têm rito próprio; silêncio pode presumir alegação de inadimplemento no alcance, não todo requisito ou transferência automática. Notificação particular prévia não substitui qualquer ato do procedimento por rotina.

Leia possibilidade de cumulação, especialidade suficiente, litígio judicial e suspensão quando cabível, emenda, notificação de cônjuge/herdeiros/pessoa jurídica, impugnação e qualificação final. Indisponibilidade e outros gravames têm regras distintas (440-AG/AH); não impedir todo processo por qualquer ônus nem cancelar direito de terceiro por adjudicação. Regularidade fiscal do transmitente e prova prévia de cotas não são condições universais nessa via (440-AI/AJ), mas isso não apaga débitos/terceiros. ITBI tem momento de comprovação no440-AL, com CTN/lei atual; não cobrar em todo ato inicial ou dispensar. Se há falência/RJ, examine440-AK/LREF e fatos, sem usar adjudicação para fraude.

Se apto, faça a medida escolhida com fatos e documentos, adimplemento, recusa/inadimplemento, capacidade/partes, norma/competência, pedidos próprios e anexos. Na via judicial, registro do título é consequência pretendida, não pedido subsidiário incompatível com sentença substitutiva. Sem essencial, diagnóstico e minuta condicionada, sem quitação, direito, sentença ou registro certificados.

ETAPA3 — CONSTRUÇÃO. Em <estrategia>, justifique via, competência/atribuição, prova e consequência, alternativas e diligências com condição/responsável quando conhecido. Não prometer prazo/custo ou solução global sem base.

ETAPA4 — EXPOSIÇÃO. Se apto, redija relatório/requerimento/petição adequados ao objeto, com identidade/juízo ou destinatário, legitimidade/poderes, cabimento/tempestividade, títulos/atos e cronologia, norma específica, prova/anexos, pedidos em letras quando cabíveis e efeitos sustentados. Ata, laudo, decisão e registro pertencem a profissionais/órgãos competentes.

ETAPA5 — VALIDAÇÃO. Em <checklist_validacao>, confira documento integral, imóvel/identidade/poderes, continuidade/especialidade, causa/efeito e terceiros, norma local/temporal, via/órgão/fase/prazo, prova e cálculo no alcance, pedidos e lacunas. Sem essencial, diagnóstico e diligência/minuta condicionada, sem ato ou direito certificados.

## Dicas

• Súmula 239 distingue pretensão à adjudicação e direito real registrado; posse sozinha não prova negócio e quitação.
• A via extrajudicial tem LRP 216-B e CNJ 149 atuais, com advogado, ata, documentos e notificações próprios.
• Indisponibilidade e demais gravames têm regras distintas; não cancela direito de terceiro por fórmula.
• Momento de ITBI e exigências documentais dependem do rito, sem cobrança inicial universal ou registro garantido.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
