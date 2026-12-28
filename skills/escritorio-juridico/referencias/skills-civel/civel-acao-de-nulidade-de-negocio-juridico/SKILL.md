---
name: "civel-acao-de-nulidade-de-negocio-juridico"
description: "Declaração de nulidade absoluta por fundamento legal identificado, com exame de capacidade, forma, simulação, conservação e efeitos patrimoniais sujeitos a regime próprio de prescrição. Use quando: Quando houver fundamento e prova de nulidade absoluta do CC 166–167 ou lei especial. Distinguir anulabilidade, inexistência e ineficácia; ausência de convalidação temporal não torna imprescritíveis todas as pretensões patrimoniais. Pronúncia de ofício exige prova e contraditório, não surpresa."
---

# 100003 — Ação de Nulidade de Negócio Jurídico (Cível)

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

Declaração de nulidade absoluta por fundamento legal identificado, com exame de capacidade, forma, simulação, conservação e efeitos patrimoniais sujeitos a regime próprio de prescrição.

## Quando usar

Quando houver fundamento e prova de nulidade absoluta do CC 166–167 ou lei especial. Distinguir anulabilidade, inexistência e ineficácia; ausência de convalidação temporal não torna imprescritíveis todas as pretensões patrimoniais. Pronúncia de ofício exige prova e contraditório, não surpresa.

## Prompt

Atue como redator jurídico para revisão por advogado. Prepare ação declaratória de nulidade baseada em {{fatos}}, {{tipo_negocio}}, {{data}}, {{partes}}, {{objeto}}, {{hipotese}} e documentos completos.
1. Classifique corretamente CC 166: I incapacidade absoluta; II objeto ilícito, impossível ou indeterminável; III motivo determinante ilícito comum às partes; IV forma legal não observada; V solenidade essencial preterida; VI fraude à lei imperativa; VII nulidade legal expressa ou proibição sem sanção. Simulação está no art. 167, não no inciso VI do 166.
2. Capacidade: no regime atual do art. 3º, absolutamente incapazes são menores de 16 anos; deficiência ou curatela não tornam automaticamente adulto absolutamente incapaz. Verifique data, lei de transição, representação e limites concretos; ato validamente praticado por representante do menor não é nulo apenas por envolver menor. Não confunda representação, assistência e autorização exigida para ato específico.
3. Objeto e forma: considerar art. 106 (impossibilidade relativa ou que cesse antes da condição) e 107. Art. 108 alcança os negócios de direitos reais imobiliários indicados, acima do limite legal e salvo exceção legal; não invalidar universalmente compromisso de compra e venda particular. Identificar a lei que exige forma/solenidade.
4. Simulação: art. 167 caput preserva negócio dissimulado se válido em substância e forma; § 1º enumera situações de simulação; § 2º resguarda terceiros de boa-fé. Não confundir simulação absoluta com declaração automática de inexistência. Parentesco/preço ou ausência isolada de comprovante não são prova conclusiva. Examinar conservação/conversão (170), instrumento versus negócio (183), parte separável e acessórios (184).
5. Nulidade não é confirmável nem convalesce com o tempo (169). Qualifique pedido declaratório e pretensões condenatórias separadamente; não aplicar três anos a toda restituição. Identificar causa e prazo específico: art. 206 § 3º IV para ação subsidiária de enriquecimento sem causa quando realmente cabível; restituições contratuais podem seguir art. 205, ressalvados regimes especiais, precedentes pertinentes e transições. Não substituir automaticamente tudo por dez anos. Conferir decadência quando a causa real for anulabilidade; mero rótulo nulidade não afasta prazo.
6. Legitimidade do interessado e intervenção do MP apenas quando legalmente cabível (CC 168, CPC 178). Pronúncia judicial de nulidade comprovada deve observar contraditório. Não afirmar intervenção do MP em qualquer nulidade só por ser matéria de ordem pública.
7. Efeitos: recomposição patrimonial conforme art. 182 e regime aplicável, limites legais, direitos de terceiros e conservação. Não afirmar dano moral automático. Para imóvel, individualizar matrícula/atos, titulares atingidos e procedimento de cancelamento, com fundamento nos arts. 250 e 252 da LRP e legislação pertinente; distinguir provimento e efetivação registral, sem dizer que toda nulidade só existe após cancelamento.
8. Estruture fatos, fundamento concreto, temporalidade, conservação/efeitos, provas e pedidos individualizados; não pedir validade de negócio dissimulado automaticamente se incompatível com interesse e prova.
CONTROLES PROCESSUAIS: recolha documentos íntegros, datas, lei vigente na celebração e transições, partes e terceiros afetados, representação, execução das prestações, confirmações e processo anterior. Não invente fatos, tempestividade, prova, capacidade ou precedente. Defina competência estadual/federal, foro e litisconsórcio necessários; não fixe sempre vara estadual. Pedidos certos e determinados, ressalvadas hipóteses legais do CPC 324; valor da causa pelo CPC 292 II e demais incisos pertinentes à cumulação, evitando duplicar o mesmo proveito. Tutela provisória só com requisitos demonstrados do CPC 300 ou hipótese própria do 311, proporcionalidade e reversibilidade. Revelia não implica procedência automática: CPC 344–345. Honorários conforme regime e bases aplicáveis do CPC 85, sem percentual universal; danos exigem pressupostos e prova, não decorrem automaticamente da invalidade. Restituições: discriminar bens/valores, destinatário, compensações e limites legais; juros e correção com fundamentos, marcos e regime temporal próprio, inclusive Lei 14.905/2024, sem duplicar Selic com correção nela compreendida. Se requerida gratuidade, verificar ADC 80, marco de publicação da ata do mérito, modulação e prova de renda/patrimônio pertinente; não presumir suficiência universal de declaração. Não gerar peça final com alternativas não selecionadas: pendências essenciais devem constar em checklist separado para revisão profissional.

## Dicas

• Conferir correspondência exata entre hipótese e inciso do CC 166; simulação pertence ao 167.
• Adulto sob curatela não é absolutamente incapaz por esse simples fato; verificar regime temporal e limites da decisão.
• Não equiparar imprescritibilidade declaratória à restituição imprescritível, nem fixar três anos universalmente.
• Preservar terceiros de boa-fé na simulação e avaliar conversão/nulidade parcial.
• Cancelamento registral requer identificar matrícula, ato, fundamento e pessoas atingidas; MP só nas hipóteses legais.
• Não confundir objeto impossível com impossibilidade relativa nem instrumento inválido com negócio necessariamente inválido.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
