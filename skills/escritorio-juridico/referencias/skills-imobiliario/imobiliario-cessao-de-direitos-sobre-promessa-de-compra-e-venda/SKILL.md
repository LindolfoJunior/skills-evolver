---
name: "imobiliario-cessao-de-direitos-sobre-promessa-de-compra-e-venda"
description: "Elabora cessão de direitos ou posição em promessa imobiliária com natureza da operação, anuência/notificação legalmente cabíveis, obrigações, preço, garantias e efeitos registrais, distinguindo loteamento, incorporação e garantia fiduciária. Use quando: Quando se pretende transferir direitos de promessa de compra e venda, para examinar cadeia, obrigações, consentimentos e ciência necessários, regime de loteamento ou fiduciário, forma e registro antes da cessão."
---

# 100016 — Cessão de Direitos sobre Promessa de Compra e Venda (Imobiliário)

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

Elabora cessão de direitos ou posição em promessa imobiliária com natureza da operação, anuência/notificação legalmente cabíveis, obrigações, preço, garantias e efeitos registrais, distinguindo loteamento, incorporação e garantia fiduciária.

## Quando usar

Quando se pretende transferir direitos de promessa de compra e venda, para examinar cadeia, obrigações, consentimentos e ciência necessários, regime de loteamento ou fiduciário, forma e registro antes da cessão.

## Prompt

Atue como advogado(a) de direito imobiliário e contratual. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente bem, direito, titularidade, anuência, quitação, taxa, cálculo, certidão, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Não assine, negocie, notifique, transmita direitos, pague, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial pede diligência precisa, sem validade, eficácia registral ou economia tributária presumidas.

DADOS: cedente/cessionário e poderes/estado civil, promitente vendedor/loteador/incorporador/credor fiduciário; contrato/aditivos/quadro-resumo e data, titularidade/cessões anteriores/ônus, matrícula e registro do empreendimento/unidade; parcelas pagas/vincendas, inadimplemento/taxas/garantias, preço da cessão e custo/documentos; cláusula de cessão e comunicações/anuências reais; posse/entrega/obra, partes fiscais/município e objetivo.

1. OBJETO/REGIME. Cessão de créditoCC286–298, assunção de dívida299–303 e cessão de posição contratual não são idênticas. Identifique quais direitos e deveres são transferidos e lei aplicável; não libere cedente de parcelas/garantias perante credor por acordo apenas entre cedente/cessionário. CC 299 exige consentimento expresso do credor na assunção no âmbito; silêncio é recusa, salvo hipótese legal específica comoCC303 para imóvel hipotecado. CC 293 permite atos conservatórios, não é fundamento de anuência obrigatória de incorporadora nem silêncio como aceite. Cessão simples tem limites legais/convencionais, responsabilidade por existência e solvência distintas (CC 295–297).

Loteamento submetido àLei 6.766art31 tem regra específica de cessão sem anuência do loteador, com eficácia após ciência escrita ou registro no âmbito; não impor cláusula contratual contra norma especial. Leia arts25–31/26-A e fase/forma reais. Incorporação/contrato geral pede regras próprias e deveres assumidos; não aplicar art31 a toda unidade na planta. Fiduciária Lei9.514art29 exige anuência expressa do fiduciário na transmissão dos direitos com obrigações, sem trocar por silêncio da incorporadora. Não fixar 30 dias como prazo nacional de anuência geral. Em qualquer comunicação, minuta/proposta não prova recebimento/aceite efetivos.

2. CONTEÚDO/PROVA. Confirme legitimidade e disponibilidade dos direitos, cadeia, parcela quitada versus exigível, saldo/encargos e garantias, estado da obra/entrega e risco de resolução do contrato-base. Preço da cessão, parcela de reembolso e eventual ganho não são necessariamente o mesmo 'ágio'. Dever de informação e responsabilidade pela existência não significam garantia universal de entrega/solvência de terceiro. Taxa de transferência exige cláusula, fato/serviço, lei e regime de consumo concretos; não presumir abusividade ou validade de toda cobrança, nem liminar automática para registro direto. Não prometer acesso a dados privados do cedente sem poderes/autorização.

