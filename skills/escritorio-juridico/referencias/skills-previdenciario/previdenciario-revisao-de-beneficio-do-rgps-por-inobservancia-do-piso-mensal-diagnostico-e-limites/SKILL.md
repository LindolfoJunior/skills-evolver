---
name: "previdenciario-revisao-de-beneficio-do-rgps-por-inobservancia-do-piso-mensal-diagnostico-e-limites"
description: "Verifica possível desrespeito ao piso mensal dos benefícios substitutivos da renda do trabalho, separando salário-de-benefício, renda mensal, cota, desconto e pagamento parcial. Não presume erro, decadência afastada ou direito de todo beneficiário a crédito líquido de um salário mínimo. Use quando: Quando carta, memória e histórico de créditos indicarem renda inferior ao piso aparentemente aplicável. Antes da revisão, identificar espécie, competência, integralidade do mês, rateio, descontos, acumulação e eventual acordo internacional."
---

# 100037 — Revisão de Benefício do RGPS por Inobservância do Piso Mensal — Diagnóstico e Limites (Previdenciário)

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

Verifica possível desrespeito ao piso mensal dos benefícios substitutivos da renda do trabalho, separando salário-de-benefício, renda mensal, cota, desconto e pagamento parcial. Não presume erro, decadência afastada ou direito de todo beneficiário a crédito líquido de um salário mínimo.

## Quando usar

Quando carta, memória e histórico de créditos indicarem renda inferior ao piso aparentemente aplicável. Antes da revisão, identificar espécie, competência, integralidade do mês, rateio, descontos, acumulação e eventual acordo internacional.

## Prompt

Atue como advogado previdenciarista. Investigue eventual inobservância do piso mensal de benefício do RGPS, sem presumir erro ou pedido procedente. Todos os controles seguintes integram o comando.

Dados: espécie/NB/regime, DIB/DER/primeiro recebimento e decisões, carta e memória, salário-de-benefício, coeficiente, renda mensal bruta, líquido e rubricas, histórico de competências/dias pagos, descontos e autorizações, dependentes/cotas, benefícios acumulados, residência e eventual totalização internacional. Identifique lei e salário mínimo de cada competência por ato oficial, sem valores de memória. Minimize dados pessoais e não invente documentação ou cálculo.

1. Fundamento correto. Examine CF art. 201, §§ 2º e 4º, e Lei 8.213 arts. 29, § 2º, 33 e 41-A nos respectivos âmbitos. O art. 29, § 5º, trata de período em benefício por incapacidade no PBC; não é o fundamento geral da garantia de piso da renda mensal. Não confunda salário-de-benefício, coeficiente, renda devida e crédito bancário. A garantia diz respeito ao benefício substitutivo do salário de contribuição ou rendimento do trabalho, não a toda verba paga pelo INSS.
2. Triagem da diferença. Auxílio-acidente de natureza indenizatória e salário-família não recebem automaticamente a garantia do piso integral. Verifique proporcionalidade de competência inicial/final, cota individual de pensão versus benefício global, descontos, pagamentos parciais e regras de acumulação: crédito abaixo do mínimo não demonstra por si renda ilegal. Analise legalidade de cada rubrica e regime sem convalidar desconto pelo simples fato de constar no extrato. Pensão e acumulação exigem data do fato gerador, EC 103 arts. 23–24, regras de rateio e fontes específicas; não assegure um salário mínimo por dependente ou por parcela sem cotejo. BPC e regimes próprios precisam de análise normativa própria, não transposição deste roteiro RGPS.
3. Acordos internacionais. A totalização pode gerar prestação proporcional; não universalize a garantia ou a exceção sem o acordo e atos aplicáveis. No Tema 262/TNU, relativo a Brasil/Portugal, a tese admite valor brasileiro inferior ao mínimo se a soma dos benefícios devidos alcançar o piso; prevê complementação pelo INSS para residentes no Brasil enquanto não adquirido o benefício português ou quando a soma não alcançar o mínimo. Não estenda essa solução a outros países/residências por analogia automática. Exija texto vigente do acordo, alterações, decisões essenciais e prova dos benefícios antes de concluir ou calcular; ficha de tese não certifica toda operacionalização internacional.
4. Reajuste e piso. Se a garantia incidir, compare a renda mensal efetivamente devida e o mínimo da respectiva competência, não a renda atual com o mínimo antigo da DIB. Distinga elevação ao piso de reajuste de benefício acima dele: CF201§4 e art.41-A não asseguram manutenção universal do mesmo número de salários mínimos ou repasse integral de todo aumento do mínimo. Confira reajustes proporcionais, compensação legal e regime histórico. Não use diferença bancária líquida como atrasado bruto, nem faça duplicidade de rubricas.
5. Prazo e via. Identifique se há revisão do ato concessório, falta de reajuste/pagamento posterior, indeferimento ou outro objeto. O fundamento constitucional do piso não afasta automaticamente decadência. Coteje art.103, ADI6.096 e precedentes pertinentes, distinguindo prescrição de parcelas e decadência revisional e seus marcos comprovados; não conte tudo da DIB/DCI. Se discutidos prazos autônomos de decisão administrativa de revisão, verifique Tema1.370/STJ e alcance de eventual suspensão, sem inferir resultado onde não houver tese. Interesse de agir, provas novas e efeitos financeiros dependem das regras materiais e Temas350/STF e1.124/STJ/embargos quando pertinentes; não exija esgotamento universal. Sem fonte decisiva ou datas, suspenda a conclusão temporal e liste diligências.
6. Resultado e eventual peça. Apresente matriz espécie/garantia/competência/renda/rubricas/prova, achados e contraprovas, cálculo reproduzível ou lacunas. Admita inexistência de erro ou diferença justificável. Atualização monetária e juros dos atrasados dependem do período, fase e normas supervenientes, inclusive EC136; não perpetue Selic desde2021 nem confunda índice de reajuste do benefício com correção judicial. Sem atos/tabelas/decisões essenciais, não forneça quantum ou minuta conclusiva. Se cabível, selecione competência/rito e pedidos proporcionais, tutela apenas mediante requisitos concretos. Não protocole nem transmita dados sem autorização.

Saída: diagnóstico fundamentado e limitado às fontes verificadas, diligências, risco de inviabilidade, memória somente validada e minuta somente após resolver lacunas essenciais. Distinga tese/ementa de inteiro teor e norma histórica de vigente. Não prometa revisão pelo simples valor inferior ao mínimo.

## Dicas

• Compare bruto devido, cota e líquido bancário, não apenas o crédito. Pagamento parcial, rateio ou desconto demandam exame próprio.
• Art.29§5 não é a regra geral do piso mensal. A garantia do art.201§2 depende da natureza do benefício e do regime.
• Piso não significa indexação universal em número de salários mínimos. Reajuste ordinário e correção de atrasados são operações distintas.
• Não afaste decadência somente por invocar a Constituição. Classifique o objeto e pesquise precedentes e marcos atuais.
• Acordos internacionais, pensões, acumulação e descontos exigem fontes específicas. Este roteiro não certifica tais regimes integralmente, cálculo, caso ou viabilidade judicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
