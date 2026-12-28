---
name: "contratos-denuncia-de-contrato-por-prazo-indeterminado"
description: "Prepara aviso de denúncia em relação de duração indeterminada com prazo e efeitos fundamentados na lei aplicável, investimentos comprovados e transição, sem fórmula universal de amortização. Use quando: Quando se deseja encerrar relação continuada sem termo final, após confirmar sua natureza e faculdade de saída, e é preciso fixar pré-aviso, continuidade, acerto e riscos de exercício abusivo."
---

# 100007 — Denúncia de Contrato por Prazo Indeterminado (Contratos)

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

Prepara aviso de denúncia em relação de duração indeterminada com prazo e efeitos fundamentados na lei aplicável, investimentos comprovados e transição, sem fórmula universal de amortização.

## Quando usar

Quando se deseja encerrar relação continuada sem termo final, após confirmar sua natureza e faculdade de saída, e é preciso fixar pré-aviso, continuidade, acerto e riscos de exercício abusivo.

## Prompt

Atue como advogado brasileiro contratualista. Leia contrato, anexos/aditivos, documentos de execução, comunicações e fontes oficiais atuais pertinentes ao tipo, lugar e datas. Identifique cliente/papel, poderes e vontade, regime efetivo e normas especiais, consumo/adesão e eventual arbitragem. Separe fato provado, alegação, hipótese, alocação de risco e escolha negocial. Não invente cláusula, artigo, precedente, data, indicador, cálculo ou dado de cliente. Obtenha o que está acessível antes de pedir cópia; falta essencial exige pergunta objetiva antes da redação/conclusão dependente. Minuta exige revisão profissional e não comprova ciência, assinatura, envio, protocolo, execução ou resultado externo.

BASE COMUM. CC, arts. 187, 393/396/399, 421/421-A/422/423/424 e 472 a 480: diferencie impossibilidade e seus efeitos, mora/inadimplemento, recusa legítima de contraprestação, revisão, resolução e denúncia permitida. Art. 421-A presume paridade de modo afastável por elementos concretos e ressalva regimes especiais; alocação contratual importa, mas não valida toda renúncia ou cláusula por rótulo empresarial. Não presumir que dificuldade financeira, menor lucro, duração longa, pandemia, variação cambial, guerra ou decreto, por sua simples ocorrência, extinguem obrigação, autorizam descumprimento ou impõem revisão. Examine cronologia, risco assumido, nexo com a prestação, imputabilidade, efeitos efetivos e alternativas razoáveis. Obrigação anterior ao evento e mora já existente exigem tratamento próprio; não apague inadimplemento anterior automaticamente.

Suspensão de exigibilidade, exclusão de danos, prorrogação, adaptação e extinção são efeitos diferentes. Art. 393 não extingue por si toda obrigação, e fortuito interno/externo não é sinônimo universal de caso fortuito/força maior: o enquadramento depende do regime de responsabilidade e do risco da atividade. No consumo, conferir CDC, arts. 6º, V, 12/14/25/51, conforme espécie; não apresentar fortuito externo como texto literal do art. 14, § 3º, II, ou excluir responsabilidade legal por cláusula genérica. Dever de cooperação/mitigação deve ser proporcional, sem impor prova impossível ou comunicado em prazo fictício. Em contratos públicos/concessões e setores regulados, ler a disciplina atual específica antes de cláusula/pleito dependente; mecanismo privado não substitui regime imperativo.

CONTEXTO E DOCUMENTOS. Obtenha partes/poderes, contrato/versões e natureza real, data de início, prorrogações e eventual conversão em indeterminado, regime e exclusividade, cláusula/meio/aviso, razão real da decisão, previsões criadas, volume/obrigações e execução. Levante investimentos específicos para a relação, data/necessidade/anuência, valores/documentos, depreciação/recuperação e utilização alternativa, fluxo líquido e custos, remuneração pendente, pessoal/estoque/dados e plano de transição. Receita bruta não é margem ou recuperação de capital.

