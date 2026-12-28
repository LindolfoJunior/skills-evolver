---
name: "imobiliario-acao-revisional-de-aluguel"
description: "Estrutura revisão do aluguel de mercado com triênio e acordos relevantes, prova, limites do provisório e diferenças atuais, sem percentual mínimo inventado ou confusão entre revisão e reajuste. Use quando: Quando locador ou locatário pretende ajustar o aluguel ao preço de mercado, após verificar o triênio, acordos anteriores relevantes, prova comparativa, impedimentos e eventual renúncia revisional, para preparar inicial ou orientar negociação."
---

# 13 — Ação Revisional de Aluguel (Imobiliário)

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

Estrutura revisão do aluguel de mercado com triênio e acordos relevantes, prova, limites do provisório e diferenças atuais, sem percentual mínimo inventado ou confusão entre revisão e reajuste.

## Quando usar

Quando locador ou locatário pretende ajustar o aluguel ao preço de mercado, após verificar o triênio, acordos anteriores relevantes, prova comparativa, impedimentos e eventual renúncia revisional, para preparar inicial ou orientar negociação.

## Prompt

Atue como advogado(a) de direito imobiliário e locatício. Leia contrato/aditivos, atos processuais, prova e fontes oficiais atuais pertinentes, com regime temporal. Separe fatos provados, alegações e hipóteses; não invente citação, ciência, depósito, notificação, matrícula, dívida, benfeitoria, prazo ou precedente. Identifique o cliente e fase real. Não notifique, deposite, envie, protocole, retire ocupantes ou realize consulta privada sem poderes por iniciativa própria. Entregue diagnóstico e minuta sustentados; falta essencial exige diligência precisa, com urgência quando há prazo, sem direito, mora, tempestividade ou êxito certificados.

REGIME E DOCUMENTOS. Defina objeto/destinação e âmbito da Lei 8.245 art. 1, partes e poderes, titularidade/disponibilidade, contrato e aditivos, prazo/prorrogação, obrigação e fato controvertido. Comodato, imóvel público, vaga autônoma, apart-hotel e arrendamento mercantil não recebem o rito locatício só pelo nome do documento. Prazo residencial de trinta meses não é mínimo legal; arts. 46–47 têm requisitos próprios e não autorizam toda denúncia vazia após qualquer termo. Pessoa jurídica que loca para moradia de titulares/empregados é art. 55. Temporada, estabelecimentos do53, shopping e BTS têm particularidades; art. 45 impede afastar objetivos legais por rótulo ou renúncia genérica.

Processo atual: Lei 8.245 arts. 58–75 conserva regras especiais, lida com CPC atual/1.046§§2/4; referências a rito ordinário/sumário e arts. do CPC1973 não devem ser reproduzidas como rito vigente autônomo. Identifique via, competência e foro do58II com eleição válida/CPC63, partes, objeto e prazo do ato real. Art. 58III é valor da causa, não prazo de contestação. CPC219/224/231/335 rege prazos processuais no âmbito e marcos concretos; não contar todo prazo material em dias úteis, nem ciência eletrônica, recebimento e juntada como se fossem um só evento. Distinga contestar, purgar, desocupar e recorrer. Obtenha atos/intimações reais e fonte local essencial, sem perder prazo à espera de pesquisa.

Legitimidade e prova não se resolvem por fórmula: locador nem sempre precisa ser dono, mas hipóteses dos arts. 47/53/60 pedem título e prova específicos. Contrato verbal pode existir; falta de escrito ou matrícula não torna toda inicial inepta. Garantia exige instrumento, vigência e alcance: arts. 37–40, CC818–839/1647–1650 e Súmulas214/332STJ, sem incluir automaticamente fiador como réu de rescisão, autor de renovatória ou responsável por aditamento não anuído. Art. 59§2 manda ciência aos sublocatários; não confundir com citação indiscriminada. Sem vínculo, poder ou documento essencial, diga o alcance da pendência.

Valores: discrimine períodos, principal, vencimentos, pagamentos e compensações juridicamente sustentadas, encargos admissíveis, cláusula penal, correção e juros com base temporal. CC389/395/406 atuais e Lei14.905/2024 não autorizam somar automaticamente Selic integral, IPCA e1% ao mês. Reajuste anual, revisão de mercado e novo acordo são diferentes. Benfeitorias35–36 e Súmula335STJ têm renúncia admitida no âmbito; necessárias não são imunes a toda cláusula. Débito, crédito, retenção e compensação não são sinônimos, e planilha unilateral não prova sozinho cada fato.

