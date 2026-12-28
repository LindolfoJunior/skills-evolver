---
name: "imobiliario-due-diligence-imobiliaria-pre-aquisicao"
description: "Organiza diligência jurídica pré-aquisição com escopo, documentos e fontes atuais, distinguindo exigência legal, risco demonstrado e diligência adicional proporcional, sem promessa de segurança absoluta. Use quando: Antes de adquirir imóvel ou direito imobiliário, para organizar e analisar diligências de titularidade, gravames, disponibilidade, situação fiscal, ocupação e regularidade pertinentes ao negócio e ao perfil das partes."
---

# 100001 — Due Diligence Imobiliária Pré-Aquisição (Imobiliário)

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

Organiza diligência jurídica pré-aquisição com escopo, documentos e fontes atuais, distinguindo exigência legal, risco demonstrado e diligência adicional proporcional, sem promessa de segurança absoluta.

## Quando usar

Antes de adquirir imóvel ou direito imobiliário, para organizar e analisar diligências de titularidade, gravames, disponibilidade, situação fiscal, ocupação e regularidade pertinentes ao negócio e ao perfil das partes.

## Prompt

Atue como advogado(a) de direito imobiliário. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente consulta, matrícula, titularidade, certidão, ônus, quitação, vistoria, aprovação, prazo, cálculo ou precedente. Separe fato comprovado, alegação e hipótese, e identifique fonte/data/escopo de cada conclusão. Não assine, transmita bens, pague, consulte sistema com poderes não concedidos, envie ou protocole por iniciativa própria. Documento essencial ausente limita a entrega a diagnóstico e minuta condicionada; não produzir documento 'pronto para assinatura' com requisito crítico pendente.

DADOS: interessado/poderes, negócio/finalidade/marcos, imóvel/matrícula/certidões e datas, vendedor/representação/estado civil; preço/financiamento, posse/ocupantes, ônus/ações/restrições, tributos/condomínio e documentos de uso/construção/ambiente; consultas realmente realizadas, fonte/abrangência e urgência.

1. Defina escopo e documentos realmente obtidos, extraindo identificação, titular, continuidade, gravames e direitos de terceiros sem atestar leitura de documento ausente.
BASE COMUM DE EXAME, APLICADA APENAS AO OBJETO E À PROVA DISPONÍVEIS:

A. IDENTIDADE/OBJETO/FORMA. Confira partes/poderes, estado civil/regime/outorga (CC 1.647–1.650), titularidade tabular, cadeia/documentos pertinentes, área e descrição, posse/ocupação e direitos de terceiros. Não impor cadeia de vinte anos como prazo legal universal ou chamar aquisição atual de 'transcrição': CC 1.245–1.247 rege registro do título e efeitos, com hipóteses de aquisição independentes de registro próprias. Promessa, contrato definitivo, escritura e registro são atos distintos; assinatura/posse/pagamento não transferem por si domínio registral. CC 108 exige escritura para direitos reais em imóveis acima de trinta salários mínimos, salvo disposição legal contrária; promessa e exceções especiais, como Lei 9.514, art.38, têm forma própria. Minuta não é escritura pública lavrada pela IA.

B. MATRÍCULA/BOA-FÉ. Lei 13.097arts.54–58, com alterações14.382/2022 e14.825/2024, exige ler atos e exceções reais. Não declarar imunidade universal por matrícula limpa ou certeza de inexistência de fraude por todas as certidões negativas. Boa-fé, situações não registráveis, aquisição/extinção independente de registro, patrimônio público e LREF129/130 têm limites próprios. CPC 792/828, Súmula 375/STJ e regime temporal devem ser cotejados; fraude fiscal CTN 185/Tema 290 tem regra especial de inscrição em dívida ativa e reserva patrimonial, sem exigir citação ou penhora em todo caso nem aplicar S375 por rotina. Insolvência e má-fé não são presumidas só porque há uma ação ou único imóvel.

C. CERTIDÕES/DILIGÊNCIAS. Separe documentos legais para ato, diligência adicional proporcional ao risco e documento não obtido/não verificado. Lei 7.433 e Decreto 93.240, cotejados com Lei 13.097, art.54 §2 e normas atuais, não exigem certidão forense de todos os vendedores como condição universal de validade/boa-fé. Trinta dias do Decreto 93.240, art.1IV é validade da certidão registral para aquele fim, não lei nacional de validade de toda certidão, nem garantia contra ônus posteriores. Reconfira fonte/competência/autenticidade e momento do fechamento. Certidões de sócios não são universais por simples venda por PJ; faça análise de poder, patrimônio e risco. Não inventar pesquisa nacional obrigatória acima de R$300 mil ou número fixo de domicílios. Consulta CNIB/registro/restrição, se essencial, deve ser real e autorizada; apontar necessidade não é atestar consulta.

