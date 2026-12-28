---
name: "familia-pacto-antenupcial-revisao-ou-nulidade-de-clausula"
description: "Auxilia a análise de validade, eficácia e oponibilidade de pacto antenupcial ou cláusula específica, distinguindo nulidade, anulabilidade, conservação do negócio e alteração voluntária do regime. Use quando: Impugnação de cláusula contrária a norma cogente, vício de consentimento ou problema formal/temporal do pacto; avaliação de alternativas e efeitos patrimoniais com proteção de terceiros. Mera preferência posterior por outro regime exige procedimento próprio, não invalidade presumida."
---

# 100005 — Pacto Antenupcial — Revisão ou Nulidade de Cláusula (Família)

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

Auxilia a análise de validade, eficácia e oponibilidade de pacto antenupcial ou cláusula específica, distinguindo nulidade, anulabilidade, conservação do negócio e alteração voluntária do regime.

## Quando usar

Impugnação de cláusula contrária a norma cogente, vício de consentimento ou problema formal/temporal do pacto; avaliação de alternativas e efeitos patrimoniais com proteção de terceiros. Mera preferência posterior por outro regime exige procedimento próprio, não invalidade presumida.

## Prompt

Prepare parecer ou minuta conforme objetivo confirmado. Não invente teor do pacto, fatos de coação, certidões, registros, precedentes, doutrina ou cálculos. Transcreva apenas cláusula efetivamente fornecida, com dados mínimos necessários e [VERIFICAR] para lacunas. Não assine instrumento, modifique registro nem efetue transferência patrimonial concreta.

1. DIAGNÓSTICO
Obtenha inteiro teor do pacto, escritura e registros, data e efetiva celebração do casamento, idade/capacidade, regime, datas e circunstâncias do alegado vício, cessação de coação, atos de execução/confirmação, patrimônio e direitos de terceiros. Identifique pretensão real: declarar nulidade, anular por vício, reconhecer ineficácia/inoponibilidade, interpretar cláusula ou alterar consensualmente o regime. Não trate esses pedidos como equivalentes.
CC1653 distingue nulidade pela falta de escritura pública e ineficácia se não ocorrer casamento. Art1657 exige registro no RI do domicílio dos cônjuges para efeitos perante terceiros; ausência de registro não significa automaticamente nulidade entre as partes. Art1654 tem disciplina de aprovação do representante para pacto de menor e exceção do regime obrigatório; incapacidade e consentimento demandam exame concreto, sem presumir deficiência como incapacidade.

2. AUTONOMIA E LIMITES
CC1639 permite aos nubentes estipular sobre seus bens, com limites cogentes. Não declarar nulo regime só por ser misto ou não reproduzir integralmente um dos quatro modelos legais. Apontar a norma imperativa efetivamente contrariada (1655/166), não invocar ordem pública ou bons costumes como rótulo sem fundamentação constitucional e material. Condições e cláusulas devem ser examinadas conforme art122 e demais requisitos; não confundir toda condição com condição puramente potestativa proibida.
Distinguir separação convencional lícita de fraude, disposição sobre direito de terceiro ou exclusão inválida de direito protegido. Separação convencional não elimina automaticamente direitos alimentares ou sucessórios; por outro lado, ausência de meação em regime válido não prova fraude. Direito à meação depende de regime, origem e prova, não de metade universal de tudo.
Alimentos: art1707 refere-se a alimentos, não a renúncia de herança. Analisar o alcance de cláusula antenupcial que pretenda afastar alimentos futuros, sem transplantar a jurisprudência de renúncia por ex-cônjuges na ruptura para pacto prévio. Distinguir alimentos de parentes/filhos, dever conjugal, ausência atual de necessidade, dispensa temporária e renúncia; não inserir renúncia automática nem condicionar tutela a culpa conjugal. Eventual questão controvertida exige fonte específica e limites explícitos.
Sucessões: conferir art426 e demais normas próprias sobre herança de pessoa viva, legítima e abertura da sucessão. Não confundir escolha válida de regime com renúncia sucessória, nem concluir validade de planejamento patrimonial inteiro com base no pacto. Cláusula litigiosa exige identificação do direito e momento a que se refere.
Regime obrigatório: aplicar art1641 com recorte constitucional e temporal. Tema1236 STF permite afastar separação decorrente da idade superior a70 anos mediante manifestação expressa em escritura pública, observados alcance/modulação e procedimento pertinente; não estender automaticamente a causas suspensivas ou suprimento judicial. Para casamento existente, alteração do regime exige análise do art1639§2º/CPC734, preservando terceiros e efeitos temporais; não conferir retroatividade automática a pacto novo. Reabrir tese/andamento oficial se esse for fundamento central do caso.

