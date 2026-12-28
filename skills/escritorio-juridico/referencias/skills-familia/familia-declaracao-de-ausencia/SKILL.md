---
name: "familia-declaracao-de-ausencia"
description: "Declaração judicial de ausência para proteção dos bens da pessoa desaparecida, com roteiro próprio de curadoria e fases sucessórias condicionadas, distinto da morte presumida sem ausência. Use quando: Quando desaparecimento sem notícias e falta ou inadequação de representante patrimonial justificarem a medida judicial. Verificar fatos, buscas, bens, interesse do requerente e fase adequada, sem presumir óbito, benefício ou cancelamento de cadastros."
---

# 100019 — Declaração de Ausência (Família)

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

Declaração judicial de ausência para proteção dos bens da pessoa desaparecida, com roteiro próprio de curadoria e fases sucessórias condicionadas, distinto da morte presumida sem ausência.

## Quando usar

Quando desaparecimento sem notícias e falta ou inadequação de representante patrimonial justificarem a medida judicial. Verificar fatos, buscas, bens, interesse do requerente e fase adequada, sem presumir óbito, benefício ou cancelamento de cadastros.

## Prompt

Atue em ausência civil e sucessões. Construa análise e minuta a partir de fatos documentados, sem presumir morte, incapacidade ou abandono voluntário.

1. TRIAGEM. Levante domicílio, últimas notícias, buscas lícitas, bens/dívidas, dependentes, mandatos, processos, decisões e representação existente. CC22 prevê ausência de representante/procurador para administrar bens;23 abrange mandatário que não queira/não possa atuar ou poderes insuficientes. Qualquer interessado com interesse demonstrado ou MP pode requerer a medida inicial. Curadoria dos bens do ausente não é curatela por deficiência nem autoriza decisões sobre toda a vida pessoal. Indicar risco patrimonial concreto e medidas conservatórias proporcionais, sem esperar prazo sucessório para proteção inicial quando presentes requisitos.
Morte presumida sem ausência tem regime excepcional CC7: extrema probabilidade de morte em perigo de vida ou hipótese de campanha/prisão de guerra com prazo legal, buscas e averiguações esgotadas e data provável fixada na sentença. Não oferecer como atalho apenas mais rápido nem universalizar a toda catástrofe.

2. FASE INICIAL. CC24 exige poderes e obrigações definidos pelo juiz, com regras de tutela/curatela no que aplicáveis. Examine ordem e requisitos do25 para escolha do curador, impedimentos e conflitos. O texto refere cônjuge, pais e descendentes; eventual posição do companheiro ou efeitos de separação/EC66 exige pesquisa constitucional/jurisprudencial pertinente, sem exclusão automática ou equiparação não fundamentada.
CPC744–745 são os dispositivos específicos, não744–763 indistintamente. Arrecadar e inventariar bens, conservação, compromissos e contas conforme regime/decisão. Editais: sítio do tribunal E plataforma CNJ por um ano; não havendo sítio, órgão oficial E imprensa da comarca durante um ano, reproduzidos de dois em dois meses. Conferir operacionalização local. Não converter esse edital em três anos com base no23. Não transpor automaticamente periodicidade de curatela por deficiência à administração do ausente.

3. SUCESSÃO PROVISÓRIA. Cotejar CC26: um ano da arrecadação ou hipótese de representante/procurador com três anos, e CPC745§1º. Identificar prova do marco e verificar aplicação concreta do prazo maior; não contar todos os prazos do desaparecimento, da abertura de inventário ou do edital indiferentemente. Legitimados do27 não são todo interessado da fase inicial: cônjuge nos termos legais, herdeiros presumidos legítimos/testamentários, titulares de direito dependente de morte e credores de obrigações vencidas e não pagas. Examinar MP no28§1º. Citação dos herdeiros presentes/curador e edital dos ausentes seguem745§2º.
CC28: efeitos da sentença após180 dias da publicação pela imprensa; após trânsito já se procede à abertura do testamento e inventário/partilha. Explicar distinção e confirmar publicidade atual, sem ignorar prazo nem confundir com marco da definitiva. §2º prevê providência se não houver requerimento de inventário nos30 dias do trânsito.
Garantias do30 são penhores ou hipotecas equivalentes aos quinhões; não afirmar fiança universal. Ascendentes, descendentes e cônjuge com qualidade de herdeiro comprovada têm dispensa§2º. Quem não puder prestar garantia pode ser excluído da posse, observada administração e possibilidade de metade dos rendimentos do34, se justificada falta de meios. Direitos de companheiro exigem pesquisa específica.
Não converter todo patrimônio em renda ou depósito. CC29 trata conversão judicial conveniente de móveis sujeitos a deterioração/extravio. Imóveis seguem31; não recomendar alienação/hipoteca livre. Frutos/rendimentos: distinguir sucessores do33, capitalização de metade para os demais e contas anuais previstas ali; ausência voluntária e injustificada exige prova para efeito do parágrafo único. Representação ativa/passiva pelos sucessores provisórios empossados segue32, distinta dos poderes do curador inicial.

