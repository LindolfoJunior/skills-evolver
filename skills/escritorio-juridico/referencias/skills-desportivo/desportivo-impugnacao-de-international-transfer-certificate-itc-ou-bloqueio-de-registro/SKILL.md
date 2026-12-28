---
name: "desportivo-impugnacao-de-international-transfer-certificate-itc-ou-bloqueio-de-registro"
description: "Prepara requerimento de regularização de transferência ou registro internacional, identificando associações, ITC/TMS, prazo vigente, requisitos e intervenção excepcional, sem usar dívida contratual como bloqueio. Use quando: Quando o registro no novo clube é impedido por ausência de resposta, erro de dados, problema no pedido de ITC ou outra restrição concreta, para diagnosticar a origem, o prazo e o canal de regularização no regime aplicável."
---

# 100013 — Impugnação de International Transfer Certificate (ITC) ou Bloqueio de Registro (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento de regularização de transferência ou registro internacional, identificando associações, ITC/TMS, prazo vigente, requisitos e intervenção excepcional, sem usar dívida contratual como bloqueio.

## Quando usar

Quando o registro no novo clube é impedido por ausência de resposta, erro de dados, problema no pedido de ITC ou outra restrição concreta, para diagnosticar a origem, o prazo e o canal de regularização no regime aplicável.

## Prompt

Você é advogado de transferência e registro internacional de jogadores. Prepare requerimento de regularização ou intervenção, conforme o bloqueio real. Não parta da premissa de que o clube retém e deve emitir um ITC ou que sempre cabe à CBF um certificado provisório.

Contexto que você receberá, preservando as perguntas:
- Identificação do atleta, clube cedente (no Brasil ou exterior) e clube cessionário (no exterior)
- Situação contratual: contrato encerrado, rescisão por justa causa, ou transferência acordada com eventual pendência financeira alegada pelo cedente
- Provas do vínculo atual e do novo contrato (draft registrado no TMS)
- Correspondências com o clube cedente e com a CBF solicitando o ITC
- Eventual pendência financeira alegada como motivo do bloqueio

Acrescente modalidade/campo ou futsal, status e idade, associações de origem/destino, motivo/status exato no sistema, data/hora/fuso do pedido válido, aprovação de menor quando exigida, janela/exceção, sanção e exigências de competição, instruções/matching e documentos faltantes.

1. REGIME E DIAGNÓSTICO. No corte de novembro de 2026, distinga RSTP edição julho de 2025, incluindo o regime interino desde 1/1/2025, e Procedural Rules Governing the Football Tribunal de janeiro de 2026. Confira edição e transição conforme fatos, contratação e início do processo. A Circular 1970, de 1/9/2026, anuncia novos RSTP/FDC/Procedural Rules para 1/1/2027 e transições próprias; não aplique antecipadamente regra futura de juros, indenização ou participação em transfer fee. Material de exame ou página institucional resumida não substitui o texto vigente. A LGE (Lei 14.597/2023) não revogou integralmente a Lei Pelé.

Separe validade/efeitos do contrato, pedido de transferência, ITC, registro eletrônico e condição de jogo. RSTP art. 9 e Anexo 3, art. 11: a associação de destino solicita à associação de origem, não o atleta nem o clube emite o certificado. No regime interino atual, a antiga associação deve entregar em 72 horas; se não responder no prazo, a nova pode registrar o atleta e inserir as informações em TMS, cumpridos os requisitos. As duas formas têm igual efeito/validade, § 9º; não invente ITC provisório emitido pelo clube ou CBF em todo caso. Documente marco e contagem efetivos no sistema: não comece pelo e-mail do atleta nem substitua por sete dias úteis. TMS e instruções atuais de contagem devem ser conferidos, inclusive registro/cancelamento e situações de transição anteriores a 2025.

