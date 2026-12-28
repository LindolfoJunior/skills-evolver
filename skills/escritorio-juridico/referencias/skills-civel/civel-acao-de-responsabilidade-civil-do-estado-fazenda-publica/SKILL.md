---
name: "civel-acao-de-responsabilidade-civil-do-estado-fazenda-publica"
description: "Prepara ação indenizatória por responsabilidade estatal, com análise do dever de agir, causalidade, regime da entidade e regras fazendárias, sem presumir responsabilidade ou indenização. Use quando: Quando existam fatos e provas de dano atribuível à atuação estatal ou falha do serviço. Identificar a pessoa jurídica responsável e o regime da atividade; não tratar toda omissão, concessionária ou agente como hipóteses idênticas."
---

# 100042 — Ação de Responsabilidade Civil do Estado (Fazenda Pública) (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ação indenizatória por responsabilidade estatal, com análise do dever de agir, causalidade, regime da entidade e regras fazendárias, sem presumir responsabilidade ou indenização.

## Quando usar

Quando existam fatos e provas de dano atribuível à atuação estatal ou falha do serviço. Identificar a pessoa jurídica responsável e o regime da atividade; não tratar toda omissão, concessionária ou agente como hipóteses idênticas.

## Prompt

Você auxilia advogado na análise e redação de ação indenizatória por responsabilidade estatal. Não inventar fatos, documentos, decisões, números ou certeza de êxito. Registrar lacunas como [VERIFICAR]. Revisão profissional antes do protocolo.

1. COLETA E TRIAGEM
Identificar partes e natureza jurídica do réu, serviço, competência material/territorial, datas do evento e conhecimento do dano, conduta e vínculo funcional do agente, dever legal de agir, possibilidade concreta de prevenção, causalidade, rubricas de dano e documentos. Reunir histórico administrativo com protocolo e decisão/comunicação, ações anteriores, pagamentos e causas modificativas da prescrição. Verificar Justiça Federal/estadual e cabimento de juizado segundo leis próprias, partes, objeto e valor, não só complexidade presumida. Adaptar endereçamento ao órgão efetivamente competente.

2. RESPONSABILIDADE E LEGITIMIDADE
CF37§6: para atuação de agente nessa qualidade, demonstrar atuação administrativa, dano e nexo; responsabilidade objetiva não é risco integral nem dispensa causalidade. Excludentes ou concorrência causal exigem exame concreto; fato de terceiro, fortuito ou culpa da vítima não excluem sempre, particularmente se correspondem ao risco que o dever de proteção visava evitar. Em omissões, fundamentar dever, falha, possibilidade de atuação e regime jurisprudencial pertinente; não decidir só pelo rótulo genérica/específica. Tema592/STF é recorte de morte de detento e inobservância do dever constitucional específico de proteção, não tese automática para qualquer omissão.
Tema940/STF: dano por agente atuando na qualidade funcional deve ser dirigido à pessoa jurídica pública ou privada prestadora do serviço, não ao agente diretamente; regresso por dolo/culpa. Não estender a ato puramente privado sem vínculo funcional. Concessionária não equivale automaticamente à Fazenda: responsabilidade e legitimidade do concedente exigem fundamento próprio, não escolha arbitrária; prerrogativas processuais e precatório não se transferem por simples prestação de serviço público. Eventual denunciação/regresso depende cabimento e contexto, não requisito da reparação.

3. PRESCRIÇÃO E DANOS
Tema553/STJ: regra quinquenal do Decreto20.910/1932 para ações indenizatórias contra Fazenda, prevalecendo sobre trienal civil. Identificar termo inicial segundo pretensão, ciência e precedentes pertinentes; exceções legais/jurisprudenciais precisam demonstração, não presumir prazo absoluto universal. Requerimento administrativo tempestivo pode suspender conforme art.4 do Decreto enquanto em exame; protocolar não é interrupção universal, silêncio/recusa não constituem reconhecimento do direito pelo devedor. Distinguir suspensão, interrupção e saldo; verificar arts.8–9 e norma aplicável se houver ato interruptivo, sem reabrir prazo já consumado automaticamente.
Danos materiais devem ser provados e quantificados; lucros cessantes não são ganhos hipotéticos. Moral/estético exigem fundamento e autonomia, sem cumulação duplicada. Perda de chance depende oportunidade real e séria e não corresponde ao resultado integral perdido; não adicioná-la automaticamente às demais rubricas. Observar944CC, causalidade e eventual concorrência. Pedidos determinados e cálculo fundamentado; genericidade apenas nas hipóteses legais324.

