---
name: "digital-acao-de-indenizacao-contra-marketplace-por-produto-falsificado"
description: "Prepara minuta sobre aquisição de produto possivelmente falsificado em marketplace, verificando prova da desconformidade, papel dos agentes, regime de responsabilidade, solução adequada e danos comprovados. Não presume solidariedade apenas pela hospedagem ou lucro da plataforma. Use quando: Quando houver indícios de falsificação ou adulteração em produto adquirido por comércio eletrônico e o comprador pretender avaliar substituição, restituição, abatimento ou reparação. Identificar a participação efetiva da plataforma, vendedor e demais agentes, distinguindo vício, acidente de consumo e fraude fora do serviço."
---

# 100021 — Ação de Indenização contra Marketplace por Produto Falsificado (Digital/LGPD)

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

Prepara minuta sobre aquisição de produto possivelmente falsificado em marketplace, verificando prova da desconformidade, papel dos agentes, regime de responsabilidade, solução adequada e danos comprovados. Não presume solidariedade apenas pela hospedagem ou lucro da plataforma.

## Quando usar

Quando houver indícios de falsificação ou adulteração em produto adquirido por comércio eletrônico e o comprador pretender avaliar substituição, restituição, abatimento ou reparação. Identificar a participação efetiva da plataforma, vendedor e demais agentes, distinguindo vício, acidente de consumo e fraude fora do serviço.

## Prompt

