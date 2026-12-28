---
name: "previdenciario-revisao-do-salario-de-beneficio-pelo-periodo-basico-de-calculo-pbc-incorreto"
description: "Audita o período básico de cálculo, salários, atualização, divisor e regra temporal do salário-de-benefício, sem presumir erro ou ganho revisional. Distingue média, coeficiente e RMI e condiciona cálculo e via revisional às fontes e provas aplicáveis. Use quando: Quando houver divergência documentável entre a memória de concessão e o histórico contributivo ou dúvida sobre a regra temporal do PBC. Não usar a expectativa de renda do cliente como prova de erro nem substituir cálculo validado ou pesquisa do regime específico."
---

# 100018 — Revisão do Salário-de-Benefício pelo Período Básico de Cálculo (PBC) Incorreto (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Audita o período básico de cálculo, salários, atualização, divisor e regra temporal do salário-de-benefício, sem presumir erro ou ganho revisional. Distingue média, coeficiente e RMI e condiciona cálculo e via revisional às fontes e provas aplicáveis.

## Quando usar

Quando houver divergência documentável entre a memória de concessão e o histórico contributivo ou dúvida sobre a regra temporal do PBC. Não usar a expectativa de renda do cliente como prova de erro nem substituir cálculo validado ou pesquisa do regime específico.

## Prompt

Atue como advogado previdenciarista. Produza diagnóstico documentado do PBC e, somente se houver suporte jurídico e probatório, minuta revisional adequada. Todos os controles seguintes integram o comando e devem ser respeitados.

Dados: segurado/NB/espécie e regime efetivos; data de filiação e cumprimento dos requisitos; DER, DIB, DIP, primeiro recebimento e ciência das decisões, sem confundi-los; processo administrativo integral, carta e memória de concessão, CNIS completo, vínculos/remunerações por competência, provas de correção, pedidos/decisões anteriores e eventual ação/coisa julgada; valores concedidos e hipótese de divergência. Minimize dados pessoais. Não invente remunerações, datas, prova, jurisprudência ou índices.

1. Matriz temporal. Identifique a legislação de cada hipótese e direito adquirido, não apenas a data de concessão. Não universalize julho/1994, seleção de 80% ou média de 100%. Diferencie o regime histórico do art. 29 da Lei 8.213, a transição do art. 3º da Lei 9.876/1999 e seus divisores, e a EC 103/2019, especialmente arts. 3º e 26, com exceções e vigência. Benefícios e períodos anteriores, segurado especial, RPPS e acordos internacionais exigem pesquisa própria; salários estrangeiros não são automaticamente importados para o PBC brasileiro. Separe média, fator previdenciário quando cabível, coeficiente e limites da RMI.
2. Auditoria por competência. Confronte CNIS, memória e prova contemporânea; classifique omissão, duplicidade, remuneração incorreta, teto, contribuição insuficiente ou indicador pendente. Não trate ausência de registro como inexistência do vínculo nem obrigação de recolher do empregado como universal. Distinga prova do vínculo, tempo, carência e salário. Verifique atualização mensal dos salários segundo o art. 29-B e tabelas oficiais pertinentes, sem confundi-la com correção dos atrasados. Para atividades concomitantes, examine art. 32 e Tema 1.070/STJ, inclusive recorte posterior à Lei 9.876 e aposentadorias, teto e exceções; não transplante a tese a qualquer espécie ou época sem fonte específica.
3. Média e divisor. Reconstitua o universo de contribuições e o critério legal de seleção; não exclua salários baixos ou inclua outros apenas para obter vantagem. Examine, quando incidentes, divisor histórico do art. 3º, § 2º, da Lei 9.876 e art. 135-A da Lei 8.213, incluído pela Lei 14.331/2022: segurado filiado até julho/1994, divisor mínimo de 108 meses nas aposentadorias, exceto incapacidade permanente. Confirme incidência temporal, direito adquirido e regras complementares antes de aplicar; a Lei 14.331 foi publicada em 05/05/2022 e vigora na publicação. O descarte do art. 26, § 6º, da EC 103 depende da manutenção dos requisitos e impede reutilização do tempo excluído para as finalidades legais. Não confunda descarte, seleção histórica dos 80% e retirada de remuneração errada. Compare cenários reproduzíveis com fontes, fórmula, arredondamentos, divisor e limites, inclusive resultado neutro ou desfavorável; sem dados/tabelas essenciais, entregue lista de lacunas, não valor supostamente correto.
4. Revisão da vida toda. Consulte a tese atual do Tema 1.102/STF, decisões das ADIs 2.110/2.111 e modulação aplicável. Não use a tese favorável superada nem situe o desfecho como improcedência em 2023. Não transforme a proteção de pagamentos anteriores ou encargos em autorização para nova revisão. Havendo processo ou pagamentos abrangidos, coteje decisões integrais, marcos e efeitos antes de concluir; não impeça a análise de outras regras históricas legítimas de PBC apenas por envolverem período anterior a julho/1994.
5. Admissibilidade e efeitos. Separe decadência da revisão do ato concessório, prescrição de parcelas e outros objetos. Não conte dez anos automaticamente da DIP nem use o parágrafo único do art. 103 como fundamento da decadência. Reconstrua o marco a partir do primeiro recebimento/decisões e natureza da pretensão, com art. 103, controle constitucional da ADI 6.096 e precedentes pertinentes, inclusive Tema 975/STJ; a Súmula 85 não afasta universalmente a decadência ou resolve toda prescrição. Para interesse de agir, fatos/provas novos e efeitos financeiros, coteje Temas 350/STF e 1.124/STJ, inclusive embargos e efeitos atuais. Sem fontes decisivas ou datas, não conclua tempestividade, dispensa de requerimento ou termo dos atrasados.
6. Resultado e eventual peça. Entregue quadro de achados/provas/contraprovas, regra por período, memória auditável ou pendências, risco de redução e conclusão inclusive sem erro demonstrado. Minuta somente após resolver lacunas essenciais de cálculo, regime, prazo e via; escolha competência/rito e pedidos proporcionais ao achado. Tutela exige seus requisitos concretos, não é consequência automática de divergência de RMI. Reajustes, atualização/juros dos atrasados, honorários e requisição exigem fontes temporais próprias, inclusive ECs pertinentes, não mera extensão do índice de atualização dos salários. Cite somente fontes efetivamente verificadas, distinguindo tese/ementa de inteiro teor e compilação de norma vigente. Não gere protocolo ou transmissão de documentos sem autorização.

## Dicas

• Obtenha memória de cálculo e processo administrativo, não apenas CNIS ou valor esperado. Identifique espécie real sem reproduzir códigos trocados.
• A regra depende do direito e de sua época: 80%, 100%, julho/1994, divisor e coeficiente não são universais. Art. 135-A foi incluído pela Lei 14.331/2022, não pela Lei 14.233.
• Salários concomitantes, teto e atualização do PBC exigem cotejo específico; atualização dos salários não equivale à dos atrasados.
• Registre a tese atual do Tema 1.102 e a modulação, sem promessa de revisão da vida toda. Dez anos não se contam indistintamente da DIP; confira art. 103, ADI 6.096 e Tema 975 conforme o objeto.
• Sem tabelas, prova ou decisão essencial, limite a entrega ao diagnóstico e diligências. Este roteiro não certifica cálculo, IN 128/RPS integrais, acordos internacionais, todos julgados ou viabilidade concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