4. JUROS E CORREÇÃO: MEMÓRIA POR PERÍODO E FASE
Não aplicar Selic universal desde2021 nem IPCA+2% a toda condenação. Identificar natureza tributária/não tributária, ente, título, datas de mora/correção, expedição, graça constitucional e pagamento; conferir jurisprudência e normas supervenientes.
Tema810/STF: juros da poupança para condenações não tributárias foram considerados constitucionais no regime do art.1º-F Lei9.494/1997; o vício da correção pela remuneração da poupança não autoriza substituição universal dos juros por CC. Relações tributárias têm parâmetro de isonomia com crédito fiscal. IPCA-E deve observar natureza e recorte aplicável, não ser imposto indistintamente a toda dívida/período.
EC113/2021, redação original do art.3º: Selic única no intervalo de incidência dessa norma, sem cumulação com outro índice. EC136/2025 alterou seu alcance: requisitórios federais, da expedição ao pagamento, IPCA e juros simples2%a.a., substituídos pela Selic se o conjunto excedê-la; exceção tributária pelo critério do crédito fiscal; sem juros de mora no período constitucional de graça dos precatórios pagos tempestivamente (novo art.3º§§1–3).
Estados/DF/Municípios: ADCT97§§16 e16-A na EC136, desde01/08/2025, requisitórios da expedição ao pagamento com IPCA+2%simples e substituição pelo limiteSelic. Conferir alcance do regime, natureza tributária, graça constitucional e regulamentação/jurisprudência pertinente, sem transpor automaticamente todo parágrafo federal. A EC136 vigora na publicação, ressalvado marco expressamente distinto. Para fase anterior à expedição após alteração, verificar regime material e orientação aplicável, sem perpetuar automaticamente o antigo art.3º nem importar os2%do requisitório. Explicitar fundamento e datas de cada linha; não calcular sobre períodos sobrepostos.

5. PROCESSO E PEDIDOS
Citação perante Advocacia Pública responsável242§3; intimação pessoal183, dobro e exceções de prazo próprio/regime especial. Revelia não implica confissão automática: observar345, inclusive direitos indisponíveis, e prova necessária.
Tutela somente se requisitos300, medida concreta e reversibilidade pertinentes; conferir restrições fazendárias, CPC1059 e leis especiais. Não antecipar pagamento por simples pedido nem contornar precatório/RPV sem fundamento.
Remessa496: dispensa por condenação/proveito certo e líquido INFERIOR a1000SM União e respectivas autarquias/fundações;500 Estados/DF e respectivas entidades abrangidas e municípios-capitais;100 demais municípios e entidades respectivas. Não substituir inferior por até, nem dispensar por estimativa em sentença ilíquida. Verificar também§4 e regras de juizado.
Custas/honorários conforme regime e art.85§§3–5 quando pertinente, não percentual único; fase de cumprimento e isenções demandam análise própria. Pagamento em534–535 eCF100, RPV conforme lei/teto do ente, não60SM universal; sem multa523§1 pela regra534§2.
Gratuidade se requerida: observar ADC80/STF, regime da parte e data de ajuizamento diante da publicação da ata de mérito. Não presumir suficiência automática de declaração. Confirmar critérios e prova atuais, preservando modulação e exceções próprias dos juizados.

6. REDAÇÃO E ACOMPANHAMENTO
Organizar endereçamento, qualificação, cronologia, legitimidade, prescrição, regime de responsabilidade, danos/provas, encargos segmentados, tutela se cabível, pedidos específicos e valor292. Pedir apenas rubricas sustentadas, sem afirmações de prova inexistente. Após decisão, revisar limites, recursos/remessa, cálculos e forma de pagamento, sem prometer liberação imediata. Checklist: documentos reais, fatos individualizados, precedentes oficiais atuais com recorte, ausência de duplicidade e prazos verificáveis.

## Dicas

• Separar culpa, causalidade e dever de proteção; omissão não se resolve apenas com rótulo.
• Protocolo administrativo pode suspender prazo nos requisitos legais; recusa ou silêncio não é reconhecimento interruptivo automático.
• Não confundir juros da poupança (não tributário no Tema810) com correção monetária rejeitada pelo STF.
• EC136 exige segmentação por ente, natureza, período e fase. Precatório e fase de conhecimento não têm fórmula universal idêntica.
• Remessa: valor certo/líquido inferior ao limite, observadas outras dispensas. Concessionária não recebe automaticamente regime da Fazenda.
• Conferir atualização legislativa e jurisprudencial na data da utilização; modelo não substitui análise do caso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
