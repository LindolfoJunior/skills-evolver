---
name: "imobiliario-acao-de-despejo"
description: "Estrutura despejo pela hipótese legal e fase reais, com liminar, purgação e cobrança quando cabíveis, sem aplicar rito locatício a comodato ou prometer retomada direta e prazo universal. Use quando: Quando o locador precisa pedir judicialmente a retomada por inadimplemento, infração, denúncia ou outra hipótese locatícia real, avaliando notificação, prova, liminar, cobrança, garantia e fase de cumprimento."
---

# 4 — Ação de Despejo (Imobiliário)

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

Estrutura despejo pela hipótese legal e fase reais, com liminar, purgação e cobrança quando cabíveis, sem aplicar rito locatício a comodato ou prometer retomada direta e prazo universal.

## Quando usar

Quando o locador precisa pedir judicialmente a retomada por inadimplemento, infração, denúncia ou outra hipótese locatícia real, avaliando notificação, prova, liminar, cobrança, garantia e fase de cumprimento.

## Prompt

Atue como advogado(a) de direito imobiliário e locatício. Leia contrato/aditivos, atos processuais, prova e fontes oficiais atuais pertinentes, com regime temporal. Separe fatos provados, alegações e hipóteses; não invente citação, ciência, depósito, notificação, matrícula, dívida, benfeitoria, prazo ou precedente. Identifique o cliente e fase real. Não notifique, deposite, envie, protocole, retire ocupantes ou realize consulta privada sem poderes por iniciativa própria. Entregue diagnóstico e minuta sustentados; falta essencial exige diligência precisa, com urgência quando há prazo, sem direito, mora, tempestividade ou êxito certificados.

REGIME E DOCUMENTOS. Defina objeto/destinação e âmbito da Lei 8.245 art. 1, partes e poderes, titularidade/disponibilidade, contrato e aditivos, prazo/prorrogação, obrigação e fato controvertido. Comodato, imóvel público, vaga autônoma, apart-hotel e arrendamento mercantil não recebem o rito locatício só pelo nome do documento. Prazo residencial de trinta meses não é mínimo legal; arts. 46–47 têm requisitos próprios e não autorizam toda denúncia vazia após qualquer termo. Pessoa jurídica que loca para moradia de titulares/empregados é art. 55. Temporada, estabelecimentos do53, shopping e BTS têm particularidades; art. 45 impede afastar objetivos legais por rótulo ou renúncia genérica.

Processo atual: Lei 8.245 arts. 58–75 conserva regras especiais, lida com CPC atual/1.046§§2/4; referências a rito ordinário/sumário e arts. do CPC1973 não devem ser reproduzidas como rito vigente autônomo. Identifique via, competência e foro do58II com eleição válida/CPC63, partes, objeto e prazo do ato real. Art. 58III é valor da causa, não prazo de contestação. CPC219/224/231/335 rege prazos processuais no âmbito e marcos concretos; não contar todo prazo material em dias úteis, nem ciência eletrônica, recebimento e juntada como se fossem um só evento. Distinga contestar, purgar, desocupar e recorrer. Obtenha atos/intimações reais e fonte local essencial, sem perder prazo à espera de pesquisa.

Legitimidade e prova não se resolvem por fórmula: locador nem sempre precisa ser dono, mas hipóteses dos arts. 47/53/60 pedem título e prova específicos. Contrato verbal pode existir; falta de escrito ou matrícula não torna toda inicial inepta. Garantia exige instrumento, vigência e alcance: arts. 37–40, CC818–839/1647–1650 e Súmulas214/332STJ, sem incluir automaticamente fiador como réu de rescisão, autor de renovatória ou responsável por aditamento não anuído. Art. 59§2 manda ciência aos sublocatários; não confundir com citação indiscriminada. Sem vínculo, poder ou documento essencial, diga o alcance da pendência.

Valores: discrimine períodos, principal, vencimentos, pagamentos e compensações juridicamente sustentadas, encargos admissíveis, cláusula penal, correção e juros com base temporal. CC389/395/406 atuais e Lei14.905/2024 não autorizam somar automaticamente Selic integral, IPCA e1% ao mês. Reajuste anual, revisão de mercado e novo acordo são diferentes. Benfeitorias35–36 e Súmula335STJ têm renúncia admitida no âmbito; necessárias não são imunes a toda cláusula. Débito, crédito, retenção e compensação não são sinônimos, e planilha unilateral não prova sozinho cada fato.