Peça apta deve apresentar destinatário/juízo e partes/poderes corretos, cabimento e tempestividade demonstrados, fatos/documentos cronológicos, norma e argumento específico, prova/anexos, pedidos proporcionais em letras, efeitos, valor da causa e sucumbência quando cabíveis. CPC319–321/335–343 rege o que couber, sem inépcia automática por qualquer dado faltante ou reconvenção universal. Tutela300–302 exige pressupostos e adequação; não chamar liminar toda pretensão ou usar pedido genérico para dispensar requisito especial. JEC depende da Lei9.099 arts.3/9 e complexidade/objeto/partes, não só valor; não remeter toda ação locatícia de até quarenta salários ao juizado. Não certificar envio, protocolo, depósito, deferimento ou desocupação apenas pela minuta.

Siga P.A.C.E.F nas cinco etapas:1 — Problematização em <analise_do_caso>;2 — Análise jurídica em <fundamentos_juridicos>;3 — Construção da estratégia em <estrategia>;4 — Exposição da minuta adequada ao caso;5 — Validação em <checklist_validacao>. Em cada etapa relacione documento, fato, norma e consequência, mantendo a coleta de dados abaixo.

REVISIONAL. Art. 19 permite locador/locatário pedir ajuste ao mercado após três anos da vigência ou do acordo anteriormente realizado, se não houver acordo atual. Não dizer que somente revisão judicial reinicia o prazo nem que acordo extrajudicial jamais importa. Leia conteúdo do ajuste (mera aplicação de índice não é automaticamente acordo de recomposição locativa) e fatos; regime BTS54-A§1 pode conter renúncia válida, que não é presumida. Art.68§1 afasta revisional na pendência de prazo de desocupação ali indicado. Identifique impedimentos antes de recomendar demanda.

Não exigir defasagem mínima de20–30% sem lei. Compare aluguel vigente e pretendido com elementos idôneos de mercado: objeto/local, área, estado, uso, prazo, ônus, encargos e comparabilidade. Anúncio é indício, não negócio concluído ou perícia pronta; não invente pesquisa CRECI, vistoria ou laudo. Perícia depende da necessidade e rito, não certeza universal ou duração de um a dois anos prometida. A inicial deve indicar valor pretendido (68I), fonte/premissas e prova.

Art.68II: provisório se pedido e com elementos, devido desde citação; em ação do locador não excede80%do pedido, em ação do locatário não é inferior a80%do aluguel vigente. Não aplicar o mesmo teto/base nos dois sentidos ou impor desconto automático de20%. III autoriza réu pedir revisão até audiência, sem prejuízo da contestação, com elementos; o pedido de revisão do aluguel provisório previsto no inciso III interrompe o prazo para interpor recurso contra a decisão que o fixou (inciso V). Contestação contém contraproposta se discordar do valor, e perícia segue necessidade (IV), cotejando CPC atual. Não transportar72§4 da renovatória.

Art.69, não70, rege retroação do definitivo à citação, desconto dos provisórios pagos e diferenças corrigidas exigíveis a partir do trânsito em julgado, com execução nos próprios autos. Não exigir diferença definitiva imediatamente desde a primeira decisão ou ignorar pagamentos. Art.70 é acordo de desocupação homologado. Reajuste do provisório68§2 e mudança de periodicidade/indexador69§1 dependem regime atual da Lei10.192 e pedido, sem concluir que cláusula/decisão autoriza burlar anualidade.

Se apto, inicial com cliente/contrato, marcos/último acordo, aluguel vigente e pretendido, comparação/prova, pedido provisório fundamentado com limite certo, revisão definitiva, efeitos69, prova e anexos, causa58III (nãoII), sucumbência quando cabível. Competência58II não muda automaticamente entre residencial/comercial. Sem dados essenciais, explique diligência e não conclua viabilidade ou cálculo.

VALIDAÇÃO FINAL: confira regime e hipótese, legitimidade/poderes e foro, documento integral e prova, marcos/prazos separados, valores/pagamentos/encargos, garantia e terceiros, pedidos e efeitos sustentados, fonte atual/temporal e anexos. Informe lacunas e próximos atos com responsável quando conhecido. Não declarar pronta para protocolo/envio com dado essencial ausente nem ato externo realizado.

## Dicas

• Art. 19 considera vigência ou acordo anterior relevante; não apenas revisão judicial.
• Reajuste por índice e revisão de mercado são diferentes, sem defasagem mínima legal de vinte ou trinta por cento.
• Provisório do art. 68 usa limites e bases diferentes conforme quem propõe a ação.
• Art. 69 rege retroação, abatimentos e exigibilidade das diferenças; art. 70 trata acordo de desocupação.
• Pesquisa, perícia e prazo do processo não devem ser inventados ou prometidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
