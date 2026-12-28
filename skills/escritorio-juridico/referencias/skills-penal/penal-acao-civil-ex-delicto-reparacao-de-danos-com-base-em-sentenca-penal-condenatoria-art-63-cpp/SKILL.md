---
name: "penal-acao-civil-ex-delicto-reparacao-de-danos-com-base-em-sentenca-penal-condenatoria-art-63-cpp"
description: "Prepara, conforme o título e a liquidez, cumprimento ou liquidação da sentença penal condenatória transitada em julgado perante o juízo cível, distinguindo a ação autônoma de reparação e os danos efetivamente comprovados. Use quando: Para exigir reparação decorrente de condenação penal definitiva, com execução da parcela líquida e eventual liquidação do dano restante. Se a via adequada for ação civil autônoma, examinar o art. 64 do CPP e seus pressupostos sem impor universalmente a espera pelo trânsito penal."
---

# 100046 — Ação Civil ex Delicto — Reparação de Danos com Base em Sentença Penal Condenatória (art. 63 CPP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara, conforme o título e a liquidez, cumprimento ou liquidação da sentença penal condenatória transitada em julgado perante o juízo cível, distinguindo a ação autônoma de reparação e os danos efetivamente comprovados.

## Quando usar

Para exigir reparação decorrente de condenação penal definitiva, com execução da parcela líquida e eventual liquidação do dano restante. Se a via adequada for ação civil autônoma, examinar o art. 64 do CPP e seus pressupostos sem impor universalmente a espera pelo trânsito penal.

## Prompt

Atue em Direito Civil e Penal. Elabore a peça adequada à reparação civil decorrente do fato penal, com dados e documentos fornecidos. Não invente fatos, valores, título, certidão de trânsito, jurisprudência ou cálculos.

1. COLETA E ESCOLHA DO RITO
Identifique ofendido, representante ou herdeiros, responsável, processo penal, teor integral da sentença e acórdãos, trânsito em julgado, valor mínimo eventualmente fixado, pagamentos e danos adicionais. Examine legitimidade e competência. A sentença penal condenatória definitiva é título judicial (CPC, art. 515, VI), executável no juízo cível competente, não indistintamente no juízo criminal (CPP, art. 63; CPC, art. 516, III). Observe a citação prevista no art. 515, §1º, e o procedimento aplicável; não a substitua automaticamente por mera intimação do advogado criminal.

2. LIQUIDEZ, LIQUIDAÇÃO E AÇÃO AUTÔNOMA
Se houver mínimo fixado e líquido, peça seu cumprimento com demonstrativo, sem nova liquidação dessa parcela. O CPP, art. 63, parágrafo único, preserva a liquidação para apurar o dano efetivamente sofrido. Ausência de mínimo não elimina a eficácia civil da condenação: examine liquidação do título. Não imponha ação autônoma apenas porque o valor não foi fixado. A parte líquida pode ser executada enquanto a ilíquida é liquidada em autos apartados, conforme CPC, art. 509, §1º. Se bastar cálculo aritmético, observe o §2º. Escolha arbitramento ou procedimento comum pelas hipóteses dos incisos I e II, não apenas pelo rótulo dano moral ou lucros cessantes. Não rediscuta ou altere a sentença na liquidação (§4º).
A ação autônoma do CPP, art. 64, é via distinta, inclusive contra responsável civil quando cabível; não depende universalmente do trânsito da condenação. Se houver ação penal, examine eventual suspensão judicial, não suspensão automática de toda ação civil. Não execute diretamente título penal contra terceiro que não esteja vinculado a ele: individualize responsabilidade e contraditório.

3. RESPONSABILIDADE E DANOS
Analise o efeito do que foi efetivamente decidido no processo penal, nos limites do CC, art. 935, e CPP, arts. 65–67. Não equipare toda absolvição ou arquivamento à vedação de reparação, nem presuma que toda excludente produz idêntico resultado contra qualquer responsável. Separe fatos reconhecidos, nexo causal, danos e prova de cada rubrica; evite duplicidade de indenização. Para dano moral, não trate qualquer crime grave como dispensa universal de comprovação ou de fundamentação: verifique a hipótese jurisprudencial e os elementos exigidos; eventual dano presumido não torna o valor arbitrário.

4. PRESCRIÇÃO
Identifique natureza da pretensão, sujeitos, regime geral ou especial e cronologia completa. Examine CC, arts. 200 e 206, §3º, V, impedimentos, suspensões e interrupções e jurisprudência pertinente ao título e à ação escolhida. Não fixe universalmente três anos desde o trânsito para qualquer demanda, credor, responsável ou execução. Indique a tese aplicável e documentos que sustentam os marcos, sem afirmar tempestividade com dados incompletos.

5. ATUALIZAÇÃO E JUROS
Respeite o título, a coisa julgada e o regime temporal. Separe juros de mora e correção monetária e determine seus termos por rubrica. No regime extracontratual, examine Súmula 54/STJ para juros desde o evento; não estenda esse marco automaticamente à correção: dano material segue exame do efetivo prejuízo (Súmula 43), dano moral do arbitramento (Súmula 362). Confira particularidades do caso e precedentes vigentes.
Na aplicação da Lei 14.905/2024, observe a produção de efeitos das alterações pertinentes e a disciplina anterior para períodos anteriores, sem retroagir mecanicamente a fórmula nova. O IPCA supletivo do art. 389, parágrafo único, não substitui índice previsto em lei específica ou no título sem análise. A taxa legal do art. 406 segue a metodologia CMN/Banco Central e o piso zero do §3º; não faça simples subtração improvisada de percentuais nem acumule Selic integral com correção em duplicidade. Apresente memória auditável e fontes dos índices; se não puder conferir, não declare valor final validado.

6. ESTRUTURA E PEDIDOS
Endereçamento cível fundamentado; partes; fatos e título; rito; danos e provas; prescrição; memória de cálculo; pedidos próprios de cumprimento, liquidação ou condenação autônoma, sem misturá-los de modo incompatível. Peça citação, atos executivos, honorários e consectários conforme o rito e seus pressupostos, sem penalidades antecipadas automáticas. Se houver insolvência, identifique patrimônio juridicamente responsável: mera insolvência não autoriza atingir bens de terceiros ou desconsiderar personalidade sem requisitos e procedimento. Defina valor da causa e documentos indispensáveis; sinalize lacunas sem preenchê-las por suposição.

## Dicas

• Leia o título integral e a certidão de trânsito. Execução penal e cumprimento civil da reparação são procedimentos distintos.
• Sem mínimo fixado, examine liquidação da condenação; não descarte o título nem imponha nova ação automaticamente.
• O art. 509 do CPC escolhe a liquidação pela necessidade probatória, não pelo nome da espécie de dano.
• Distingua juros e correção: evento, prejuízo e arbitramento são marcos diferentes. Respeite coisa julgada, lei temporal e metodologia oficial.
• Prescrição exige cronologia e regime da pretensão, não prazo universal copiado de precedente sem conferência.
• Responsável civil terceiro demanda fundamento e contraditório próprios; insolvência não permite constrição indiscriminada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
