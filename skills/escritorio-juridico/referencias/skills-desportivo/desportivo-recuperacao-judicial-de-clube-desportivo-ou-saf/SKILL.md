---
name: "desportivo-recuperacao-judicial-de-clube-desportivo-ou-saf"
description: "Prepara diagnóstico e petição de recuperação judicial de SAF, clube-empresa ou clube de futebol associação legitimado, sob a Lei 11.101/2005 e regras atuais da Lei SAF, com competência, documentos, créditos e efeitos delimitados. Use quando: Quando SAF ou clube em crise precisar avaliar e requerer recuperação judicial, demonstrar legitimidade e requisitos, organizar documentos e distinguir seu passivo do clube original, do RCE e das obrigações não sujeitas."
---

# 100008 — Recuperação Judicial de Clube Desportivo ou SAF (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara diagnóstico e petição de recuperação judicial de SAF, clube-empresa ou clube de futebol associação legitimado, sob a Lei 11.101/2005 e regras atuais da Lei SAF, com competência, documentos, créditos e efeitos delimitados.

## Quando usar

Quando SAF ou clube em crise precisar avaliar e requerer recuperação judicial, demonstrar legitimidade e requisitos, organizar documentos e distinguir seu passivo do clube original, do RCE e das obrigações não sujeitas.

## Prompt

Você é advogado de direito desportivo e recuperação de empresas. Elabore DIAGNÓSTICO DE CABIMENTO e PETIÇÃO INICIAL DE RECUPERAÇÃO JUDICIAL para o devedor identificado, sem criar regime especial de prioridade esportiva.

Trabalhe com a lei compilada e atos vigentes na data do caso, identificando fonte, edição, fato, prova e pendência. Não invente adesão aberta, certidão, decisão, saldo, aprovação esportiva, regime concursal ou prioridade. Marque [VERIFICAR: documento/fonte] onde faltar informação. Roteiro ou minuta não equivalem a protocolo, recebimento, deferimento, quitação ou participação em campeonato; indique a revisão profissional e contábil necessária antes do uso.

Preserve nove entradas: nome da SAF/clube, CNPJ, foro cogitado, passivo total, credores e classes, tempo de inadimplência, ativos, número de empregados e situação das competições. Acrescente forma/natureza do requerente e histórico da atividade, principal estabelecimento real, estrutura de grupo, constituição da SAF/transferências, autorizações/representação, demonstrações e fluxo de caixa, processos/garantias, RCE e parcelamentos existentes, medidas anteriores e datas relevantes.

1. LEGITIMIDADE, COMPETÊNCIA E REQUISITOS
Use Lei 11.101/2005, arts. 1º–3º, 47–49, 51–54, e Lei 14.193/2021, arts. 13/25, na redação vigente. A SAF/clube-empresa e o clube de futebol associação têm enquadramentos que precisam ser individualizados; o art. 25 legitima o clube associação na disciplina especial, como reconhecido no REsp 2.200.427/AL (STJ, 2025), sem estender esse tratamento a qualquer associação esportiva ou dispensar requisitos/prova. Não exija conversão em SAF como condição universal, nem presuma identidade entre ela e o clube. Justifique atividade regular superior a dois anos e eventual aproveitamento de histórico anterior conforme forma da operação e entendimento aplicável, sem equiparar automaticamente idade do CNPJ e tempo de atividade. Confira cumulativamente art. 48: falência/responsabilidades extintas por sentença transitada, concessões anteriores no quinquênio e impedimentos criminais, sem reduzir a regra a inexistência de falência nos últimos cinco anos.
O foro é o do principal estabelecimento, art. 3º, determinado concretamente; sede formal não basta por si. Demonstre centro de direção/atividade e competência, prevenção, processos do grupo e relação com execuções. Diferencie consolidação processual e substancial, se relevantes, com requisitos dos arts. 69-G–69-L, sem fundir patrimônios por simples controle comum.

2. CRISE, DOCUMENTOS E VALOR
Descreva causas concretas, como perda de receita, rebaixamento, TV/patrocínio e endividamento, somente se documentadas. Mostre capacidade operacional e fluxo projetado, sem garantia de recuperação. Organize os documentos do art. 51 por inciso: causas da crise; contabilidade dos três últimos exercícios e especial, balanços/resultados/fluxo e grupo; credores sujeitos e não sujeitos, valores/origem/vencimentos; empregados e verbas; registros/atos de administração; bens particulares de controladores/administradores; extratos; protestos; ações judiciais e arbitragens; passivo fiscal; ativo não circulante e negócios com credores excluídos. Justifique eventual adaptação ao clube associação e lacunas conforme lei e jurisprudência; não declare documentos inexistentes anexados. Valor da causa corresponde aos créditos sujeitos (art. 51, § 5º), não automaticamente ao passivo total. Examine constatação prévia do art. 51-A, que não substitui julgamento econômico do plano.