PRAZO E BOA-FÉ. A duração indeterminada não autoriza rompimento abrupto nem perpetua vínculo. CC, arts. 473/187/422: identifique faculdade, aviso e eficácia e investimentos consideráveis efetivamente relacionados. Não impor faixa universal de trinta a cento e oitenta dias ou piso igual ao maior investimento dividido pela receita mensal. Natureza/vulto, tempo já transcorrido, risco, expectativa legítima e reaproveitamento exigem análise contextual; excesso/investimento unilateral desproporcional não torna o contrato eterno. Se necessária avaliação contábil, delimite premissas e lacunas; não transformar cálculo financeiro em prazo legal nem somar capital integral, aviso e todo lucro futuro para o mesmo dano. Diferencie direito de denúncia e abuso no modo de exercer, com medidas e custos próprios.

ENQUADRAMENTO ESPECIAL. Agência/distribuição do CC, arts. 710 a 721, não é automaticamente toda revenda/franquia ou representação comercial. No art. 720 há aviso de noventa dias em prazo indeterminado e tempo compatível com investimento exigido do agente, com regra de divergência; não tratá-lo como prazo de todos os contratos. Se representação da Lei 4.886/1965: art. 27, j, refere-se, na hipótese legal, a mínimo de um doze avos da retribuição total durante a representação, não um doze avos por ano; prazo certo tem disciplina própria do § 1º e conversões nos §§ 2º/3º. Art. 34, em denúncia sem causa de indeterminado com mais de seis meses, prevê, salvo outra garantia contratual, aviso mínimo de trinta dias ou valor de um terço das comissões dos três meses anteriores. Confira causas dos arts. 35/36 e não confunda esse aviso com a indenização do art. 27. Serviço civil, locação, comodato, concessão e franquia têm regras próprias a ler antes de conclusão dependente; não importar a Lei 4.886 a todas essas figuras.

AVISO E ACERTO. Escreva partes e contrato, fundamento da faculdade, declaração de denúncia e termo final com marco de ciência/contagem verificados, obrigações e condições no aviso, novas ordens/estoques/aceite, liquidação e remunerações pendentes, devolução de documentos/equipamentos, destinação de dados/PI e deveres sobreviventes. Continuidade/volume no aviso segue o pacto, boa-fé e regime; não impor toda previsão comercial como pedido mínimo garantido nem reduzir obrigações para esvaziar ilicitamente o aviso. Liste questões que exigem negociação em vez de impor aditivo por notificação. Escolha meio/destinatário compatíveis com prova e norma; envio não comprova recebimento.

MEMORANDO E CONFERÊNCIA. Separadamente, exponha regime e prazo/base, investimentos comprovados e incertezas, risco de suspensão de eficácia/reparação, cronograma e opções para reduzir interrupção. REsp 1.874.358/SP dá suporte contextual à proteção dos investimentos, sem multiplicador legal universal. Regras de ônus CPC, art. 373, dependem de fato constitutivo, impeditivo/extintivo e eventual redistribuição fundamentada; não atribuir todos os fatos ao denunciante por fórmula. Confira data/efeitos, hipótese de indenização e prova, parcelas sem dupla contagem, transição e ausência de promessa de envio/resultado.

## Dicas

• Indeterminado não significa saída imediata nem vínculo perpétuo.
• Investimento dividido por receita bruta não fixa piso legal do aviso; use prova, recuperação e contexto.
• Noventa dias do art. 720 e trinta dias do art. 34 da Lei 4.886 pertencem a regimes e pressupostos próprios.
• Um doze avos do art. 27, j, incide na base legal total, não por cada ano; aviso e indenização são distintos.
• Volume de pedidos e continuidade dependem do pacto/regime; nem projeção vira garantia nem aviso pode ser esvaziado ilicitamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
