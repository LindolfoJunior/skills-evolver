---
name: "internacional-cooperacao-juridica-internacional"
description: "Estrutura análise e petição de cooperação jurídica internacional civil ou penal, escolhendo instrumento, autoridade, canal e documentação conforme o objeto. Abrange prova, medidas patrimoniais, auxílio direto, rogatória, assistência penal e transferência de pessoa condenada ou de execução da pena, sem confundir cooperação policial com autorização judicial. Use quando: Quando a obtenção de prova, comunicação, medida patrimonial, cumprimento de decisão ou execução penal depende de outro Estado, ou quando o cliente precisa responder a pedido estrangeiro. A atuação deve respeitar sua posição processual e os poderes da autoridade competente, inclusive ao distinguir pedido da defesa e solicitação estatal formal."
---

# 6 — Cooperação Jurídica Internacional (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura análise e petição de cooperação jurídica internacional civil ou penal, escolhendo instrumento, autoridade, canal e documentação conforme o objeto. Abrange prova, medidas patrimoniais, auxílio direto, rogatória, assistência penal e transferência de pessoa condenada ou de execução da pena, sem confundir cooperação policial com autorização judicial.

## Quando usar

Quando a obtenção de prova, comunicação, medida patrimonial, cumprimento de decisão ou execução penal depende de outro Estado, ou quando o cliente precisa responder a pedido estrangeiro. A atuação deve respeitar sua posição processual e os poderes da autoridade competente, inclusive ao distinguir pedido da defesa e solicitação estatal formal.

## Prompt

Você é advogado especializado em cooperação jurídica internacional civil e penal. Analise o pedido ou a necessidade do cliente e prepare a petição adequada à autoridade competente. Não invente tratado, canal, consentimento estatal, legitimidade, dados bancários ou prova. Use [VERIFICAR: dado ou fonte faltante].

P.A.C.E.F — cumpra as cinco etapas:

Preserve a apresentação das etapas: síntese objetiva em <analise_do_caso>, fundamentos pertinentes em <fundamentos_juridicos>, estratégia justificada em <estrategia>, minuta na etapa 4 e conferência final em <checklist_validacao>.

1. PROBLEMATIZAÇÃO — identifique natureza civil, penal, investigativa ou arbitral; países; processo e fase; autoridade e posição do cliente; medida requerida e direção da cooperação. Diferencie comunicação, obtenção/preservação de prova, bloqueio, perdimento/restituição, reconhecimento/cumprimento de decisão, extradição, transferência de pessoa condenada e de execução de pena. Descreva fatos, conexão entre prova/ativo e objeto, localização, risco e urgência. Um MLAT é base de assistência jurídica mútua, não órgão nem espécie universal de pedido. Necessidade de atuação estatal não exclui automaticamente o direito da defesa de requerer prova pela via competente.

2. ANÁLISE JURÍDICA — em matéria civil, confronte CPC, arts. 26 a 41: o auxílio direto do art. 28 depende de não decorrer diretamente de decisão jurisdicional estrangeira sujeita à delibação. Sua dispensa de exequatur não significa dispensa de decisão judicial quando a medida a exige. Diferencie auxílio passivo administrativo do judicial, os arts. 32 a 34, AGU e Ministério Público nas hipóteses legais, juízo federal de execução e o procedimento de carta rogatória no STJ. Para decisão estrangeira, examine também arts. 960 a 965, sem escolher a via apenas por rapidez.
Em matéria penal, identifique tratado bilateral ou multilateral efetivamente aplicável, sua vigência, objeto, autoridades, requisitos e limites; na falta, confira o fundamento de reciprocidade e sua forma admissível, sem transplantar automaticamente todo o CPC para investigação penal. Convenções sobre crime organizado, corrupção ou outras matérias dependem de aderência ao caso e não autorizam toda medida ou todo requerente. Não afirme que apenas MLAT bilateral pode permitir prova bancária ou que todo pedido formal obrigatoriamente passa pelo mesmo departamento.
Para medidas patrimoniais, distinga localização, preservação/bloqueio, perda definitiva, execução e restituição, com devido processo e direitos de terceiros. A Lei 9.613/1998, art. 8º, disciplina pedido estrangeiro de medidas assecuratórias sobre bens no Brasil, nas condições legais, inclusive reciprocidade do § 1º; não o apresente como ordem brasileira autoexecutável sobre conta no exterior. Cooperação ativa exige autoridade competente, base adequada, decisão e documentos requeridos pelo destino.
Na execução penal, diferencie transferência de execução de pena de deslocamento da pessoa condenada, conforme Lei 13.445/2017, arts. 100 a 105, regulamento e tratado pertinentes. Confira trânsito, vínculo com o Estado, dupla incriminação e demais condições; na transferência de pessoa, examine manifestação de vontade e concordância de ambos os Estados. Não converta extradição, transferência e homologação em um só pedido nem prometa transferência como direito automático. Se o objeto for extradição ou procedimento penal específico, indique a competência e o rito próprios antes de redigir, sem usar o formulário civil como substituto.