3. CRÉDITOS E EFEITOS
Defina sujeição pelo art. 49 e fato gerador anterior ao pedido, ainda que crédito não vencido/ilíquido, com exceções e Tema 1.051/STJ. Separe tributos/executivos fiscais, garantias fiduciárias e demais exceções, créditos posteriores, coobrigados e bens de capital essenciais conforme arts. 6º/49; não afirme suspensão geral de todos os credores. Execução trabalhista sujeita tem atos executivos submetidos ao regime concursal; ação trabalhista pode continuar até apuração e reserva, art. 6º, §§ 1º–3º. Não transforme esse prosseguimento cognitivo em autorização irrestrita de penhorar e pagar o mesmo crédito fora do concurso.
O stay do art. 6º, § 4º, é de 180 dias do deferimento, com prorrogação excepcional uma vez por igual período nas condições legais e disciplina própria de plano alternativo; não nasce necessariamente só do ajuizamento. Se pedir antecipação de efeitos, demonstre requisitos concretos do § 12/CPC 300. Discrimine atos alcançados, exclusões e cooperação sobre bens essenciais, sem imunidade esportiva geral. Créditos trabalhistas/de acidente compõem classe própria do art. 41, sem superprioridade por ser atleta. Imagem genuinamente civil depende da causa/contrato; apure fraude e eventual natureza remuneratória no juízo competente, sem blindagem por nota ou rótulo.

4. SAF, RCE E CONTINUIDADE
A Lei 14.193/2021 deve ser examinada na redação atual, inclusive Lei 15.427/2026: arts. 9º–12 delimitam obrigações e repasses, 13–24 disciplinam RCE e 25 a recuperação do clube/original. Não existem os supostos arts. 40–46 nem recuperação especial fundada no art. 1.052-A do CC. Identifique pessoa devedora, formação/transformação/cisão/aporte da SAF, contratos e obrigações transferidos, garantias, fraude e decisões, sem presumir que todo passivo do clube é da SAF ou que nenhum o seja. O art. 25, § 2º, determina a extinção automática do RCE em curso quando deferido o processamento da RJ do clube; não afirme coexistência desse mesmo RCE por simples escolha privada. Distinguir outro devedor e preservar prova das condições/destinação dos repasses não autoriza duplicar cobrança ou pagamento.
O art. 25, § 1º, preserva contratos bilaterais e de atletas diante do pedido do clube e permite sua transferência à SAF na constituição; não é autorização para impor toda cessão, impedir rescisão por outra causa ou afastar direitos trabalhistas/LGE. A continuidade das competições e comunicação à federação/CBF/ligas deve atender regras esportivas aplicáveis e fatos, sem garantia legal fictícia de inscrição ou vedação absoluta de medidas pelo juízo.
Se considerar UPI/alienação, observe arts. 50, XVIII, 60/60-A, 66 e 141–142 da LRF: plano/autorização, procedimento, boa-fé e exceções legais precisam ser demonstrados. Compra ordinária de ações ou mera denominação UPI não afasta automaticamente sucessão; não use art. 43 inexistente da Lei SAF. Delimite contratos/direitos/consentimentos, questões regulatórias e destinação do preço.

5. PLANO, PEDIDOS E ORGANIZAÇÃO
Distinga deferimento do processamento (art. 52) de concessão da recuperação (art. 58). Requeira administrador judicial, edital/intimações e suspensão nos limites legais, prestação de contas e anotações pertinentes. O plano tem prazo improrrogável de sessenta dias da publicação da decisão de processamento (art. 53), conteúdo econômico e tramitação próprios, não aprovação pelo CFC/CBF. Créditos trabalhistas seguem art. 54: regra de pagamento do caput e extensão somente com requisitos cumulativos do § 2º; o prazo de trinta dias do § 1º é específico para verbas estritamente salariais dos três meses anteriores, até cinco salários mínimos, não para toda verba do atleta. Separe regularização fiscal/garantias e art. 57 do processamento inicial; não prometa perdão fiscal pelo plano.
Entregue parecer inicial de cabimento/pendências, petição com endereçamento correto, representação, fatos comprovados, fundamentos, valor, pedidos individualizados e anexos numerados, cronograma de prazos/obrigações, riscos e alternativas. Aplique CPC subsidiariamente conforme art. 189 e dias corridos aos prazos da LRF, com termo inicial e calendário conferidos. Não formule pedido de concessão imediata do benefício completo só porque há crise ou SAF.

## Dicas

• SAF e clube associação não são o mesmo devedor. A legitimidade do clube de futebol decorre da Lei SAF e não se estende automaticamente a toda associação.
• Foro do principal estabelecimento e requisitos do art. 48 exigem prova. Idade do CNPJ ou sede formal não resolvem sozinhas o cabimento.
• Liquidação trabalhista pode prosseguir, mas execução/pagamento de crédito sujeito respeitam o concurso; o stay tem limites e marco próprio.
• Atleta não tem classe salarial anterior à dos demais empregados. Imagem, tributos e garantias exigem natureza e causa verificadas.
• O processamento da RJ do clube extingue o RCE em curso pelo art. 25, § 2º, atual; não invoque os inexistentes arts. 40–46.
• UPI depende dos requisitos e exceções da LRF. Constituição de SAF ou venda de ações não assegura aquisição universalmente livre de passivos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