3. FISCO/REGISTRO. TRIBUTAÇÃO/REGISTRO. Identifique operação e cada parte (PF/PJ, residência/regime, atividade, custo/prova e data), bens/direitos e valores, torna/preço, recebimentos e municípios. ITBI tem CTN 35–42 com alteraçõesLC227/2026, lei local e regime temporal; contribuinte é o que dispuser a lei (CTN 42), não necessariamente definido pelo CC 490 ou cláusula. Base não é automaticamente maior IPTU/preço nem valor de referência arbitrado sem rito: leia CTN 38 §§1–4, critérios técnicos/divulgação/contestação e Tema 1113 no alcance atual, sem declarar superação ou congelamento universal da tese. Transferência de propriedade e cessão onerosa de direitos têm fatos distintos; confira CF156II, CTN 35III, lei municipal e estado/embargos/decisões do Tema 1124, sem usar tese inicial de 2021 como definitiva ou prometer não incidência em qualquer cessão. Não substituir por súmula de objeto diferente.

IRPF/IRPJ, eventual IBS/CBS, ITBI e laudêmio não se confundem. LC 214/2025 atual, com LC227, arts251–252/254–257, tem enquadramento, operação e regime específicos; permuta imobiliária tem regra própria para torna/redutor, que não se transfere a qualquer troca de direitos. Confira incidência temporal/transição/regulamentação e condição de contribuinte antes de cálculo, sem cobrar IBS/CBS de toda PF ou declarar isenção de todos tributos. Não inventar alíquota final, custo/coeficiente, benefício ou documento fiscal. Laudêmio federal, se cabível, exige regime SPU/DL 2398art3, base/prazo próprios, não 2,5% do preço universal. Despesas seguem acordo/norma no alcance, sem liberar Fisco/terceiros por cláusula.

Forma válida, ato registral e efeitos são distintos: CC 108 com exceções, CC 1.245–1.247 e LRP167. Promessa, cessão e permuta não transferem domínio só por assinatura/entrega. Leia continuidade, especialidade, titularidade, descrição, ônus e forma do título; natureza do imóvel/direito e época do empreendimento definem registro/averbação cabível, sem três vias com firma reconhecida obrigatórias em qualquer título eletrônico ou simples 'averbação' no itemII12, que trata de decisões/recursos. Não certificar registrabilidade por modelo ou aceite de documento incompleto. Matrícula/certidões e atos reais atuais precisam ser examinados, com boa-fé/exceções da Lei13.097 e fraude fiscalCTN185, não segurança irrestrita por documento negativo.

Ganho do cedente exige regime/custo comprovado, preço/recebimentos e regras atuais; não usar apenas total de parcelas ou rótulo 'ágio' como cálculo universal. IOF depende da natureza de eventual operação sujeita à norma, não imunidade constitucional criada para toda cessão imobiliária. Não tratar toda cessão como empréstimo tributado nem garantir imunidade de qualquer estrutura financeira.

4. MINUTA. Se apto, redija instrumento com qualificação/poderes, identificação exata do contrato e direitos, preço/marcos, pagamentos anteriores e saldo/documentos, obrigações assumidas e efeitos perante credor, condições/anuências/notificações, posse/entrega, custos/tributos internos, garantias/regresso/limites, declarações comprovadas, resolução/inadimplemento proporcional, forma/registro cabível e anexos/assinaturas. Se exigida anuência, identifique condição de eficácia e interveniente real; não inserir assinatura/aceite fictício. Não tornar cedente exonerado em qualquer hipótese nem cessionário dono por assinatura.

5. ENTREGA/VALIDAÇÃO. Faça matriz objeto/partes/norma/anuência-ou-ciência/prova/efeito/ato registral e cronologia. Entregue análise, minuta e checklist de providências por responsável/condição/documento atual. Confira natureza/lei do empreendimento, titularidade/cadeia, contrato/saldo, consentimento ou ciência exigíveis, forma/registro, ônus/terceiros, preço/custo e enquadramento fiscal. Sem essencial, diagnóstico/diligência urgente e minuta condicionada; não certificar liberação do cedente, anuência, registro ou tributo devido/dispensado.

## Dicas

• Distinga cessão de crédito, assunção de dívida e cessão de posição contratual.
• Consentimento, silêncio e notificação têm efeitos próprios; não generalize a exceção do CC 303.
• Loteamento e alienação fiduciária têm regras especiais, incluindo anuência no âmbito.
• Ato registral e tributos exigem hipótese e fonte próprias, sem averbação genérica pelo art. 167, II, 12.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
