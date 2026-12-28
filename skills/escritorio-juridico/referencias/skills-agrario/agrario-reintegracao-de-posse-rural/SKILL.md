---
name: "agrario-reintegracao-de-posse-rural"
description: "Analisa reintegração rural por perda da posse e prepara pedido com prova dos requisitos, rito, tutela e tratamento do conflito coletivo quando pertinente, sem presumir domínio como posse ou liminar imediata. Use quando: Quando há esbulho alegado e prova de posse/perda e data. Ameaça ou turbação exigem modalidade própria; término contratual e conflito coletivo pedem regime específico antes de escolher a via."
---

# 3 — Reintegração de Posse Rural (Agrário)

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

Analisa reintegração rural por perda da posse e prepara pedido com prova dos requisitos, rito, tutela e tratamento do conflito coletivo quando pertinente, sem presumir domínio como posse ou liminar imediata.

## Quando usar

Quando há esbulho alegado e prova de posse/perda e data. Ameaça ou turbação exigem modalidade própria; término contratual e conflito coletivo pedem regime específico antes de escolher a via.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

Framework P.A.C.E.F.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Leia objeto/área, partes/poderes e prova da posse, origem/título da ocupação, ato e data, perda efetiva, identificação dos ocupantes e eventual vulnerabilidade. Separe conflito contratual, limite incerto, domínio e ofensa possessória. BO, fotos e testemunhas têm conteúdo/limites e não fazem prova plena automática; não orientar registro de fato falso ou tratar notícia de movimento como esbulho.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Proteção possessória pressupõe posse/legitimação e ofensa provadas; matrícula,CCIR,ITR ou CAR não substituem prova de exercício possessório nem autorizam chamar todo ocupante de invasor. CC1196/1197/1210 e CPC554–568 distinguem ameaça (justo receio concreto), turbação com continuação e esbulho com perda da posse, com data e área. Fungibilidade exige pressupostos provados e contraditório, sem converter qualquer ação/cancelamento de domínio por simples rótulo. Reivindicação/imissão, rescisão/despejo agrário e reintegração têm causas/requisitos distintos; não contornar regime do arrendamento ou garantia com ação possessória genérica.

CPC558 usa ano e dia da ofensa afirmada, não idade da posse do autor. Rito comum após o marco não perde natureza possessória e eventual tutela geral exige requisitos próprios. Liminar562 pressupõe instrução ou justificação nos termos, com cautelas contra pessoa jurídica pública; não há deferimento automático inaudita por posse recente, prazo universal de decisão em cinco dias ou garantia de retorno imediato. CPC561 exige posse, ofensa, data e continuação/perda conforme modalidade. CPC565 é mediação/conflito coletivo, não artigo específico que imponha auxílio policial em toda petição.

CPC554,§§1º–3º, prevê citação pessoal dos ocupantes encontrados no local e edital dos demais na hipótese multitudinária, intimação do MP e da Defensoria se houver hipossuficiência econômica, além de ampla publicidade. Não substituir todos por líderes ou simples 'e outros', nem citar só por cartaz/edital quem deve ser citado pessoalmente. Curador especial depende da hipótese do art.72/representação/revelia, não é automático para qualquer réu desconhecido. Não há número legal universal de vinte famílias para caracterizar conflito ou acionar mediação. CPC565 e§5º alcançam situações definidas, inclusive litígio sobre propriedade, com marcos e providências próprias. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Faça cronologia e matriz de cada requisito/prova/defesa/lacuna. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova.

Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo. Defesa de contrato/posse, interversão, usucapião, natureza pública, função social e benfeitorias devem ser examinadas com fatos e fonte atual, sem presumir invalidez/boa-fé por grupo social. Súmula619/STJ versa ocupação indevida de bem público, não supressão geral de direitos em imóvel privado. Auxílio policial, multa e outras medidas dependem de necessidade, adequação e ordem, não pedido obrigatório. Responsabilidade por dano exige conduta/fato, regime, dano e nexo com prova; CC186/187/927 e, quando pertinente,936 têm pressupostos/excludentes próprios. Não presumir solidariedade de líderes, associados ou vizinhos por rótulo. Danos emergentes, frutos, lucro líquido cessante, custo de reparo e valor da área não são rubricas cumuláveis automaticamente. Demonstre base/período, quantidade, preço, custos evitados, mitigação, pagamentos/compensações e fonte; lucro bruto estimado não equivale a perda comprovada. Juros/correção dependem natureza, mora e tempo, inclusive Lei14.905/2024 e jurisprudência aplicável, sem índice único universal. Valor da causa deve refletir pretensão/benefício e cumulação no regime, não sempre o valor integral da fazenda.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija juízo e partes/representação, área delimitada, posse e ofensa com datas/provas, rito/tutela com requisitos e garantias do caso, contraditório/publicidade/mediação quando pertinentes, pedidos em letras da proteção sustentada, indenização/frutos somente demonstrados, prova/valor da causa e cumprimento adequado. Não pedir liminar inaudita em capítulo obrigatório se o regime exige audiência/ato prévio, nem auxílio policial com fundamento errado no565. Benfeitorias e culturas precisam de tratamento proporcional, sem destruição ou desocupação autônoma.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira posse, esbulho/perda/data/área, via/rito, ocupantes e citação, vulnerabilidade/conflito coletivo, prova e defesas, tutela e marcos, dano/cálculo e pedidos. Falta de requisito essencial exige diligência e conclusão condicionada, sem maximizador de êxito ou reintegração garantida.

## Dicas

• CPC561 tem posse, ofensa, data e continuação/perda, conforme modalidade; domínio não prova tudo.
• Ano e dia é da ofensa possessória; rito comum não elimina caráter possessório.
• Liminar exige instrução/justificação e regime; não é automática inaudita ou em cinco dias.
• Citação dos ocupantes,MP/Defensoria e mediação/Comissão seguem hipótese, sem só líderes/cartaz.
• Multa/força policial e dano exigem fundamento/prova, não roteiro obrigatório peloCPC565.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
