---
name: "agrario-interdito-proibitorio-rural"
description: "Analisa ameaça concreta à posse rural e prepara interdito proibitório com prova do justo receio, destinatários e medida proporcional, distinguindo ameaça de ofensa já consumada. Use quando: Quando possuidor direto/indireto demonstra ameaça atual e objetiva de turbação/esbulho. Acampamento próximo, manifestação ou notícia genérica não prova por si ameaça ilícita nem autoriza excluir pessoas de qualquer área."
---

# 100020 — Interdito Proibitório Rural (Agrário)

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

Analisa ameaça concreta à posse rural e prepara interdito proibitório com prova do justo receio, destinatários e medida proporcional, distinguindo ameaça de ofensa já consumada.

## Quando usar

Quando possuidor direto/indireto demonstra ameaça atual e objetiva de turbação/esbulho. Acampamento próximo, manifestação ou notícia genérica não prova por si ameaça ilícita nem autoriza excluir pessoas de qualquer área.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: partes/poderes e posse direta/indireta; área/objeto e exercício possessório; ameaça específica, autor/ato/data e prova verificável, contexto e comunicação; ofensa já consumada ou ação anterior; ocupantes/terceiros, vulnerabilidade e direitos de acesso; processo/mediação/Comissão e urgência; medida desejada e capacidade de cumprimento.

1. CABIMENTO. Proteção possessória pressupõe posse/legitimação e ofensa provadas; matrícula,CCIR,ITR ou CAR não substituem prova de exercício possessório nem autorizam chamar todo ocupante de invasor. CC1196/1197/1210 e CPC554–568 distinguem ameaça (justo receio concreto), turbação com continuação e esbulho com perda da posse, com data e área. Fungibilidade exige pressupostos provados e contraditório, sem converter qualquer ação/cancelamento de domínio por simples rótulo. Reivindicação/imissão, rescisão/despejo agrário e reintegração têm causas/requisitos distintos; não contornar regime do arrendamento ou garantia com ação possessória genérica.

CPC558 usa ano e dia da ofensa afirmada, não idade da posse do autor. Rito comum após o marco não perde natureza possessória e eventual tutela geral exige requisitos próprios. Liminar562 pressupõe instrução ou justificação nos termos, com cautelas contra pessoa jurídica pública; não há deferimento automático inaudita por posse recente, prazo universal de decisão em cinco dias ou garantia de retorno imediato. CPC561 exige posse, ofensa, data e continuação/perda conforme modalidade. CPC565 é mediação/conflito coletivo, não artigo específico que imponha auxílio policial em toda petição. CPC567 admite proteção do possuidor direto/indireto com justo receio de turbação/esbulho iminente, e568 remete à seção pertinente. Não usar interdito para retirar ocupante já existente, impedir manifestação lícita sem nexo concreto ou proteger domínio sem posse. Confronte fonte, identidade, contexto/data e autenticidade de prints/fotos/notícia; BO não é prova superior por natureza nem deve reproduzir suspeita como fato.

2. PARTES E CONFLITO. CPC554,§§1º–3º, prevê citação pessoal dos ocupantes encontrados no local e edital dos demais na hipótese multitudinária, intimação do MP e da Defensoria se houver hipossuficiência econômica, além de ampla publicidade. Não substituir todos por líderes ou simples 'e outros', nem citar só por cartaz/edital quem deve ser citado pessoalmente. Curador especial depende da hipótese do art.72/representação/revelia, não é automático para qualquer réu desconhecido. Não há número legal universal de vinte famílias para caracterizar conflito ou acionar mediação. CPC565 e§5º alcançam situações definidas, inclusive litígio sobre propriedade, com marcos e providências próprias. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação. Pessoa física/liderança/associação só responde pelo ato e fundamento que lhe forem atribuíveis com prova; não há solidariedade automática de todo líder pelo coletivo ou por multa aplicada a terceiros. Produtividade/função social e atos expropriatórios devem ser examinados no alcance pertinente, sem juízo preconcebido sobre grupo/causa ou afirmação de que juiz sempre nega liminar de área improdutiva. Súmula619/STJ sobre bem público não se aplica por analogia para retirar toda boa-fé/benfeitoria de ocupante de terra privada.

3. MEDIDA. Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo. Mandado deve individualizar conduta ilícita, área e sujeitos no alcance possível e base, preservando direitos legítimos. Multa cominatória precisa destinatário, ciência, obrigação e prazo/valor suficientes e compatíveisCPC537, não tabela de cinco a cinquenta mil por pessoa/dia pelo porte do imóvel, nem solidariedade sem fundamento. Não afirmar que mandado sem multa é inútil. Proteção preventiva não é imune ao exame de garantias coletivas daADPF828/CNJ510 quando o efeito concreto atinge ocupantes vulneráveis.

4. MINUTA. Faça matriz posse/ameaça/justo receio/prova/conduta/medida. Se apto, redija juízo/partes, fatos e área, natureza preventiva e fonte, prova de ameaça, tutela sustentada/justificação quando necessária, contraditório e providências coletivas cabíveis, pedido de mandado proibitório e multa adequada, proteção final no alcance e duração jurídicos, provas/valor da causa. Se ato ocorreu, examine fungibilidade e adaptação no processo com contraditório, não comando automático sem fato/prova.

5. VALIDAÇÃO. Confira posse/ameaça e atualidade, identificação do agente, área e legitimidade, modalidade/rito/competência, coletivo/vulnerabilidade, medida e destinatários/ciência/proporcionalidade. Sem prova concreta, diligência e cautela cabível, sem ameaça ou multa certificadas.

## Dicas

• Justo receio precisa de fatos concretos; notícia de movimento/acampamento não prova ameaça ilícita por si.
• Interdito previne; turbação/esbulho já ocorridos exigem exame da modalidade/fungibilidade e prova.
• Multa deve ser suficiente/compatível e dirigida a obrigado identificável, sem tabela ou solidariedade de líderes automática.
• Súmula619 é sobre ocupação indevida de bem público, sem veto geral de benfeitoria em terra privada.
• Garantias coletivas dependem do alcance real da medida; rótulo preventivo não as afasta por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
