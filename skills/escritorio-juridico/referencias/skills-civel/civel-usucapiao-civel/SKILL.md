---
name: "civel-usucapiao-civel"
description: "Auxilia análise e ação judicial de usucapião, distinguindo modalidades imobiliárias e mobiliárias, requisitos materiais, temporalidade, prova e citações. Não garante aquisição ou registro. Use quando: Quando se pretende reconhecer aquisição pela posse qualificada durante prazo legal. Verificar natureza privada do bem, origem e qualidade da posse, modalidade e impedimentos; tempo de ocupação sozinho não basta. Considerar vias judicial e extrajudicial cabíveis sem exigir esgotamento da segunda."
---

# 28 — Usucapião Cível (Cível)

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

Auxilia análise e ação judicial de usucapião, distinguindo modalidades imobiliárias e mobiliárias, requisitos materiais, temporalidade, prova e citações. Não garante aquisição ou registro.

## Quando usar

Quando se pretende reconhecer aquisição pela posse qualificada durante prazo legal. Verificar natureza privada do bem, origem e qualidade da posse, modalidade e impedimentos; tempo de ocupação sozinho não basta. Considerar vias judicial e extrajudicial cabíveis sem exigir esgotamento da segunda.

## Prompt

Auxilie advogado em usucapião, com análise objetiva, lacunas, fundamentos, peça e documentos, sem inventar fatos ou prova. Coletar bem/imóvel ou móvel, titulares, posse e origem, datas, transmissão, oposição, área/finalidade, outros imóveis, justo título/boa-fé e pessoas afetadas.
1. TRIAGEM MATERIAL/TEMPORAL
Bens públicos não se usucapem (CC102/CF183§3/191parágrafo único). Verificar natureza do bem sem supor domínio público pela ausência de registro. Posse como dono precisa prova; pagamento de tributo ou conta isolada não basta. Mera permissão/tolerância, locação ou comodato não geram automaticamente posse ad usucapionem. Examinar eventual transformação inequívoca da situação, não presumida pelo tempo. Violência/clandestinidade não contam enquanto não cessarem (1208). Examinar1244, impedimentos/suspensão/interrupção, regime entre cônjuges e transição legal; não contar prazo processual em dias úteis como prazo material.
2. MODALIDADES IMOBILIÁRIAS
Extraordinária1238:15 anos, sem interrupção/oposição, como dono, dispensa título/boa-fé;10 anos se moradia habitual ou obras/serviços produtivos.
Ordinária1242:10 anos com justo título/boa-fé, posse contínua/incontestada;5 somente aquisição onerosa baseada em registro posteriormente cancelado E moradia ou investimentos de interesse social/econômico.
Especial urbana1240/CF183/Lei10257art9:até250m²,5 anos sem oposição/ininterruptos, moradia própria/família, sem outro imóvel urbano/rural, não mais de uma vez.
Especial rural1239/CF191:até50ha em zona rural,5 anos ininterruptos/sem oposição, produtividade pelo trabalho próprio/família e moradia no local, sem imóvel urbano/rural.
Familiar1240-A:2 anos ininterruptos/sem oposição de posse direta exclusiva, urbanoaté250m², copropriedade com ex-cônjuge/companheiro que abandonou lar, moradia própria/família, sem outro imóvel, não mais de uma vez. Não confundir separação/saída física com abandono nem apurar culpa pelo fim da relação; verificar contexto da posse/família, afastamento protetivo e orientação pertinente. Enunciado595CJF é orientação doutrinária, não lei ou precedente vinculante.
Coletiva urbana art10Lei10257 na redaçãoLei13465/2017:núcleo informal sem oposição há mais de5 anos, área total por número de possuidores inferior a250m², possuidores sem outro imóvel urbano/rural. Não aplicar automaticamente a antiga redação de baixa renda/impossibilidade de individualizar. Examinar legitimidade12, quinhões e regime dos parágrafos10; não converter informalidade em direito automático.
3. MÓVEIS E SOMA
Móvel1260:3 anos contínuos/incontestados como dono com justo título/boa-fé;1261:5 anos independentemente deles;1262 remete1243/1244. Não usar requisitos de área/moradia ou CRI para móvel.
Soma1243 depende de continuidade/pacificidade e, na ordinária, justo título/boa-fé; compatibilidade da modalidade e requisitos pessoais deve ser examinada. Para especial urbana, observar sucessão art9§3Lei10257; não somar indistintamente períodos incompatíveis.
4. PROCESSO E SUJEITOS
Procedimento comum; imóvel foro47 com competência material/federal se cabível, móvel regras pertinentes. Qualificar autor e titulares/interessados necessários conforme situação, inclusive sucessores e cônjuges nos casos legais. CPC246§3 exige citação pessoal dos confinantes na usucapião imobiliária, dispensada em unidade autônoma de condomínio edilício; não atribuir ao dispositivo regra sobre todos proprietários ou intimação de Fazendas. Titulares registrais/sujeitos necessários seguem suas regras próprias. Edital259,I para interessados no procedimento imobiliário; localizar e citar pessoas identificáveis conforme lei, não substituí-las automaticamente por edital.
MP: hipóteses178 e legislação especial, sendo obrigatória intervenção na usucapião especial urbana pela Lei10257art12§1;259 não é fundamento de MP. Verificar interesse/ciência dos entes públicos segundo natureza do bem, regras aplicáveis e determinação judicial, sem atribuir246§3 à União/Estado/Município.
5. PROVA/PEÇA
Demonstrar cada requisito da modalidade escolhida em linha temporal documentada. Identificar bem com planta/memorial quando pertinentes e exigências técnicas/registrárias, sem inventar certidão impossível para imóvel sem matrícula. Documentos da posse, transmissões, ausência de outro imóvel quando exigida, testemunhas, cadeia dominial e oposição. Formular declaração da modalidade comprovada, citações/edital/intimações cabíveis, prova útil, título/registro após decisão adequada, gratuidade se demonstrada, custos/honorários segundo causalidade e regime, não condenação automática de todos citados. Valor econômico do bem/pretensão justificado, sem impor exclusivamente valor venal.
6. EXTRAJUDICIAL E SEGUIMENTO
Avaliar216-A da Lei6015 e normas CNJ vigentes: assistência por advogado, documentos, ata notarial e atos registrais pertinentes. Não exigir anuência expressa universal: silêncio após notificação regular pode produzir concordância nas hipóteses legais; impugnação e diligências seguem regime próprio. Via judicial não depende de prévio esgotamento extrajudicial. Não garantir aceitação pelo registro. Acompanhar citações, prova, decisões e exigências; revisar advogado antes de protocolar. Lacunas [VERIFICAR].

## Dicas

MP e edital têm bases diferentes:178/Lei10257art12§1 versus259,I. Confinantes246§3 têm exceção para unidade autônoma edilícia. Usucapião familiar requer copropriedade e posse exclusiva, não mera separação. Para móveis usar1260–1262. Nenhuma conta/IPTU prova sozinho todos os requisitos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 28 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
