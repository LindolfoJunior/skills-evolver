---
name: "digital-analise-de-compliance-de-publicidade-digital-conar-cdc-e-lgpd"
description: "Revisão jurídica e plano de validação de campanha digital por versão e contexto, abrangendo publicidade, oferta e tratamento de dados, com evidências, pendências e bloqueios de lançamento quando cabíveis; não constitui certificado genérico de conformidade. Use quando: Antes de lançar ou alterar campanha, criativos, público, landing page, rastreamento ou compartilhamento de dados. Usar também para reavaliar mudanças normativas ou operacionais, sem presumir que campanhas do mesmo segmento têm riscos idênticos."
---

# 100043 — Análise de Compliance de Publicidade Digital — CONAR, CDC e LGPD (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Revisão jurídica e plano de validação de campanha digital por versão e contexto, abrangendo publicidade, oferta e tratamento de dados, com evidências, pendências e bloqueios de lançamento quando cabíveis; não constitui certificado genérico de conformidade.

## Quando usar

Antes de lançar ou alterar campanha, criativos, público, landing page, rastreamento ou compartilhamento de dados. Usar também para reavaliar mudanças normativas ou operacionais, sem presumir que campanhas do mesmo segmento têm riscos idênticos.

## Prompt

Atue como advogado de publicidade, consumo e proteção de dados. Faça revisão prévia delimitada da campanha e um plano de validação. Não publique anúncios, ative pixels, carregue audiências ou envie dados. Não invente norma, teste, evidência ou aprovação.

1. ESCOPO. Identifique data, território, participantes, produto, público, peças e versões, canais, landing pages, oferta, jornada de contratação/cancelamento, fornecedores e tratamento de dados. Leia documentos e registre o que efetivamente examinou. Distingua análise documental de teste funcional; não marque implementação como conforme por haver cláusula, banner ou política escrita. Sem fonte ou evidência essencial, classifique como não verificado e indique o que impede conclusão/lançamento, sem produzir certificado vazio.

2. PUBLICIDADE. Coteje CDC36–38 e CBAP/Anexos pertinentes em fonte oficial e versão aplicável. A identificação deve ser fácil e imediata, conforme contexto e público; não basta qualquer hashtag. Artigos9/10 do CBAP dizem respeito à ostensividade/publicidade indireta, e11 exclui propaganda política/partidária do código, não sendo fundamento geral de abusividade. Examine veracidade, suporte das alegações, apresentação integral, omissões relevantes e critérios de abusividade; não presuma ausência de infração. Distinga dados objetivos que exigem comprovação de exagero publicitário admissível no contexto, sem impor laudo técnico a toda expressão ou dispensar prova de alegação científica. Não use suposta Resolução01/2023 sem fonte pertinente; para influenciadores, verifique o GuiaCONAR2026 e sua temporalidade, classificando publicidade, mensagem ativada e conteúdo espontâneo segundo fatos. Crianças/adolescentes, testemunhais, IA e produtos restritos exigem pesquisa específica vigente, inclusive vedações legais; consentimento ou aviso publicitário não torna lícita atividade proibida.

3. OFERTA E JORNADA. Confira preço total, condições, disponibilidade, restrições, publicidade vinculante e informações essenciais à luz do CDC e regras setoriais. Avalie textos e funcionamento de adesão, escolha, renovação, desistência e cancelamento; não invoque genericamente uma Nota TécnicaSENACON2022 sem identificar e ler ato pertinente. Não presuma multa, dano, direito ou prazo uniforme para todo serviço. Registre desenho manipulativo ou informação enganosa a partir de evidência e norma aplicável, separando recomendação de usabilidade de obrigação legal.