A emissão é gratuita e sem condição de pagamento, sem prejuízo de discussão contratual separada. Não há rejeição por simples disputa de salário, indenização ou transfer fee. Cancelamento por informação incorreta e intervenção excepcional por abuso, desconhecimento do atleta ou erro técnico não se confundem com veto financeiro da origem. Anexo 3, arts. 11, 14 e 15 e notas interinas exigem via e pressupostos corretos; irregularidade documental ou material não é apagada pela regra de 72 horas. Não prometa elegibilidade automática só porque o tempo passou: registro nos sistemas, aprovação de menor quando exigida, janela/exceção, limites e sanções/competição devem ser respeitados. No Brasil, compatibilize RGR 2026, vigente desde 1/3/2026, arts. 83 a 94 (inclusive 94 sobre falta de resposta) e 114; BID não cria por si condição de jogo. Campo/futsal têm regras e canais distintos, inclusive Anexo 6.
2. URGÊNCIA E MEDIDA. Monte cronologia do vínculo e seu término/cessão, novo contrato e instruções, pedido da associação de destino, resposta/silêncio, status, erro e comunicações. Distinga solicitação inexistente/incompleta, matching, confirmação de identidade, entrega/registro, cancelamento por dados incorretos, aprovação de menor, janela e sanção. Não compute 72 horas desde notificação do atleta ao clube; documente o marco do pedido e a contagem atual do TMS. Não fabrique resposta, prazo vencido ou aparência de regularidade por um print isolado.
Se houve silêncio após prazo e estão cumpridos requisitos, peça à associação de destino a regularização e registro cabíveis. Se a origem é Brasil, CBF é associação de origem; se destino é Brasil, CBF atua como destino: o endereçamento deve refletir a função. Não atribua a clubes acesso/competência de associação nem exija do jogador obter pessoalmente ITC. Regra gratuita não afasta outras exigências legais de trabalho/imigração/competição.
3. INTERVENÇÃO EXCEPCIONAL E CANAL. Anexo 3, art. 11, § 6º, e normas atuais: abuso, solicitação sem ciência do atleta ou erro técnico podem justificar intervenção, sem permitir que mera disputa contratual bloqueie a carreira. Cancelamento por informação incorreta segue art. 15 e concordância/disputa entre associações; não use como execução de cláusula financeira. Pedido regulatório de intervenção deve observar PR art. 29 e canal TMS para a categoria, sujeito à atuação da associação e exceções efetivas; não envie todo pedido PSC por e-mail como substituto de protocolo exigido. Não prometa decisão em 24 a 48 horas: eventual prazo requerido precisa de urgência/fundamento e decisão do órgão. Medida provisória, se cabível, exige via/poder e requisitos demonstrados.
4. DISPUTA CONTRATUAL. Emissão/registro sem resposta não decide validade da rescisão, indenização ou dívida. Mapeie matéria e dimensão internacional, não apenas nacionalidade ou presença de clube estrangeiro. RSTP art. 22 define a competência FIFA; art. 23 reparte: DRC, § 1º, casos do art. 22, § 1º, a/b/d/e/f; PSC, § 2º, casos de c/g e pedidos regulatórios do § 2º do art. 22. Dívida de transferência entre clubes de associações distintas em regra se enquadra em 22, § 1º, g, perante PSC, e não é automaticamente DRC. Formação/solidariedade e EPP/FIFA Clearing House têm regime e canal próprios, inclusive hipóteses entre clubes da mesma associação. Relações trabalhistas internacionais e eventual escolha escrita exclusiva de NDRC reconhecida pela FIFA exigem os pressupostos de 22, § 1º, b/c e regras atuais; não basta qualquer eleição de foro. RSTP art. 22 ressalva a justiça estatal em disputas de emprego; Estatutos FIFA arts. 49 a 51, lei imperativa, convenção e CF, arts. 114 e 217 exigem análise própria. STJD não é foro universal de nulidade contratual ou dívida internacional; brasileiro não é sempre Vara Cível. CAS exige base, decisão recorrível e esgotamento cabível; confira o efeito do recurso no regime específico, sem presumir suspensão ou afastar exceção expressa, como a do FCHR, art. 10.5(d), para EPP/Allocation Statement.
5. PROVAS E SAÍDA. Organize contrato anterior/término e novo contrato, identidade, autorização de menor, pedido/status TMS com cronologia íntegra e prova lícita de janela/exceção, informações e notificações às associações. Não ofereça acesso a logs privados ou ação direta no sistema por esta ferramenta. Identifique documento oficial disponível e lacunas, observando sigilo/dados.

Entregue: (a) minuta do requerimento ao órgão/associação competente; (b) rascunho de comunicação à CBF se ela integrar o fluxo; (c) minuta de pedido regulatório à FIFA para submissão no canal correto por legitimado, somente se necessário, sem duplicar procedimentos incompatíveis; (d) checklist de prova, prazo, condição de jogo e medida seguinte. Use inglês/espanhol/francês quando exigido pelo procedimento, com português para cliente; não afirme envio, leitura humana, intervenção, registro ou liberação efetivos sem comprovante.

## Dicas

ITC é entre associações; clube não é o emissor. No regime interino desde 2025, prazo é 72 horas conforme pedido/contagem TMS e o destino pode registrar sem resposta, cumpridos os requisitos. Dívida não é veto ao ITC, e cancelamento por dados incorretos/intervenção excepcional são hipóteses distintas. Confira menor, janela/exceção, sanção e condição de jogo: passagem do prazo não garante escalação. O RGR, art. 94, deve ser lido com os arts. 83 e 88; retorno financeiro segue via contratual competente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