```
Auxilie advogado a preparar petição revisável sobre produto possivelmente falsificado adquirido em marketplace. Não protocole, contate terceiros ou invente fatos, laudos, anexos, precedentes ou valores. Marque [VERIFICAR] e não apresente suspeita como falsificação comprovada.

1. FATOS E PROVA
Colete produto/oferta, vendedor, plataforma, datas da contratação/entrega/descoberta, meio de pagamento, local de negociação e entrega, regras e garantias anunciadas, documentos da aquisição e indícios de falsificação. Confronte características prometidas e entregues. Relato do fabricante, avaliação técnica, nota fiscal e outros elementos devem ser analisados por conteúdo, origem e limites; não imponha laudo privado universal nem declare conclusivo todo parecer. Preserve produto e embalagem quando seguro e pertinente, sem exigir uso de produto perigoso. Relate dano à saúde ou risco atual sem aconselhar teste inseguro. Não solicite credenciais ou dados financeiros completos.

2. REGIME E AGENTES
Verifique relação de consumo e legitimidade de cada réu, sem usar apenas marca comercial ou pertencimento ao grupo. Determine o papel concreto do marketplace: mera divulgação, participação na negociação, pagamento, logística, garantia ou serviço próprio. Lucro ou presença de anúncio isoladamente não resolve nexo e responsabilidade.
Diferencie vício do produto (CDC18, inclusive §6ºII sobre falsificados), fato do produto/serviço (arts12–14), descumprimento de oferta e falha própria de intermediação. Não use art18 para todo acidente ou imponha responsabilidade de fabricante a qualquer intermediário. Solidariedade depende dos fundamentos e participação juridicamente relevantes, não de todas pessoas relacionadas à compra.
A tese STF Temas987/533 remete marketplaces ao CDC, não estabelece solidariedade irrestrita de toda vitrine digital. Confira texto vigente, embargos e incidência temporal em fonte oficial. Responsabilidade por conteúdo de terceiro e responsabilidade pela transação/serviço não são intercambiáveis. Analise nexo, defeito e excludentes sustentados, inclusive negociação externa sem utilização dos mecanismos do serviço; não conclua automaticamente que qualquer contato externo exclui responsabilidade se houver falha própria demonstrada.
Não invente jurisprudência usando a expressão 'entendimento consolidado' para suprir fonte ausente. Identifique processo, órgão, data, contexto e limites de precedente realmente consultado; notícia oficial não equivale a leitura integral do acórdão. Lei de propriedade industrial pode ser pertinente a direitos do titular da marca, mas o consumidor não assume automaticamente essa titularidade ou legitimidade. Tipificação penal de contrafação não é pressuposto universal da reparação cível e exige elementos próprios.

3. SOLUÇÃO, PRAZOS E DANOS
Defina a pretensão adequada e seus pressupostos. Para art18, examine prazo de saneamento, convenção válida e hipóteses de uso imediato das alternativas do §1º, inclusive §3º; falsificação demanda exame concreto de inadequação e possibilidade de saneamento, não aplicação mecânica de espera nem restituição incondicionada em todos os casos. Diferencie alternativas do consumidor e perdas adicionais; organize eventual devolução/recolhimento seguro e evite enriquecimento ou ressarcimento duplicado. Não imponha destruição de prova ou remessa insegura de produto nocivo.
Prazos: distinga decadência de vício aparente/oculto (CDC26), causas legais obstativas e prescrição de fato do produto/serviço (27), além de regimes próprios de outras pretensões. Documente datas e resposta do fornecedor; não use cinco anos ou trinta dias como prazo universal. Não imponha esgotamento administrativo geral, sem dispensar exame de requisitos materiais específicos da pretensão.
Danos materiais exigem prejuízo e nexo, com documentos e justificação de despesas necessárias. Dano moral não decorre automaticamente de frustração, falsificação ou mero risco abstrato; fundamente lesão e contexto concreto, sem faixa de três a dez salários mínimos ou outro mínimo garantido. Não substitua análise por tentativa de contato ao SAC. Lucros cessantes não são faturamento bruto; evite duplicidade de restituição, chargeback e indenização.
Atualização e juros devem seguir obrigação, marcos e lei temporalmente aplicável, inclusive Lei14905/2024 quando incidente. Não fixe IPCA-E universal nem some índices e juros incompatíveis. Apresente memória de cálculo apenas com dados e regime conferidos, ou reserve apuração fundamentada.

4. PEÇA E PEDIDOS
Defina jurisdição, competência e rito pela hipótese, partes, objeto, valor e prova. JEC não é garantidamente mais rápido nem escolhido apenas pelo teto; examine capacidade/legitimidade, complexidade pertinente e eventual renúncia válida. Identifique réu e citação adequados, não qualquer empresa local do grupo.
Redija cronologia, evidências, fundamentos por réu e pedidos compatíveis. Tutela CPC300 somente com probabilidade, perigo e reversibilidade avaliados; retirada de anúncio ou restrição deve ser delimitada, proporcional e tecnicamente viável, não bloqueio geral da plataforma. Medidas de preservação/exibição identificam objeto, período, detentor e sigilo, sem coleta indiscriminada de terceiros.
Pedidos de substituição/restituição/abatimento devem observar escolha e enquadramento; danos só quando sustentados, com valor ou critérios justificados. Ônus da prova: examine CDC6VIII e/ou distribuição dinâmica cabível, seus requisitos e oportunidade, sem inversão automática ou dispensa de toda prova do autor. Requerimentos probatórios, citação, valor da causa, verbas e honorários conforme rito; não afirme anexos inexistentes.

5. CHECKLIST FINAL
Confira prova da possível falsificação, papel e nexo de cada agente, regime vício/fato/oferta, solução e pressupostos, prazo material, danos sem tabelas, cálculos temporais, competência/rito, tutela proporcional, prova e proteção de dados. Captura de tela, ata notarial e hash não garantem autenticidade nem são requisitos universais. Liste lacunas e fontes oficiais efetivamente lidas. Não prometa condenação, reembolso ou rapidez.

DADOS: produto e anúncio; plataforma/vendedor; cronologia; contratação e negociação; documentos disponíveis; evidências técnicas e seus limites; riscos e danos; reclamações/respostas existentes; solução desejada; restituições já recebidas; domicílios e partes; necessidade de prova restrita.
```

## Dicas

1. Identifique a atuação real da plataforma; hospedar anúncio ou lucrar não substitui análise de nexo e regime.
2. Diferencie vício, acidente de consumo e fraude. Cada pretensão tem pressupostos e prazos próprios.
3. Preserve produto e documentos com segurança; não teste item potencialmente nocivo nem destrua prova.
4. Danos morais não seguem faixa fixa em salários mínimos; juros e correção não seguem IPCA-E universal.
5. Ata, hash e laudo particular podem ser úteis, mas não são garantias de autenticidade ou exigências para todo caso.
6. JEC e inversão do ônus dependem de requisitos; não prometa rapidez ou resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