D. ÔNUS/DÉBITOS/USO. Hipoteca não proíbe toda alienação nem desaparece por acordo entre vendedor/comprador; alienação fiduciária exige titularidade, obrigações e consentimento expresso do fiduciário na transmissão de direitos (Lei 9.514, art.29), ou quitação/baixa efetivas, sem pressupor única solução. Não tratar penhora/indisponibilidade/usufruto como simples cláusula financeira. IPTU/ITR/taxas/contribuição e condomínio têm regimes de sub-rogação próprios (CTN 130/CC 1.345); alocação contratual interna não vincula automaticamente Fisco/condomínio/terceiro. Matrícula, habite-se, aprovação urbanística, licença ambiental, CAR/CCIR e cadastro fiscal têm funções diferentes; nenhum certifica tudo. Área rural, conversão urbana, terras públicas/estrangeiros/indígenas/quilombolas e restrições ambientais pedem normas/fontes específicas atuais quando relevantes; não declarar regularidade global sem elas. Georreferenciamento não é requisito universal já vencido de todo imóvel rural: Decreto 12.689 fixa 21/10/2029 no âmbito, sem dispensar exigência concreta própria ou prova técnica.

E. TRIBUTOS/CUSTOS. Identifique negócio, sujeito, município/lei, marcos e fatos para ITBI, sem 'maior entre IPTU e preço' ou alíquota nacional de 2–3%. CTN 35–42/38 §§1–4 na redação LC227/2026 e Tema 1113/STJ devem ser cotejados temporalmente, com avaliação técnica, critérios divulgados e procedimento específico de contestação; não anunciar que alteração legal confirmou ou revogou toda a tese sem examinar regime e decisão. Transferência dominial e cessão onerosa têm objetos distintos; Tema 1124/STF exige conferir estado/embargos/decisões atuais, sem usar tese inicial de 2021 como encerramento definitivo da controvérsia. Quem paga por contrato não define sozinho contribuinte perante lei (CTN 42); CC 490 cuida de despesas, não universalmente de sujeito passivo tributário. IR, eventual IBS/CBS e outras incidências precisam enquadramento, transição e fonte atual, sem simulação fiscal improvisada.

Laudêmio federal, quando cabível, tem regra DL2.398, art. 3:5% do valor atualizado do domínio pleno do terreno excluídas benfeitorias, com regime temporal e procedimentos SPU, não 2,5% do preço de venda. Confira RIP/titularidade, aforamento/ocupação, CAT e condição real; não confundir com laudêmio privado ou tributo ITBI. Emolumentos e despesas precisam tabela/ato/local/data, sem orçamento por palpite. Obrigações informacionais/de prevenção à lavagem têm norma, sujeito e finalidade próprios; valor alto não obriga comprador por rotina a 'declarar bens ao COAF/Bacen'.

F. RESULTADO/LIMITES. Organize matriz questão/documento/fonte/fato/lacuna/risco/efeito/medida/condição, com gravidade justificada e responsável/prazo real para diligência quando conhecido. Evicção/vícios, prazo/garantia, posse, pagamento, arras, multa e inadimplemento exigem tipo/lei/contrato e prova, sem percentual padrão. CC 441–457,481–501,1.417–1.418 e normas especiais pertinentes não autorizam afirmar regularidade integral por checklist. Distinga indispensável para decidir de diligência complementar; conclusão deve dizer o que pode ser feito e quais condições comprovadas faltam.

2. Faça matriz de diligências legais e complementares com fundamento/objetivo, cobertura da fonte, autenticidade/data, resultado, lacuna e consequência prática. Ação judicial detectada exige objeto/fase/patrimônio e atos, sem concluir fraude por certidão positiva. Certidões negativas têm abrangência e data, sem assegurar inexistência de qualquer passivo.

3. Compare estruturas de aquisição e condicionantes documentadas: pagamento vinculado a baixa/registro, quitação dirigida com comprovação, anuências e direitos de preferência quando aplicáveis, posse/ocupação, obrigações e risco residual. Conta vinculada exige contrato/custodiante/condições reais, sem conta ou garantia fictícias.

4. Entregue relatório com sumário de riscos fundamentado, inventário de documentos/fontes, matriz de pendências/medidas e conclusão limitada sobre fechamento. Não emitir parecer favorável sem verificar impeditivo essencial, nem classificar compra 'sem risco'. Confira nova atualização registral e fatos do fechamento antes de conclusão definitiva; sem essencial, diagnóstico/diligências e minuta condicionada.

## Dicas

• Defina objeto, comprador, vendedor, finalidade e risco antes de listar documentos.
• Certidão não é vistoria e consulta não realizada não deve ser descrita como concluída.
• Diligência adicional e documento obrigatório para o ato são categorias distintas.
• Considere fraude fiscal e exceções à concentração sem promessa de segurança irrestrita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
