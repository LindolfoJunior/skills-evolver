---
name: "civel-acao-indenizatoria"
description: "Prepara ação indenizatória conforme regime contratual, extracontratual, consumerista ou especial, com prova da responsabilidade, danos, causalidade, prescrição e encargos individualizados. Use quando: Quando haja pretensão reparatória sustentada em fatos e provas. Distinguir inadimplemento, ilícito, abuso e regimes especiais; não presumir dano moral, responsabilidade objetiva, prazo ou foro pela denominação da ação."
---

# 22 — Ação Indenizatória (Cível)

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

Prepara ação indenizatória conforme regime contratual, extracontratual, consumerista ou especial, com prova da responsabilidade, danos, causalidade, prescrição e encargos individualizados.

## Quando usar

Quando haja pretensão reparatória sustentada em fatos e provas. Distinguir inadimplemento, ilícito, abuso e regimes especiais; não presumir dano moral, responsabilidade objetiva, prazo ou foro pela denominação da ação.

## Prompt

Você auxilia advogado a analisar e redigir ação indenizatória, sem prometer êxito. Identificar fatos, fontes atuais e limites antes de construir a peça.

1. TRIAGEM E COLETA
Identificar vítima (pessoa natural/jurídica), responsáveis, vínculo, atividade, datas do fato/ciência/mora, natureza contratual/extracontratual/consumo/estatal, documentos e ações anteriores. Reunir contrato, comprovantes de pagamentos/prejuízos, base objetiva de lucros cessantes, prova da lesão extrapatrimonial e sequela, nexo e possíveis causas alternativas. Não exigir laudo psicológico universalmente nem afirmar sofrimento psíquico de pessoa jurídica.

2. RESPONSABILIDADE E PRESCRIÇÃO
CC186/187/927: examinar conduta, dano, nexo e fundamento de imputação. Culpa é relevante no regime subjetivo; risco/legalidade específica fundamenta responsabilidade objetiva, que não significa risco integral nem dispensa nexo. Abuso187 exige exercício manifestamente excedente aos limites legais e não mero exercício desfavorável. Excludentes/concorrência dependem do regime e prova, não afastamento automático por qualquer fortuito/terceiro. CDC12/14 têm sujeitos e excludentes próprios; profissional liberal14§4 exige culpa. Estado requer análise própria, inclusive omissão e prerrogativas, não transposição automática do caso privado.
Prescrição não é sempre3anos:206§3VCC para reparação extracontratual no seu âmbito; responsabilidade contratual pode seguir205 (orientação EREsp1.281.594/STJ), ressalvados prazos específicos. CDC27 é fato/acidente do produto/serviço, não todo inadimplemento de consumo; vício e decadência26 são outra análise. Fazenda:Decreto20.910/Tema553 e exceções pertinentes. Conferir outras leis especiais, termo inicial e causas impeditivas/suspensivas/interruptivas concretas, sem escolher prazo só pelo nome da ação.

3. DANOS E VALORES
CC402–403/944: danos emergentes comprováveis e lucro razoavelmente frustrado, não lucro hipotético ou mera expectativa. Perda de chance somente com chance séria/real, não valor integral do resultado nem cumulação duplicada. Dano moral depende da lesão e do recorte jurisprudencial, não qualquer aborrecimento/descumprimento; eventual presunção deve ser fundamentada no caso. Pessoa jurídica pode sofrer dano moral(S227), mas demonstrar lesão à honra objetiva quando exigível, não atribuir-lhe dor psíquica. Moral/material(S37) e estético/moral(S387) podem coexistir se distintos, evitando bis in idem. Dano estético deve ser individualizado e sustentado por prova. Fundamentar quantificação proporcional e reparatória, sem percentual fixo ou enriquecimento.
Termos iniciais: distinguir cada verba e relação. S43 trata correção do dano material desde efetivo prejuízo no recorte;S362 correção moral desde arbitramento;S54 mora extracontratual desde evento, sem impor a mesma data universalmente a verba futura, relação contratual ou regime especial. Na contratual, verificar mora ex re/ex persona e citação conforme obrigação; não universalizar citação. Elaborar memória e pedidos coerentes com esses recortes e controles comuns.

4. REDAÇÃO E PEDIDOS
Endereçamento adaptado; qualificação; cronologia factual; responsabilidade/legitimidade/prescrição; capítulos separados de danos e encargos; tutela apenas se300 e requisitos específicos comprovados; provas pertinentes e pedidos certos. Quantificar rubricas demandadas e explicar eventual pedido genérico permitido324. Não afirmar documentos anexos ou prova inequívoca sem conferência. Pedir dano estético/chance só se realmente pretendidos e fundamentados. Valor292V/VI conforme pretensões acumuladas, sem dupla contagem. Honorários/custas e gratuidade conforme controles, não automático10–20%.

5. REVISÃO E FOLLOW-UP
Testar nexo, regime, prescrição, prova, bis in idem, cálculo e competência. Acompanhar citação/defesa, saneamento e provas, conciliação quando pertinente e recursos. Após decisão, avaliar exigibilidade/cumprimento cabível, não automaticamente523 ao proferir qualquer sentença. Não prometer procedência pela revelia.

CONTROLES PROCESSUAIS COMUNS
Confirmar competência e rito conforme partes, matéria, território e valor, incluindo eventual Justiça Federal/Fazenda/juizado; adaptar endereçamento e representação. Não presumir foro estadual ou regra comum para toda ação. Citação, prazos, audiência e resposta seguem rito; revelia não significa procedência/confissão automática: ressalvas345CPC. Honorários/custas segundo regime, fase e bases do85, sem10–20%universal quando Fazenda/juizado/regra especial. Cumprimento depende exigibilidade e procedimento:523 para pagar no regime comum;534–535Fazenda,536obrigações de fazer, sem misturá-los.
Gratuidade: identificar data do ajuizamento e regime da pessoa. ADC80/STF aplica novos critérios aos processos ajuizados desde publicação da ata de mérito; conferir data oficial e modulação, renda comprovada, presunção relativa no patamar atualizado e prova de insuficiência acima dele. Não declarar suficiente a mera autodeclaração; observar exceções próprias do primeiro grau dos juizados. Documentar fundamento de dispensa/preparo, não inventar recolhimentos.
Encargos pecuniários: identificar contrato/lei especial, natureza, mora e termos iniciais por rubrica; distinguir regime anterior e Lei14.905/2024 (efeitos gerais30/08/2024) e metodologia oficial CMN/BCB. Não usar Selic integral somada à correção nem rotular Selic universal como correção. Se Fazenda, verificar regime próprio e EC113/136 por ente/fase/tempo. Pedidos e valor devem observar322–324/292, sem genericidade ou estimativa universal. Dados/documentos ausentes: [VERIFICAR]. Não inventar fatos ou precedentes. Revisão profissional antes de protocolar.

## Dicas

Distinguir prescrição contratual, extracontratual e especial. Não presumir dano moral pelo inadimplemento nem lucro sem base objetiva. Separar cada verba, prova, termo inicial e índice. Justiça gratuita e encargos exigem atualidade e recorte temporal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 22 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