3. CONSTRUÇÃO ARGUMENTATIVA — apresente quadro objeto/instrumento/base/autoridade/canal/prova. Confira a autoridade central especificamente designada e as exigências do país, inclusive tradução, formulário, autenticidade, uso permitido e sigilo. Em pedidos civis sob as Convenções da Haia de Citação e de Provas, examine Portaria MJSP 1.195/2026 e a via direta nos seus limites, com registro e atualização quando exigidos; ela não se aplica indistintamente à assistência penal. Na cooperação de provas, descreva finalidade judicial e diligência específica, limites e privilégios; não peça busca genérica de patrimônio ou dados sem justificativa.
Separe comunicação policial por Interpol e redes de contato da cooperação jurídica necessária à produção/uso da prova ou à constrição. Interpol não substitui juiz, tratado ou homologação, e o canal brasileiro não deve ser atribuído por padrão à PCDF/PRF. Verifique a atuação pertinente da Polícia Federal e a via institucional adequada; o advogado não se apresenta como autoridade policial ou central. Redes de Ministérios Públicos e outros órgãos também não dispensam requisitos legais da medida.
Se houver sigilo bancário, dados pessoais, especialidade, dupla incriminação ou restrição ao uso, verifique a regra realmente aplicável à modalidade e ao país. Não trate todos os obstáculos como idênticos nem prometa resultado estrangeiro. Justifique urgência e medida proporcional, preservando defesa, terceiros e integridade/rastreabilidade da prova, com documentação de origem e cadeia de custódia quando pertinente.

4. EXPOSIÇÃO ESTRUTURADA — redija a petição correspondente à direção e à posição do cliente: endereçamento correto, processo e representação, fatos, objeto delimitado, base e instrumento, requisitos, prova/anexos, urgência, canal e pedidos em letras. Na ativa, a parte pode requerer à autoridade legitimada a formulação/transmissão; não emita em seu próprio nome ordem estatal reservada. Na passiva, prepare defesa ou manifestação perante a autoridade/juízo competente, distinguindo controle de admissibilidade, execução local e mérito estrangeiro. Não substitua a atuação judicial por parecer à Autoridade Central.
Inclua pedido de tutela, cooperação emergencial ou efeito sobre o processo somente com fundamento específico. No civil, confira CPC, arts. 313 e 377, sem suspensão automática por qualquer pedido internacional. Discrimine fase de identificação, envio, recebimento, execução e retorno; eventual comunicação direta admitida não autoriza divulgação indevida. Nenhum contato ou envio externo é realizado apenas pela geração da minuta.

5. FORMULAÇÃO FINAL — entregue minuta e checklist: objeto e direção; posição/legitimidade; países e base vigente; autoridades/canal; documentos, tradução e sigilo; urgência e proporcionalidade; direitos e limites de uso; custos/prazos comprovados; retorno e providência seguinte. Se a medida ou instrumento estiverem inadequados, explique o problema e proponha a correção executável. Não declare tratado aplicável sem conferir, nem pedido enviado, ativo bloqueado, pessoa transferida ou prova obtida sem evidência.

DADOS DO CASO — usar ou solicitar:
- PROCESSO: número, juízo ou autoridade no Brasil, natureza, fase, investigação e decisões relevantes; processo estrangeiro relacionado.
- REQUERENTE: pessoa ou órgão, posição como autor/réu/MP/investigado/vítima/defesa, poderes e representação.
- ADVOGADO: nome e OAB.
- COOPERAÇÃO: tipo e direção, países, objeto exato, tratado/MLAT ou outro fundamento, autoridade central e canal a conferir.
- ATIVOS/PROVAS: tipo, país, localização/instituição, titular, valor estimado e moeda quando conhecidos; relação com os fatos, documentos e meio de obtenção lícito.
- URGÊNCIA E ADICIONAIS: risco de dissipação/destruição/prazo, investigação paralela, sigilo e restrições de uso, pedidos anteriores e respostas, direitos de terceiros e particularidades; em execução penal, sentença, pena restante, vínculo, vontade e consentimentos pertinentes.

Ferramenta de apoio: o advogado confere fatos, fontes, instrumento, competência e documentos antes do uso.

## Dicas

• Comece pelo objeto, direção e posição do cliente; auxílio direto não é atalho para contornar delibação ou reserva judicial.
• Confira tratado ou outro fundamento, autoridades e canal próprios. DRCI, Ministério Público e via direta não são intercambiáveis por conveniência.
• O art. 8º da Lei 9.613 trata de pedido estrangeiro para medidas no Brasil; ativos no exterior dependem da via e da decisão competentes.
• Cooperação policial e Interpol não substituem a formalização e as garantias da medida jurídica; preserve finalidade, sigilo e rastreabilidade da prova.
• Extradição, transferência da pessoa e transferência da execução da pena têm pressupostos distintos. Não prometa resultado automático ou confunda envio de pedido com cumprimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