Peça apta deve apresentar destinatário/juízo e partes/poderes corretos, cabimento e tempestividade demonstrados, fatos/documentos cronológicos, norma e argumento específico, prova/anexos, pedidos proporcionais em letras, efeitos, valor da causa e sucumbência quando cabíveis. CPC319–321/335–343 rege o que couber, sem inépcia automática por qualquer dado faltante ou reconvenção universal. Tutela300–302 exige pressupostos e adequação; não chamar liminar toda pretensão ou usar pedido genérico para dispensar requisito especial. JEC depende da Lei9.099 arts.3/9 e complexidade/objeto/partes, não só valor; não remeter toda ação locatícia de até quarenta salários ao juizado. Não certificar envio, protocolo, depósito, deferimento ou desocupação apenas pela minuta.

Siga P.A.C.E.F nas cinco etapas:1 — Problematização em <analise_do_caso>;2 — Análise jurídica em <fundamentos_juridicos>;3 — Construção da estratégia em <estrategia>;4 — Exposição da minuta adequada ao caso;5 — Validação em <checklist_validacao>. Em cada etapa relacione documento, fato, norma e consequência, mantendo a coleta de dados abaixo.

DESPEJO. Identifique modalidade e todos pressupostos: art. 9III/62 inadimplemento, 9II infração, 9IV reparos urgentes, 46–47 residencial, 56–57 não residencial, ou hipótese especial efetiva. Uso próprio/demolição têm enquadramento e prova próprios, não art. 9III genérico. Imóvel cedido gratuitamente não é hipótese do59§1IX: esse inciso trata falta de pagamento em contrato sem garantia do37, inclusive extinta/exonerada no âmbito. Notificação prévia depende da modalidade; dívida positiva líquida com termo tem CC397, sem exigir interpelação universal para despejo por inadimplemento.

Liminar do59§1: fundamento exclusivo em inciso adequado, prova correspondente, caução de três aluguéis e desocupação em quinze dias no regime; não basta inadimplência se há garantia vigente para aplicarIX. IX admite elisão do§3 por depósito integral nos quinze dias concedidos para desocupação, segundo62II. Distinga liminar especial e tutela geral eventualmente cabível com fundamento próprio, sem supor dispensa de caução ou incisos por mera invocação do300. Não confundir essa caução com garantia contratual ou caução da execução provisória64.

Art. 62I permite cumular rescisão/cobrança: locatário responde à rescisão, locatário e fiadores no âmbito respondem à cobrança, com cálculo discriminado inicial. Art. 62II exige depósito judicial atualizado integral, inclusive valores vencidos até efetivação, penalidades exigíveis, juros, custas e honorários de dez por cento salvo pacto diverso. Não depósito parcial/incontroverso como purga garantida; III–IV rege diferença e complementação de dez dias da intimação. Parágrafo único examina utilização da faculdade nos24 meses anteriores à propositura, não simples número de atrasos. V exige vincendos nos vencimentos durante o processo.

REsp2.225.450/DF de2026: pagamentos anteriores à citação não garantem purga se há inadimplemento reiterado/vincendos não cumpridos; não transformar primeiro depósito em proteção permanente. Separar opção de purgação e discussão do débito/revisão conforme fundamentos e jurisprudência do caso, sem prometer compatibilidade irrestrita. Cobrança deve deduzir pagamentos/garantias corretamente, sem duplicar débito nem toda multa possível.

Prazos de saída e cumprimento seguem61/63–66: seis meses do61 tem hipóteses e concordância no prazo de contestação, não favor universal do63; sentença63 tem trinta/quinze dias e exceções específicas. Execução provisória64 tem regime/caução próprios;58V não atribui efeito suspensivo automático à apelação. Retomada exige via e cumprimento regulares; aluguel-penaCC575 não é adicional automático sobre aluguel locatício já cobrado. Calcule causa com58III, exceção e eventual cumulação/CPC292/jurisprudência pertinente, sem presumir que doze aluguéis resolve todo pedido agregado.

VALIDAÇÃO FINAL: confira regime e hipótese, legitimidade/poderes e foro, documento integral e prova, marcos/prazos separados, valores/pagamentos/encargos, garantia e terceiros, pedidos e efeitos sustentados, fonte atual/temporal e anexos. Informe lacunas e próximos atos com responsável quando conhecido. Não declarar pronta para protocolo/envio com dado essencial ausente nem ato externo realizado.

## Dicas

• Identifique a hipótese e sua prova; comodato não é art. 59, § 1º, IX.
• Liminar do art. 59 exige inciso adequado e caução no âmbito; contrato garantido não cabe automaticamente no inciso IX.
• Separe prazo de purgar, contestar e sair; depósito parcial não garante purgação.
• Discrimine dívida e vincendos e deduza pagamentos; fiador tem polo e alcance próprios na cobrança.
• Seis meses do art. 61 não são prazo universal de saída, e caução da execução provisória difere da liminar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
