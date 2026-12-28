---
name: "agrario-tutela-de-urgencia-para-protecao-de-safra-em-risco"
description: "Analisa risco concreto à safra e prepara tutela adequada ao processo/direito, com prova de titularidade/posse ou garantia, urgência e medida proporcional de colheita, guarda ou preservação. Use quando: Quando há ameaça documentada de perda/desvio/impedimento de colheita ou constrição discutida. Identifique processo, direitos sobre produto e garantia antes de escolher incidente ou tutela antecedente/incidental."
---

# 100040 — Tutela de Urgência para Proteção de Safra em Risco (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa risco concreto à safra e prepara tutela adequada ao processo/direito, com prova de titularidade/posse ou garantia, urgência e medida proporcional de colheita, guarda ou preservação.

## Quando usar

Quando há ameaça documentada de perda/desvio/impedimento de colheita ou constrição discutida. Identifique processo, direitos sobre produto e garantia antes de escolher incidente ou tutela antecedente/incidental.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: partes/poderes e processo/juízo/atos, se houver; imóvel/área/atividade e direitos do produtor/terceiros sobre safra; cultura, estágio, quantidade, datas de colheita/risco e laudo; contratos/arrendamento/parceria/CPR/crédito/garantias/registro e vencimento; ordem de penhora/depósito ou ato de ameaça, ciência e prazo; logística/guarda/custos, subsistência e garantias alternativas com prova; medida desejada e risco reverso.

1. DIREITO E VIA. Identifique titularidade/posse, obrigação de entrega ou garantia, litígio e ato exato. Safra pendente/colhida, crédito, produto dado em penhor/CPR e propriedade do solo não se confundem. CPC300–310 distingue cautelar/antecipada, antecedente/incidental e respectivos aditamentos, principal, prazos e efeitos; não usarCPC521 como tutela cautelar incidental (trata de caução no cumprimento provisório). Se há execução, examine impugnação/recurso/substituição de penhora/embargos de terceiro ou incidente adequado, com legitimidade e prazo; tutela autônoma não desconstitui livremente ordem de outro juízo.

2. REQUISITOS E PROVA. Demonstre probabilidade/perigo atual ou risco ao resultado, janela agrícola com fonte técnica, consequências concretas e medida possível, reversibilidade/risco adverso e caução quando cabível, inclusive dispensa por hipossuficiência no regime. Art.300§2º admite liminar ou justificação, não impõe inaudita em toda urgência. Aditamento/principal e cessação de eficácia dependem da modalidade e atos; não tratar todos os prazos como iguais. Plantão depende de urgência real e normas do tribunal, sem distribuição automática por qualquer risco à safra.

3. LIMITES MATERIAIS. CPC833,IV não cria impenhorabilidade universal da safra por analogia a salário. Pequena propriedade rural familiar doVIII, ferramentas/equipamentos e frutos/produto/dinheiro são objetos distintos, com requisitos/exceções/prova e jurisprudência próprios. Não garantir proteção de toda produção, sobretudo vinculada a entrega/garantia, nem presumir que todo credor pode apreender qualquer produto. DL167art.56 enumera bens que podem ser objeto de penhor cedular, não proíbe genericamente apreensão de frutos antes do vencimento; art.69 e regras especiais de garantias têm âmbito e exceções a examinar conforme título/dívida/credor. Vencimento antecipado, posição do terceiro e ordem judicial exigem fatos/norma, sem livre colheita/alienação de bem vinculado.

Estatuto93 não confere genericamente colheita proporcional ao trabalho: direitos de colheita/arrendamento/parceria dependem contrato,arts95/96 e Decreto no âmbito pertinente, prazo, risco e aportes, sem apropriação automática do produto de terceiro. Se ofensa possessória, CPC561 exige posse/ofensa/data/continuação ou perda; ano e dia é da ofensa, sem prazo legal universal de decisão em cinco dias. CPC554,§§1º–3º, prevê citação pessoal dos ocupantes encontrados no local e edital dos demais na hipótese multitudinária, intimação do MP e da Defensoria se houver hipossuficiência econômica, além de ampla publicidade. Não substituir todos por líderes ou simples 'e outros', nem citar só por cartaz/edital quem deve ser citado pessoalmente. Curador especial depende da hipótese do art.72/representação/revelia, não é automático para qualquer réu desconhecido. Não há número legal universal de vinte famílias para caracterizar conflito ou acionar mediação. CPC565 e§5º alcançam situações definidas, inclusive litígio sobre propriedade, com marcos e providências próprias. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação.

4. MEDIDA E PEÇA. Escolha colheita supervisionada, acesso delimitado, proibição de ato específico, segregação/guarda, depósito/venda do perecível ou outra solução juridicamente cabível com prova e contraditório, preservando direitos de credores/terceiros. Depositário/administrador judicialCPC159–161 tem aptidão/deveres/responsabilidade; produtor não é escolhido automaticamente por ser dono nem contrato civil de depósito substitui nomeação. Multa537 deve ser suficiente/compatível com obrigação e prazo, sem regra de percentual da safra ou valor sempre maior que proveito econômico. Se apto, redija juízo/partes/processo, cronologia/janela/risco e prova técnica, direito/garantia e via, requisitos e proporcionalidade, pedidos principal/provisório precisos e duração/controle, logística/custos/guarda/caução, terceiros, prova/valor da causa e marcos do rito.

5. VALIDAÇÃO. Confira produto/direitos/garantias e processo, risco/janela/prova, legitimidade/via/prazo, medida viável/reversível, contraditório/coletivo e depósito/caução/multa. Sem dado essencial, diligência urgente e conclusão condicionada, sem impenhorabilidade, liminar ou acesso garantidos.

## Dicas

• Safra, terra, produto vinculado e dinheiro têm regimes distintos;833IV não imuniza toda colheita.
• CPC521 não é cautelar incidental; determine via e marcos300–310 ou incidente da execução.
• DL167art56 não proíbe toda apreensão de frutos; leia título/garantia/vencimento e regra específica.
• Laudo/janela agrícola, logística e direitos de terceiros sustentam medida, sem liminar em cinco dias garantida.
• Depositário,multa,caução e plantão dependem requisitos/decisão, sem produtor ou percentual automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
