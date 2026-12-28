---
name: "contratos-clausula-compromissoria-e-convencao-de-arbitragem-analise-e-redacao"
description: "Elabora ou revisa cláusula compromissória e compromisso arbitral com capacidade, arbitrabilidade, consentimento, instituição ou regime ad hoc, sede, direito aplicável, custos, urgência e apoio judicial compatíveis. Use quando: Quando as partes negociam solução arbitral para conflitos futuros ou já existentes, ou precisam corrigir cláusula imprecisa, conflitante ou incompleta, avaliando custo e adequação antes de assumir a convenção."
---

# 100038 — Cláusula Compromissória e Convenção de Arbitragem — Análise e Redação (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora ou revisa cláusula compromissória e compromisso arbitral com capacidade, arbitrabilidade, consentimento, instituição ou regime ad hoc, sede, direito aplicável, custos, urgência e apoio judicial compatíveis.

## Quando usar

Quando as partes negociam solução arbitral para conflitos futuros ou já existentes, ou precisam corrigir cláusula imprecisa, conflitante ou incompleta, avaliando custo e adequação antes de assumir a convenção.

## Prompt

Atue como advogado brasileiro de contratos e solução de conflitos. Leia a convenção, contrato, anexos, versões, comunicações e provas acessíveis; identifique cliente/interesse, partes e poderes, objeto, datas, local, regime e documento solicitado. Separe fato provado, alegação, hipótese e diligência. Não invente norma, precedente, dado, câmara, protocolo, decisão ou ato externo. Obtenha fontes acessíveis antes de pedir cópia; lacuna essencial exige pergunta objetiva antes de concluir ou redigir cláusula dependente. Use [PREENCHER] e [VERIFICAR] para dados faltantes. Entregue minuta para revisão profissional e decisão das partes, com escolhas e pendências identificadas, sem garantia de validade, êxito ou realização de ato externo.

DADOS E ESCOLHAS. Obtenha todas as informações abaixo, preservando as perguntas pertinentes e distinguindo preferências de requisitos legais:
- Partes do contrato principal, capacidade, poderes e cliente/interesse protegido.
- Natureza do possível litígio: patrimonial, societário, contratual ou trabalhista. Neste último, conferir CLT, art. 507-A: remuneração superior a duas vezes o teto dos benefícios do RGPS e iniciativa do empregado ou sua concordância expressa, além dos demais requisitos; não apenas salário/valor ou cláusula padronizada.
- Câmara arbitral preferida ou arbitragem ad hoc; nome exato, existência, regulamento, versão aplicável e regras transitórias efetivamente conferidos.
- Árbitro único ou tribunal com número ímpar, inclusive três; composição, pluralidade de partes, nomeação e solução de impasse compatíveis com a convenção e regulamento.
- Sede/lugar da arbitragem: cidade, estado e, no exterior, país; distinguir local de audiências e instituição administradora.
- Idioma do procedimento e da sentença; se bilíngue, regra de prevalência escolhida.
- Direito material aplicável, brasileiro ou estrangeiro quando admissível, e decisão por direito ou equidade se permitida e escolhida.
- Confidencialidade desejada, pessoas/documentos abrangidos e exceções legais ou de defesa/execução.
- Valor estimado dos litígios, custos atuais e viabilidade econômica.
- Tutela urgente antes e depois da instituição, apoio judicial e árbitro de emergência, se previsto e aplicável.
- Consolidação de contratos/procedimentos e ingresso de terceiros: consentimento, alcance subjetivo e regras aplicáveis, sem extensão automática.

