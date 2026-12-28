---
name: "contratos-resilicao-unilateral-de-contrato-notificacao-e-efeitos"
description: "Redige denúncia/resilição unilateral permitida e analisa eficácia, aviso, investimentos, indenizações legais ou contratuais e transição, distinguindo saída imotivada de resolução por inadimplemento. Use quando: Quando uma parte pretende exercer faculdade válida de encerrar o vínculo sem imputar inadimplemento, inclusive antes do termo quando permitido, e precisa definir comunicação, custos e obrigações remanescentes."
---

# 100006 — Resilição Unilateral de Contrato — Notificação e Efeitos (Contratos)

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

Redige denúncia/resilição unilateral permitida e analisa eficácia, aviso, investimentos, indenizações legais ou contratuais e transição, distinguindo saída imotivada de resolução por inadimplemento.

## Quando usar

Quando uma parte pretende exercer faculdade válida de encerrar o vínculo sem imputar inadimplemento, inclusive antes do termo quando permitido, e precisa definir comunicação, custos e obrigações remanescentes.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato, anexos/aditivos, documentos de execução, comunicações e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Identifique cliente/papel, poderes e vontade, regime efetivo e normas especiais, consumo/adesão e eventual arbitragem. Separe fato provado, alegação, hipótese, alocação de risco e escolha negocial. Não invente cláusula, artigo, precedente, data, indicador, cálculo ou dado de cliente. Obtenha o que está acessível antes de pedir cópia; falta essencial exige pergunta objetiva antes da redação/conclusão dependente. Minuta exige revisão profissional e não comprova ciência, assinatura, envio, protocolo, execução ou resultado externo.

BASE COMUM. CC, arts. 187, 393/396/399, 421/421-A/422/423/424 e 472 a 480: diferencie impossibilidade e seus efeitos, mora/inadimplemento, recusa legítima de contraprestação, revisão, resolução e denúncia permitida. Art. 421-A presume paridade de modo afastável por elementos concretos e ressalva regimes especiais; alocação contratual importa, mas não valida toda renúncia ou cláusula por rótulo empresarial. Não presumir que dificuldade financeira, menor lucro, duração longa, pandemia, variação cambial, guerra ou decreto, por sua simples ocorrência, extinguem obrigação, autorizam descumprimento ou impõem revisão. Examine cronologia, risco assumido, nexo com a prestação, imputabilidade, efeitos efetivos e alternativas razoáveis. Obrigação anterior ao evento e mora já existente exigem tratamento próprio; não apague inadimplemento anterior automaticamente.

Suspensão de exigibilidade, exclusão de danos, prorrogação, adaptação e extinção são efeitos diferentes. Art. 393 não extingue por si toda obrigação, e fortuito interno/externo não é sinônimo universal de caso fortuito/força maior: o enquadramento depende do regime de responsabilidade e do risco da atividade. No consumo, conferir CDC, arts. 6º, V, 12/14/25/51, conforme espécie; não apresentar fortuito externo como texto literal do art. 14, § 3º, II, ou excluir responsabilidade legal por cláusula genérica. Dever de cooperação/mitigação deve ser proporcional, sem impor prova impossível ou comunicado em prazo fictício. Em contratos públicos/concessões e setores regulados, ler a disciplina atual específica antes de cláusula/pleito dependente; mecanismo privado não substitui regime imperativo.

DADOS. Obtenha contrato/versões, natureza efetiva e regime, partes e poderes, prazo e origem da faculdade de saída, pré-aviso/meio, execução, pagamentos/garantias, investimentos específicos e tempo de recuperação, motivo real e comportamento anterior, data pretendida e plano de transição, dados/PI/materiais, litígios e valores de acerto. Distinga prazo certo, indeterminado e renovação/conversão; não presumir permissão de sair em qualquer data ou que prazo certo só possa terminar por cláusula expressa, pois há faculdades legais especiais.

ANÁLISE. CC, art. 473, pressupõe casos em que a lei expressa/implicitamente permita denúncia e comunicação à contraparte, não direito universal de romper sem ônus. Se houve inadimplemento/justa causa, qualifique fundamento e efeitos próprios; não converter denúncia em acusação artificial para afastar indenização. O parágrafo único protege investimentos consideráveis, conforme natureza/vulto e prazo compatível, não apenas opção do juiz nem toda despesa operacional. Examine prova, autorização/expectativa, prazo já transcorrido, amortização possível e reaproveitamento, sem garantir recuperação de todo lucro futuro ou impor aviso eterno. REsp 1.874.358/SP distingue eficácia do aviso e recuperação de investimentos e admite reparação no contexto concreto quando a suspensão tempestiva não ocorreu; não estipula fórmula universal de indenização.

REGIMES E CUSTOS. Identifique contrato efetivo antes de concluir que a denúncia lícita não gera indenização: pode haver consequência legal mesmo sem cláusula e sem abuso. No serviço civil enquadrado no art. 593, examinar arts. 599/602/603 conforme prazo e causa; REsp 2.206.604/SP reconhece aplicação do art. 603 entre pessoas jurídicas na ruptura unilateral, imotivada e antecipada, sem exigir previsão expressa. Não transportar metade da remuneração remanescente a todo negócio chamado serviço ou cobrar junto toda pena por mesmo dano. Na agência/distribuição do CC, conferir arts. 710 a 721, inclusive aviso do 720; representação comercial da Lei 4.886 tem hipóteses/base próprias dos arts. 27/34 a 36. Locação, franquia, concessão, trabalho e setor público exigem disciplina própria antes do cálculo ou minuta dependente; autonomia não afasta lei imperativa.

INSTRUMENTO. Redija partes, identificação do contrato, faculdade/fundamento, comunicação inequívoca e meio adequado, data da ciência/contagem e termo final justificados, obrigações durante aviso e transição, liquidação discriminada, restituições/liberação de garantia condicionadas, continuidade necessária e obrigações sobreviventes válidas. Não prometer liberação de garantidor/registro ou quitação de saldo futuro sem ato próprio. Deveres legais ou cláusulas válidas podem sobreviver sem estar repetidos; não criar não concorrência nova por notificação unilateral. LGPD, arts. 15/16: delimitar devolução/eliminação e conservação legítima sem apagar prova/guarda legal nem declarar conformidade executada. Foro e conflito conforme pacto válido e CPC, art. 63, quando pertinente.

PARECER E VALIDAÇÃO. Em memorando separado, apresente hipótese, prova e base da faculdade, eficácia/aviso, investimentos e custos provados ou estimativas condicionadas, obrigações remanescentes e alternativas (aguardar prazo, negociar distrato, transição, via judicial cabível). Confira coerência das datas, meio/destinatário e prova, cálculo sem dupla reparação, comunicação versus resultado e pendências. Denúncia costuma operar para o futuro, mas acerto/prestações e efeitos dependem do regime; não declarar todo valor irrestituível ou inexistente dever de indenizar. Não realizar envio nem afirmar leitura humana por AR/e-mail.

## Dicas

• Faculdade de sair e efeitos financeiros são questões distintas; denúncia lícita pode ter indenização legal.
• Art. 603 pode alcançar PJ em serviço civil no recorte do REsp 2.206.604; não aplicar a todo serviço por rótulo.
• Aviso contratual precisa confrontar investimentos e regime especial; o art. 473 não prevê prazo universal.
• Prazo determinado pode ter faculdade legal de saída, com ônus próprios; não exigir sempre cláusula expressa.
• Comunicação não cria nova não concorrência, baixa de garantia ou quitação de pagamento futuro.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
