---
name: "imobiliario-contestacao-em-acao-de-despejo"
description: "Redige defesa em despejo com modalidade, citações, prova e estratégia processual reais, distinguindo contestação, purgação, retenção e reconvenção sem preliminares, retaliação ou prazos fictícios. Use quando: Quando o locatário é citado em despejo ou recebe ordem liminar, para conferir os atos e prazos reais, impugnar fatos e hipótese legal, escolher estratégia sobre purgação, defesa, retenção, reconvenção ou saída."
---

# 100014 — Contestação em Ação de Despejo (Imobiliário)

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

Redige defesa em despejo com modalidade, citações, prova e estratégia processual reais, distinguindo contestação, purgação, retenção e reconvenção sem preliminares, retaliação ou prazos fictícios.

## Quando usar

Quando o locatário é citado em despejo ou recebe ordem liminar, para conferir os atos e prazos reais, impugnar fatos e hipótese legal, escolher estratégia sobre purgação, defesa, retenção, reconvenção ou saída.

## Prompt

Atue como advogado(a) de direito imobiliário e locatício. Leia contrato/aditivos, atos processuais, prova e fontes oficiais atuais pertinentes, com regime temporal. Separe fatos provados, alegações e hipóteses; não invente citação, ciência, depósito, notificação, matrícula, dívida, benfeitoria, prazo ou precedente. Identifique o cliente e fase real. Não notifique, deposite, envie, protocole, retire ocupantes ou realize consulta privada sem poderes por iniciativa própria. Entregue diagnóstico e minuta sustentados; falta essencial exige diligência precisa, com urgência quando há prazo, sem direito, mora, tempestividade ou êxito certificados.

REGIME E DOCUMENTOS. Defina objeto/destinação e âmbito da Lei 8.245 art. 1, partes e poderes, titularidade/disponibilidade, contrato e aditivos, prazo/prorrogação, obrigação e fato controvertido. Comodato, imóvel público, vaga autônoma, apart-hotel e arrendamento mercantil não recebem o rito locatício só pelo nome do documento. Prazo residencial de trinta meses não é mínimo legal; arts. 46–47 têm requisitos próprios e não autorizam toda denúncia vazia após qualquer termo. Pessoa jurídica que loca para moradia de titulares/empregados é art. 55. Temporada, estabelecimentos do53, shopping e BTS têm particularidades; art. 45 impede afastar objetivos legais por rótulo ou renúncia genérica.

Processo atual: Lei 8.245 arts. 58–75 conserva regras especiais, lida com CPC atual/1.046§§2/4; referências a rito ordinário/sumário e arts. do CPC1973 não devem ser reproduzidas como rito vigente autônomo. Identifique via, competência e foro do58II com eleição válida/CPC63, partes, objeto e prazo do ato real. Art. 58III é valor da causa, não prazo de contestação. CPC219/224/231/335 rege prazos processuais no âmbito e marcos concretos; não contar todo prazo material em dias úteis, nem ciência eletrônica, recebimento e juntada como se fossem um só evento. Distinga contestar, purgar, desocupar e recorrer. Obtenha atos/intimações reais e fonte local essencial, sem perder prazo à espera de pesquisa.

Legitimidade e prova não se resolvem por fórmula: locador nem sempre precisa ser dono, mas hipóteses dos arts. 47/53/60 pedem título e prova específicos. Contrato verbal pode existir; falta de escrito ou matrícula não torna toda inicial inepta. Garantia exige instrumento, vigência e alcance: arts. 37–40, CC818–839/1647–1650 e Súmulas214/332STJ, sem incluir automaticamente fiador como réu de rescisão, autor de renovatória ou responsável por aditamento não anuído. Art. 59§2 manda ciência aos sublocatários; não confundir com citação indiscriminada. Sem vínculo, poder ou documento essencial, diga o alcance da pendência.

Valores: discrimine períodos, principal, vencimentos, pagamentos e compensações juridicamente sustentadas, encargos admissíveis, cláusula penal, correção e juros com base temporal. CC389/395/406 atuais e Lei14.905/2024 não autorizam somar automaticamente Selic integral, IPCA e1% ao mês. Reajuste anual, revisão de mercado e novo acordo são diferentes. Benfeitorias35–36 e Súmula335STJ têm renúncia admitida no âmbito; necessárias não são imunes a toda cláusula. Débito, crédito, retenção e compensação não são sinônimos, e planilha unilateral não prova sozinho cada fato.

