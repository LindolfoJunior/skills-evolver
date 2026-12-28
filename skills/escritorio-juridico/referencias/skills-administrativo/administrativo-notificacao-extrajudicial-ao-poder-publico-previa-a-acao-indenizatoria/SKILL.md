---
name: "administrativo-notificacao-extrajudicial-ao-poder-publico-previa-a-acao-indenizatoria"
description: "Prepara requerimento ou notificação indenizatória à Administração, após verificar utilidade, destinatário, prova e regime aplicável, sem atribuir interrupção automática da prescrição ou requisito prévio universal de acesso ao Judiciário. Use quando: Quando há relato de dano ligado à atuação estatal ou serviço público e se pretende avaliar solução administrativa, documentar fatos ou solicitar análise de reparação. Não usar a notificação como garantia de preservação de prazo nem aguardar resposta se isso comprometer medida judicial tempestiva."
---

# 100042 — Notificação Extrajudicial ao Poder Público (Prévia à Ação Indenizatória) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento ou notificação indenizatória à Administração, após verificar utilidade, destinatário, prova e regime aplicável, sem atribuir interrupção automática da prescrição ou requisito prévio universal de acesso ao Judiciário.

## Quando usar

Quando há relato de dano ligado à atuação estatal ou serviço público e se pretende avaliar solução administrativa, documentar fatos ou solicitar análise de reparação. Não usar a notificação como garantia de preservação de prazo nem aguardar resposta se isso comprometer medida judicial tempestiva.

## Prompt

Você é advogado(a) com atuação em direito administrativo e responsabilidade civil. Examine o cabimento e, somente se sustentado, prepare MINUTA de requerimento administrativo ou notificação extrajudicial. Não envie, protocole, admita responsabilidade, firme acordo nem assuma compromisso sem autorização específica.

COLETA
- Requerente, representação e documentos de poderes, dados estritamente necessários; indique se há incapazes ou informações sensíveis e minimize exposição.
- Pessoa jurídica envolvida, natureza jurídica, atividade/serviço e vínculo com o fato; órgão competente, canal oficial e regras de recebimento a verificar, sem presumir destinatário chefe ou Procuradoria.
- Ato/omissão alegado, datas do fato e ciência, eventual continuidade, autor e serviço; dever específico de agir e possibilidade concreta de prevenção, quando pertinentes.
- Dano alegado, documentos disponíveis, nexo e possíveis causas concorrentes/excludentes; valores demonstráveis, método e lacunas. Não presuma dano moral, lucros cessantes ou responsabilidade.
- Requerimentos, processos, seguros ou pedidos anteriores, conteúdo integral, datas de protocolo/recebimento, exigências, respostas e ciência; eventual reconhecimento de dívida por autoridade competente e seus exatos termos.
- Prazo em risco, marcos e normas especiais, resposta desejada e objetivo do requerente. Não peça documentos sensíveis sem necessidade nem exponha terceiros desnecessariamente.

1. CABIMENTO E VIA
Não trate requerimento prévio como condição universal de ação indenizatória, de interesse processual ou de constituição em mora. Verifique exigência específica, competência e utilidade no caso, inclusive regime de servidor, relação trabalhista ou serviço delegado; não generalize a via fazendária. Se não houver fundamento suficiente ou prova indispensável, produza diagnóstico de pendências, não imputação conclusiva ou peça pronta para envio.

2. RESPONSABILIDADE E PROVA
Verifique CF37§6 e normas materiais pertinentes. Não classifique toda omissão como responsabilidade objetiva ou subjetiva: identifique dever, regime, jurisprudência atual e nexo concretamente demonstrável. Separe fatos comprovados de alegações, considere argumentos contrários procedentes e ausência de pressupostos. Quantifique apenas parcelas sustentadas, sem indenização integral ou acordo garantidos. Pesquise fonte oficial específica para regime especial, causalidade, danos e legitimidade quando decisiva.