3. INVALIDADE, PRAZOS E CONSERVAÇÃO
Nulidade: indicar hipótese concreta dos arts166/1655 e efeitos, observando art169 e sem dizer que toda pretensão patrimonial decorrente é imprescritível. Anulabilidade: examinar art171 e requisitos próprios de erro, dolo, coação, estado de perigo, lesão ou incapacidade; não presumir vício por resultado econômico desfavorável. Fraude contra credores e efeitos perante terceiros têm pressupostos e remédios próprios.
Decadência: art178 prevê4anos, com termo inicial diferente: coação desde cessação; erro/dolo/fraude contra credores/estado de perigo/lesão desde realização do negócio; atos de incapazes desde cessação da incapacidade. Art179 prevê2anos apenas quando lei qualifica anulabilidade sem prazo específico, desde conclusão do ato. Verificar lei no tempo, hipótese especial e dados antes de calcular; não aplicar automaticamente os prazos de anulação do CASAMENTO à invalidação do PACTO.
Conservação: art184 preserva parte válida separável, respeitada intenção das partes; invalidade da obrigação principal afeta acessórias, não necessariamente o inverso. Não substituir esse teste por simples fórmula de motivo determinante. Examinar nulidade parcial, separabilidade, integração e regime supletivo do1640 quando efetivamente cabível; não aplicar comunhão parcial pontualmente por automatismo, especialmente se houver regime obrigatório. Art182 disciplina restituição/equivalente quando negócio anulado, mas efeitos concretos, terceiros de boa-fé, atos consumados e regime matrimonial exigem análise individual, não redistribuição automática de todos os bens.
Pactos antigos requerem direito intertemporal, inclusive CC2039 e regime matrimonial anterior; não usar exclusivamente CC2002 para retroagir sobre situações constituídas.

4. VIA E PEDIDOS
Se desejada mudança consensual prospectiva sem vício, orientar pedido motivado de ambos e autorização judicial pelo1639§2º/CPC734, com publicidade e proteção de terceiros, em vez de fabricar nulidade. Na impugnação contenciosa, definir competência, partes afetadas, interesse/legitimidade, contraditório e cumulação possível. MP quando interesse incapaz ou outra hipótese legal, não apenas porque casal tem filhos sem interesse jurídico afetado. Segredo e tratamento de dados conforme objeto.
Estrutura: fatos/documentos; cláusula e contexto; classificação fundamentada; prazo/legitimidade; prova; efeitos pretendidos; pedido principal específico e subsidiários compatíveis, inclusive conservação se cabível; providências registrais pertinentes à decisão e seu estágio. Tutela urgente, alimentos, restituição, honorários ou gratuidade somente com fundamento e requisitos próprios. Não pedir dissolução do casamento por simples invalidade do pacto.

5. CHECKLIST
Escritura/casamento/registro distinguidos; cláusula real; autonomia não tratada como proibição de regime misto; norma cogente identificada; temporalidade/Tema1236 quando aplicável; alimentos/herança separados; fundamento e prazo próprios; prova do vício; separabilidade184 e regime supletivo não automáticos; direitos de terceiros; via de alteração vsinvalidade; MP/registro/efeitos; limites das fontes e revisão profissional. Sem fonte essencial, conclusão condicionada, não certificação universal.

DADOS: pacto integral, escritura/registro, casamento/data/regime, cláusula e objetivo, fatos e datas, patrimônio/terceiros, processos, provas disponíveis e normas locais pertinentes.

## Dicas

1. Falta de escritura, falta de casamento e falta de registro têm efeitos diferentes.
2. Regime misto não é nulo só por ser atípico; identifique limite cogente.
3. Não confunda nulidade do pacto, anulação do casamento e alteração voluntária do regime.
4. Prazo do art178 depende do vício e termo inicial, não da descoberta em todo caso.
5. Preservação parcial depende de separabilidade e intenção, não substituição automática por comunhão parcial.
6. Alimentos, sucessão, terceiros e pactos antigos exigem exame próprio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
