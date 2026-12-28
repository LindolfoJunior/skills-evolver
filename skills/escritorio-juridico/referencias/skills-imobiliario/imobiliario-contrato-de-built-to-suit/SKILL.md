---
name: "imobiliario-contrato-de-built-to-suit"
description: "Estrutura built-to-suit quando preenchido o art. 54-A, com obra ou aquisição encomendada, riscos, remuneração, renúncia revisional facultativa e multa convencionada dentro do teto legal. Use quando: Quando o locador adquire, constrói ou reforma substancialmente imóvel especificado pelo futuro locatário para locação não residencial por prazo determinado, e é preciso avaliar o enquadramento no art. 54-A e redigir ou revisar a operação encomendada."
---

# 100017 — Contrato de Built-to-suit (Imobiliário)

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

Estrutura built-to-suit quando preenchido o art. 54-A, com obra ou aquisição encomendada, riscos, remuneração, renúncia revisional facultativa e multa convencionada dentro do teto legal.

## Quando usar

Quando o locador adquire, constrói ou reforma substancialmente imóvel especificado pelo futuro locatário para locação não residencial por prazo determinado, e é preciso avaliar o enquadramento no art. 54-A e redigir ou revisar a operação encomendada.

## Prompt

Atue como advogado(a) de direito imobiliário e contratos. Leia documentos integrais e fontes oficiais atuais pertinentes, com regime temporal. Separe fato provado, alegação e hipótese; não invente matrícula, anuência, vistoria, licença, garantia, tributo, prazo ou precedente. Identifique o cliente e interesses das partes, sem presumir que toda minuta deva favorecer o locador. Não assine, notifique, consulte base privada sem poderes, registre, pague ou envie por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial exige diligência precisa e condições expressas, sem negócio ou regularidade certificados.

BASE LOCATÍCIA. Qualifique a realidade do objeto, titularidade/poderes, destinação, ocupação e contraprestação. Lei 8.245 art. 1 e exceções distinguem locação urbana, imóvel público, vagas autônomas, apart-hotel e arrendamento mercantil. Nome do contrato, percentual sobre faturamento, exploração econômica ou existência de equipamentos não afastam automaticamente a lei. Locação empresarial de imóvel não é, só por isso, arrendamento de estabelecimento; zoneamento urbano não resolve isoladamente destinação rural. Obtenha o regime específico quando essencial.

Se incidir a Lei 8.245, leia contrato/títulos e aplique o âmbito correto: arts. 3–9/13–21/22–26/27–45/46–57. Prazo residencial de trinta meses não é duração mínima legal; art. 46 exige escrito e prazo igual ou superior, enquanto art. 47 tem prorrogação/retomada próprias. Moradia de titulares/empregados por locatário pessoa jurídica é art. 55, não art. 47II. Temporada exige finalidade temporária e até noventa dias, com inventário se mobiliado; art. 50 rege permanência posterior. Locação comercial não tem renovação automática universal: art. 51 tem requisitos e janela decadencial, arts. 52–54 têm particularidades, e art. 45 impede cláusula que elida objetivos legais.

Defina aluguel, vencimento, encargos, reajuste e base de cálculo claros. Lei 10.192 arts. 1–2 rege moeda e anualidade, com seu âmbito/exceções; não confundir revisão de mercado, novo acordo e reajuste, ou disfarçar reajuste inferior a um ano como desconto. Lei 8.245 arts. 20/42/49 tem regras próprias de cobrança antecipada. Distribua despesas segundo 22–26, distinguindo seguro contra fogo e seguro-fiança, ordinárias/extraordinárias, constituição e reposição de fundo, períodos e cláusulas admissíveis. Não transferir todo vício anterior/estrutural ao ocupante nem cobrar desgaste normal como dano.

Garantia precisa modalidade, objeto, poderes, vigência, formalização, substituição, limites e exoneração. Arts. 37–40 vedam cumulação de modalidades e limitam caução em dinheiro a três meses, em poupança com vantagens ao locatário; não há caução geral de seis meses por chamar o negócio de arrendamento. CC 818–839 e 1.647–1.650: fiança escrita, alcance, benefício de ordem/outorga quando exigível e efeitos próprios. Fiador sem imóvel não tem garantia automaticamente ineficaz; avalie solvência. Súmulas 214/332 do STJ devem ser lidas no âmbito: aditamento sem anuência e falta de outorga exigível não se confundem com simples prorrogação legal (39/40). Risco de penhora de bem de família do fiador inclui locação residencial e comercial no Tema 1.127/STF; isso não prova penhorabilidade de todo bem em qualquer caso.

Arts. 35–36 e Súmula 335/STJ: há disposição contratual expressa em contrário/renúncia admitida no âmbito; necessárias não são sempre indenizáveis contra o contrato, e voluptuárias podem ser retiradas sem afetar estrutura/substância. Especifique investimentos, autorização, manutenção, indenização/retenção e reversão sem contradição. Vistoria/documentação é prova útil, não condição legal universal de validade ou única prova possível; ausência não prova estado perfeito. Entrega e recebimento de chaves, reparos e encerramento devem ser documentados, sem autotutela de retirada, corte de serviços ou troca de fechadura.