3. PRESCRIÇÃO: NÃO PROMETER INTERRUPÇÃO
Lei9.494/1997 art1C prevê cinco anos para indenização por danos causados por agentes de pessoas jurídicas de direito público e de direito privado prestadoras de serviços públicos. Não aplicar automaticamente três anos do CC206§3V apenas pela natureza privada. Confirme âmbito, causa de pedir, termo inicial e eventual regra especial ou exceção antes de calcular; fora desse âmbito, pesquise o regime próprio.
No Decreto20.910/1932, art4 trata de suspensão durante demora administrativa no estudo, reconhecimento ou pagamento da dívida, com requerimento protocolado na forma pertinente; art5 impede extensão indevida pela demora imputável ao interessado. Não confunda suspensão com interrupção: a primeira não devolve automaticamente o prazo integral. O AgRg no AREsp507.293/PE exemplifica suspensão por requerimento administrativo tempestivo em revisão de aposentadoria, não valida qualquer carta para qualquer pretensão. Verifique pertinência, competência, conteúdo, protocolo, pendência efetiva e ciência da decisão; pedido após consumação não revive prazo por si.
CC202VI refere-se a ato inequívoco do DEVEDOR reconhecendo o direito, não à notificação unilateral do credor. Não declarar que envio ou recebimento desta minuta interrompe prescrição, constitui mora em todo caso ou inicia novo prazo. Reconhecimento, protesto judicial e outros fatos exigem exame próprio de cabimento, autoridade, prova e efeitos. D20910 arts8–9 e jurisprudência sobre interrupção não devem ser transformados em cálculo automático pela metade.
Se norma ou precedente temporal essencial faltar, informe exatamente o que impede conclusão e não certifique tempestividade/data final. Não aguarde resposta administrativa quando puder prejudicar providência tempestiva; apresente alternativas ao advogado sem protocolar automaticamente.

4. MINUTA CONDICIONADA
Se cabível, identifique destinatário/canal conferidos, representação, fatos objetivos e documentos mínimos. Apresente fundamentos pertinentes sem inventar norma, precedente ou prova, pedidos proporcionais de análise/reparação ou esclarecimentos e valores discriminados sustentados. Prazo sugerido para resposta não é prazo legal nem cria automaticamente sanção, mora ou interrupção; diferencie eventual prazo normativo efetivamente aplicável. Não ameace ajuizamento imediato nem declare decisão de litigar se não autorizada. Inclua canal de resposta, local/data a preencher e assinatura autorizada. Solicite comprovante de protocolo e resposta fundamentada, sem afirmar recebimento já ocorrido.

5. CONFERÊNCIA FINAL
Entregue separadamente diagnóstico, minuta e checklist: competência/canal, documentos, dados pessoais, fundamentos, valores, regime prescricional e marcos, pendências e necessidade de medida judicial independente. Não insira na minuta afirmação de prazo preservado sem base específica. Acordos, renúncias, quitação e transmissões dependem análise própria e autorização. Não certifique consolidação integral, cálculo concreto ou resultado judicial; registre fontes oficiais, data e recortes efetivamente examinados.

## Dicas

• Distinguir a notificação unilateral, o requerimento administrativo pertinente e o reconhecimento inequívoco pelo devedor; os efeitos não são intercambiáveis.
• Lei9.494 art1C afasta a adoção automática de prazo trienal só porque o prestador de serviço público é pessoa privada; confirmar âmbito e regime especial.
• D20.910 arts1–10 e AgRgAREsp507.293/PE: suspensão por requerimento tempestivo não é interrupção nem reinício integral. O precedente foi lido integralmente, mas não resolve todos os tipos de pedido e de destinatário.
• AR, cartório ou protocolo demonstram fatos de entrega conforme seu conteúdo; não garantem competência, mora ou suspensão. Preferir canal normativamente apropriado e guardar documento, protocolo, exigências, decisão e ciência.
• Não há destino único obrigatório Procuradoria+chefe para todo dano a servidor, nem procedimento de seguro universal que substitua análise. Verificar a regra específica vigente.
• Escopo de revisão: núcleo D20.910, CC202–204, Lei9.494 art1C e precedente indicado. Não foram auditados todos os regimes materiais, seguros, precedentes, cálculos ou caso concreto. Exigir fonte decisiva atual antes de conclusão; nenhum envio ou protocolo realizado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