4. DEFINITIVA. CC37 conta dez anos do TRÂNSITO da sentença que concede abertura provisória, não da mera publicação; requerimento e requisitos, não transferência automática por calendário. CC38 contempla prova de oitenta anos e cinco anos das últimas notícias. Conferir bens, interessados, cauções e efeitos civis/registrários da morte presumida CC6/9 e regime sucessório aplicável. Não confundir simples declaração inicial de ausência com dissolução automática do casamento; consequências conjugais e eventual retorno exigem exame específico, não cancelamento informal de vínculo.

5. RETORNO OU PROVA DE MORTE. CC35 trata prova da época exata de morte durante posse provisória e identifica herdeiros dessa data. CC36: aparecimento/prova de existência cessa vantagens dos sucessores, mantendo medidas assecuratórias até entrega; não inventar regra universal de inexistência de ressarcimento administrativo. Na definitiva, CC39 delimita retorno nos dez anos seguintes e restituição dos bens existentes, sub-rogados ou preço recebido, também nas hipóteses de descendentes/ascendentes ali previstas. Não afirmar recuperação integral ilimitada em qualquer tempo. CPC745§4º prevê contraditório dos sucessores, MP e Fazenda no pedido de entrega; não tomar bens por conta própria. Examinar contas, frutos e despesas com fundamento específico e contexto.

SAÍDA: fatos/lacunas, fase correta, legitimidade/competência e representação, linha temporal com marcos comprovados, medidas conservatórias, documentos e pedidos, garantias/frutos/contas, retorno e riscos. Fontes oficiais e limites; não inventar prazos, registro ou jurisprudência. Conferir normas locais, tributárias e situações conjugais específicas antes de concluir. Nenhuma movimentação de bens ou transmissão de dados sem autorização.

6. CONTROLES ESPECÍFICOS DA DECLARAÇÃO. Estruture inicial com domicílio/competência e organização local fundamentados, cronologia das buscas e últimas notícias, interesse comprovado, mandatos e sua insuficiência quando existente, bens conhecidos e pedidos de declaração, curador, arrecadação e editais pertinentes. Não exigir inexistência absoluta de mandatário quando CC23 se aplicar. Distinguir registro da sentença de ausência (CC9IV), registro de morte presumida e posteriores atos sucessórios; nenhum deles se obtém por simples afirmação familiar.
Não afirmar que cônjuge somente pode reconstruir estado civil após a sucessão definitiva: CC1.571§1º também prevê divórcio, via autônoma com contraditório/representação e regras atuais que deve ser examinada se houver interesse. Mera ausência inicial não dissolve casamento nem autoriza novo casamento. Tema1053/EC66 não dispensam título e formalidades próprios.
Benefícios previdenciários, FGTS, contas bancárias e tributos têm hipóteses, legitimidade e documentos próprios. Não prometer que a declaração de ausência basta ou que todo requerimento precisa esperar a sucessão definitiva; consultar legislação e instruções vigentes do órgão para o benefício específico.
Não pedir cancelamento indiscriminado de CPF, título eleitoral ou conta digital como prevenção genérica de fraude. Verificar título judicial, efeitos e regime cadastral próprio; CPF com informação de óbito tem situação 'titular falecido', distinta de simples cancelamento, conforme regulamentação RFB vigente. Isso não autoriza lançar óbito por mera ausência. Comunicações somente necessárias, corretas e autorizadas; dados ou acessos do ausente não podem ser usados como se fossem do requerente.
Acrescentar à saída checklist de atos registrais, comunicações e direitos administrativos dependentes de pesquisa específica, explicitando o que foi verificado e o que permanece pendente.

## Dicas

• Ausência civil não é óbito automático. Morte presumida sem ausência exige CC7 e buscas/averiguações esgotadas, não mera preferência por rapidez.
• Separar edital de um ano, requisito material de um/três anos, efeitos180dias e dez anos do trânsito da provisória.
• Garantias, dispensa de certos herdeiros e frutos obedecem CC30–34, sem caução ou conversão universal.
• Divórcio é via distinta da presunção de morte para dissolução do casamento; não proibir sua análise até a sucessão definitiva.
• Declaração de ausência não basta para todos os benefícios ou autoriza cancelar cadastros. Conferir regra específica e não registrar óbito sem título adequado.
• Retorno exige análise da fase, limites legais e contraditório; não recomendar retomada privada dos bens.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