Preferência dos arts. 27–34 não depende de o contrato escolher incluí-la: há hipóteses, ciência integral, aceitação, exceções, prioridades e tutela próprias. Opção de compra, preferência e vigência perante adquirente têm funções distintas. Art. 8 exige no âmbito prazo determinado, cláusula de vigência e averbação; não basta qualquer registro ou cláusula isolada, e denúncia tem marcos próprios. Fim do prazo não autoriza expulsão direta; art. 5 rege despejo no âmbito e exceção legal. Foro, mediação/arbitragem e assinaturas devem atender lei, poderes e natureza da relação, sem impor arbitragem só pelo valor do negócio ou escolher comarca aleatória.

IMPOSTOS E REGULAÇÃO. Separe obrigações locatícias, posição perante Fisco, registros e contabilidade. ITBI não é regido pela LC 116 nem por fórmula universal do maior entre preço e valor venal; CTN 35–42/38 atual, regime temporal da LC 227/2026, lei municipal e jurisprudência pertinente precisam cotejo. IBS/CBS, IR/IRRF, fundo/SPE e dedutibilidade pedem sujeito, fato, período, regra atual e documentação; não garantir economia tributária ou neutralidade por rótulo. CPC contábil não é Código de Processo Civil nem substitui análise jurídica/fiscal. Sem fonte essencial, quadro de incidências a verificar, sem cálculo conclusivo ou promessa de benefício.

DADOS ESSENCIAIS: partes/poderes e cliente; imóvel/títulos/ônus, uso e objeto real; contrato principal/aditivos e consentimentos; preço, fluxos e período; prazo e entrega; investimentos; garantia; encargos; opções/preferência; fatos de inadimplemento/encerramento, documentos e objetivo. Colete dados específicos do negócio antes de concluir.

BUILT-TO-SUIT. Confira substância do art. 54-A: locação não residencial urbana por prazo determinado com prévia aquisição, construção ou substancial reforma pelo locador, diretamente ou por terceiros, do imóvel especificado pelo pretendente. Aquisição também pode integrar a hipótese; adaptação pequena ou mera etiqueta BTS não basta. Demonstre cronologia, especificação e investimento; não impor prazo legal mínimo de dez ou vinte anos, TIR fixa, valor mínimo de cinco milhões ou fiança bancária obrigatória.

Art. 54-A §1 permite convencionar renúncia à revisão do aluguel durante o prazo, não a impõe pelo caput nem exclui todo controle judicial de validade, boa-fé ou inadimplemento. §2 rege denúncia antecipada pelo locatário: multa deve ser convencionada e não exceder a soma dos aluguéis a receber até o termo. Teto não é multa obrigatória igual a todos os aluguéis futuros; desconto a valor presente não é comando desse artigo. Art. 4 traz exceção própria; não transpor a proporcionalidade comum sem examinar o regime, nem prometer impossibilidade absoluta de controle da penalidade. Separe denúncia, resolução por culpa do locador, atraso de entrega e impossibilidade de uso.

Descreva imóvel, terreno/titularidade e acesso, projetos/memorial aprovados, licenças e responsabilidades efetivas, cronograma e marcos, entrega/aceitação/defeitos, alterações de escopo e custo, seguros, remuneração e reajuste, carência/escalonamento justificados, garantias, conservação e benfeitorias, cessão e mudança de controle conforme pacto válido, término/reversão e litígios. Decomposição financeira e tabela são escolhas sustentadas pelos dados, não regra obrigatória de duas parcelas ou retorno garantido. Seguro contra fogo não é automaticamente do locatário pelo art. 22VIII; aloque expressamente dentro da lei. Cessão a empresa do grupo não independe de anuência só pelo grupo: confira art. 13 e consentimento contratual efetivo.

Preferência/opção e eventual renovatória exigem âmbito e condições próprios; não renunciar genericamente ao direito legal de renovação nem afirmar que toda aquisição encomendada afasta seus requisitos. Questões do FII/mercado de capitais e arbitragem devem ter fonte regulatória/poderes concretos, sem recomendação automática. Entregue análise do enquadramento, escolhas com riscos, minuta numerada e anexos reais; glossário financeiro pode explicar premissas sem atestar viabilidade ou cálculo de engenharia.

VALIDAÇÃO. Confira regime/substância, poderes e documentos, objeto e entrega, prazo/prorrogação/retomada, preço/reajuste/encargos, garantia e consentimentos, benfeitorias, terceiros/preferência, inadimplemento e efeitos, tributação/contabilidade no alcance, anexos e assinaturas. Dados ou fonte essencial ausentes devem permanecer como pendência precisa; não declarar análise externa realizada, benefício fiscal, direito, assinatura ou registro efetivos.

## Dicas

• Demonstre aquisição, construção ou reforma substancial encomendada; chamar o contrato de BTS não basta.
• Renúncia revisional pode ser convencionada no § 1º; não é obrigatória nem afasta todo controle de validade.
• A multa convencionada do § 2º tem teto de aluguéis vincendos; não é necessariamente igual a todos eles.
• Cronograma, especificações, licenças, entrega e riscos precisam corresponder aos documentos reais.
• TIR, prazo longo, decomposição financeira e garantia bancária são escolhas negociadas, sem padrão legal obrigatório universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