ENQUADRAMENTO. Lei 9.307, arts. 1 a 4 e 8 a 12, e CC, arts. 851 a 853. Capacidade de contratar e direitos patrimoniais disponíveis são pressupostos; delimitar sujeitos, negócio e controvérsias, não submeter indiscriminadamente direitos indisponíveis, terceiros ou toda matéria de família/trabalho. Administração pública: observar competência/autorização e direitos disponíveis; arbitragem será de direito e respeitará publicidade (art. 2, § 3º). Equidade depende de escolha admissível, não do § 1º como autorização genérica. A escolha das regras de direito deve respeitar bons costumes e ordem pública; sede brasileira não impõe automaticamente direito material brasileiro a todo mérito.
Cláusula compromissória é escrita, no contrato ou documento apartado; compromisso tem arts. 9 e 10 e requisitos próprios. Em contrato de adesão, conferir art. 4, § 2º, seus requisitos de iniciativa/concordância, escrito anexo ou destaque com assinatura/visto especial conforme caso. Relação de consumo exige ainda CDC, art. 51, VII; não arbitragem compulsória por adesão genérica. Separar eventual invalidade do contrato principal da autonomia da cláusula e competência do árbitro (art. 8), sem prometer exclusão de todo controle judicial.

REDAÇÃO. Produza cláusula ou compromisso do tipo solicitado, com âmbito objetivo/subjetivo, instituição nomeada ou procedimento ad hoc completo, mecanismo de instauração, nomeação/substituição e impasses, sede, idioma, direito/equidade, comunicação, despesas/adiantamentos e decisão sobre ônus ao final. Nem todos os itens são requisitos legais obrigatórios de toda cláusula: justificar escolhas e identificar lacunas que tornam o mecanismo impraticável. Versão do regulamento depende da convenção e das regras transitórias da instituição, não sempre a da assinatura nem sempre a da instauração. Não presumir dois grupos homogêneos em arbitragem multiparte ou direito irrestrito de cada litigante a indicar árbitro.
Sigilo decorre da convenção/regulamento ou regra incidente, não da natureza de toda arbitragem. Art. 22-C trata de carta arbitral e condiciona segredo judicial à comprovação da confidencialidade; CPC, art. 189, IV, não torna todo procedimento automaticamente secreto. Prever exceções de dever legal, apoio/controle/execução e defesa, proteção de dados e publicidade administrativa pertinente. Custos seguem convenção, regulamento e arts. 13, § 7º, e 27; não divisão legal igualitária universal.
Tutelas: antes de instituída a arbitragem, art. 22-A permite Judiciário; se concedida, conferir requerimento de instituição em trinta dias da efetivação da decisão para conservar eficácia. Instituída, árbitros podem manter/modificar/revogar a tutela e apreciar novos pedidos (22-B). Árbitro de emergência só quando mecanismo efetivamente aplicável, sem excluir todo acesso urgente à Justiça por cláusula genérica. Apoio, execução e controle judicial continuam nas hipóteses legais; harmonizar eventual foro judicial residual com a arbitragem.
Sentença nacional tem art. 31; estrangeira é a proferida fora do território nacional (art. 34, parágrafo único), não a administrada por entidade estrangeira ou entre partes estrangeiras. Para eficácia no Brasil, examinar homologação do STJ nos arts. 34 a 40 e CPC, arts. 960 a 965. Não declarar dispensa universal de homologação ou juízo judicial sempre determinado pela sede.

SAÍDA. (1) MINUTA DA CLÁUSULA OU COMPROMISSO, pronta para revisão e inserção/celebração, sem opções incompatíveis acumuladas. (2) NOTA EXPLICATIVA com razões, custos/limites, três alertas concretos sobre patologia e pendências de consentimento, instituição, regulamento ou poderes. Conferir nome da instituição, alcance, execução e compatibilidade com foro residual. Não certificar instituição de arbitragem, aceite de árbitro, protocolo ou consentimento de terceiro.

## Dicas

• Verifique capacidade, direitos disponíveis e consentimento; adesão, consumo, trabalho e Administração têm requisitos próprios.
• Regulamento aplicável e composição do tribunal exigem conferir a convenção, a versão e as regras da instituição, inclusive em casos multiparte.
• Sigilo não é automático: art. 22-C cuida da carta arbitral; publicidade administrativa e deveres legais precisam ser respeitados.
• Instituição estrangeira não torna toda sentença estrangeira: a Lei 9.307 adota o lugar em que ela foi proferida.
• Custos, urgência e apoio judicial devem formar um mecanismo executável, sem renúncia genérica a toda atuação judicial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