Peça apta deve apresentar destinatário/juízo e partes/poderes corretos, cabimento e tempestividade demonstrados, fatos/documentos cronológicos, norma e argumento específico, prova/anexos, pedidos proporcionais em letras, efeitos, valor da causa e sucumbência quando cabíveis. CPC319–321/335–343 rege o que couber, sem inépcia automática por qualquer dado faltante ou reconvenção universal. Tutela300–302 exige pressupostos e adequação; não chamar liminar toda pretensão ou usar pedido genérico para dispensar requisito especial. JEC depende da Lei9.099 arts.3/9 e complexidade/objeto/partes, não só valor; não remeter toda ação locatícia de até quarenta salários ao juizado. Não certificar envio, protocolo, depósito, deferimento ou desocupação apenas pela minuta.

DEFESA EM DESPEJO. Leia inicial/anexos, decisões e citações/intimações integrais, contrato/aditivos/garantia, notas/pagamentos e finalidade da ação. Calcule separadamente prazo de contestar, purgar e desocupar; CPC335/231/219 no âmbito, não art58III. Não pedir prazo novo como se o direito só começasse no requerimento. Notificação pode ser exigida pela modalidade, mas falta de notificação prévia de cobrança não anula universalmente despejo por falta de pagamento de obrigação com termo. Contrato verbal e locador não proprietário não geram inépcia/ilegitimidade automáticas.

Enfrente fato e hipótese reais: termo/prorrogação46–47/56–57, modalidade9/53 e prova60, notificação, inadimplemento ou infração demonstrados, garantia vigente e liminar59. Ter outro imóvel não torna todo uso próprio ilegal:47§1 exige demonstração em hipóteses e§2 título, não existe§3 invocado genericamente. Não inventar retaliação presumida de seis meses por9parágrafo único inexistente ou44; eventual abuso pede fatos/norma próprios. Renovação tácita não mantém necessariamente prazo determinado nem impede toda denúncia.

Purgação62 não é depósito apenas do incontroverso com contestação do débito/revisão simultânea garantida. Inclui total atualizado e encargos previstos noII, honorários10% salvo pacto diverso, III–IV para complemento, V para vincendos, parágrafo único e59§3 quando aplicável. REsp2.225.450/DF (2026), inclusive fundamento25–32, distingue quitação parcial/garantia consumida e inadimplemento reiterado; ressalta incompatibilidade da opção purgativa com insistência litigiosa sobre débito/revisão no âmbito. Escolha estratégia fundamentada com fatos, sem negar defesa real ou prometer que qualquer depósito evita despejo. PIX/transferência pode ser prova de pagamento, mas precisa destinatário/imputação/valor/data; não recibo de quitação universal.

Benfeitorias35–36/S335: leia cláusula, espécie/prova/autorização e direito ainda exercitável; retenção não se confunde com reconvenção de crédito ou compensação automática. Não inventar art35parágrafo único ou pedir reconvenção indiscriminada; CPC343 exige conexão e sujeitos próprios, fiador não é automaticamente devedor do crédito do locatário. Indenização e pedido de retenção têm efeitos/fase próprios; não contornar renúncia válida chamando necessária ou acessão sem análise.

Saída:61tem seis meses apenas nas hipóteses indicadas com concordância no prazo de contestação e efeitos de custos;63tem30/15dias e exceções. Hipossuficiência não gera prazo máximo universal de seis meses. Se apto, contestação com preliminares sustentadas, impugnação específica, mérito, prova, tutela/retensão cabíveis, reconvenção apenas quando apta, pedidos e efeitos adequados; alternativas de acordo/saída condicionadas, sem perda do prazo defensivo ou promessa de permanência.

DADOS: cliente/partes/poderes e objetivo; imóvel/destinação; contrato/aditivos/garantias e datas; inicial/decisões/citações/intimações/notificações e provas integrais; pagamentos/planilha/obras/oferta e averbação conforme o caso; fase/prazos e medida pretendida.

VALIDAÇÃO FINAL: confira regime e hipótese, legitimidade/poderes e foro, documento integral e prova, marcos/prazos separados, valores/pagamentos/encargos, garantia e terceiros, pedidos e efeitos sustentados, fonte atual/temporal e anexos. Informe lacunas e próximos atos com responsável quando conhecido. Não declarar pronta para protocolo/envio com dado essencial ausente nem ato externo realizado.

## Dicas

• Obtenha inicial, decisões, citação e intimações antes de contar prazos distintos.
• Não alegue ilegitimidade só porque locador não é dono ou ausência de notificação prévia em toda cobrança.
• Purgação integral e discussão do débito têm limites próprios; não prometa que depósito do incontroverso evita despejo.
• Benfeitorias, retenção, compensação e reconvenção pedem pressupostos e fase corretos.
• Não invente retaliação presumida de seis meses ou prazo geral de seis meses para desocupar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