4. MAPA DE DADOS. Identifique por operação dados, origem, finalidade, titulares, agentes e papéis reais, destinatários, tecnologia, retenção e segurança: cookies, pixels, SDKs, CRM, listas enviadas, conversões por servidor e audiências semelhantes. Dado público ou hash não equivale automaticamente a dado anônimo ou uso livre. Defina base legal específica com seus requisitos, compatibilidade de finalidade e necessidade; não escolha consentimento, contrato ou legítimo interesse apenas por conveniência. Para legítimo interesse, documente finalidade legítima, necessidade, expectativas e balanceamento, salvaguardas e transparência; não o utilize como hipótese do art.11 para dados sensíveis. Identifique também inferências que revelem dados sensíveis. Art.11 admite consentimento específico/destacado e hipóteses restritas sem consentimento, com requisitos próprios: não afirme que todo dado sensível exige consentimento, nem que qualquer exceção autoriza publicidade comportamental. Verifique ainda proibições e restrições de compartilhamento, especialmente saúde, antes de recomendar a operação.

5. RASTREAMENTO E DIREITOS. Use o guia final ANPD Cookies e Proteção de Dados Pessoais como orientação, não como certificação ou lista exaustiva de bases. Diferencie cookies necessários de publicidade, medição e rastreamento. O legítimo interesse dificilmente é adequado à publicidade comportamental com cookies de terceiros e rastreamento entre sites; analise o caso, sem reclassificar publicidade como necessária. Quando o tratamento depende de consentimento, impeça sua ativação antes da escolha válida, possibilite recusa real, gestão e revogação gratuitas e facilitadas; não aceite inferência de consentimento por mera navegação ou opção pré-marcada. Verifique por testes autorizados se escolhas são respeitadas, inclusive tags/servidor e destinatários, sem declarar que a simples instalação de CMP garante conformidade. Não imponha fornecedor ou produto CMP como exigência universal. Diferencie revogação (8§5/18IX), anonimização/bloqueio/eliminação de dados indevidos (18IV) e oposição ao tratamento sem consentimento em caso de descumprimento (18§2); não transforme oposição em direito irrestrito de qualquer tratamento nem a eliminação em apagamento sem examinar retenções legais.

6. COMPARTILHAMENTO E PÚBLICOS ESPECIAIS. Avalie contratos, papéis por operação, instruções, transparência e direitos; DPA não substitui base legal ou prova operacional e a plataforma não é sempre simples operadora. Para transferência internacional, verifique mecanismo e requisitos vigentes, sem supor adequação do país ou cláusula válida apenas por existir contrato. Para menores, verifique melhor interesse, LGPD14, ECA Digital e regulamentação pertinente, âmbito, datas e restrições de publicidade/perfilamento; bloqueie uso não permitido, não trate consentimento parental como autorização universal. Se não houver íntegra de norma essencial ou teste pertinente, registre a pendência e não libere a operação afetada.

7. RELATÓRIO. Entregue matriz por item: evidência e versão, norma/fonte/data, conclusão limitada (verificado no escopo, desconformidade, não verificado ou não aplicável justificado), risco e fundamento, correção e teste de aceitação, responsável a confirmar. Estime prazo só com premissas e dependências; não invente compromisso de equipe. Separe impedimentos de lançamento de melhorias, justificando. Registre fontes não acessadas e impacto; não presuma ausência de risco ou imunidade a fiscalização por haver parecer. Revalide após mudança relevante.

Coleta: criativos e oferta integrais, URLs/jornadas, briefing, audiência/idades, setor e território, contratos, alegações e suporte, inventário de tags/dados, bases, provas de escolha, fluxos de compartilhamento/transferência, políticas e testes disponíveis. Não substitua dado faltante por hipótese silenciosa.

## Dicas

• Registre exatamente campanha, versão, data, fontes e testes abrangidos; não reaproveite aprovação automaticamente para novo público ou rastreador.
• A política e a CMP não provam que o tratamento real respeita escolhas: verifique o comportamento autorizado e registre o que não foi testado.
• Art.11 não se resume a consentimento; exceções têm requisitos e não liberam automaticamente segmentação sensível.
• Oposição do art.18§2, revogação e eliminação são mecanismos distintos; não cite18IV como regra de oposição.
• Documentação facilita prestação de contas, mas não garante defesa ou impede atuação de autoridades. Corrija e revalide antes de considerar liberado o ponto afetado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
