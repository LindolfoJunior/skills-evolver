---
name: "civel-acao-declaratoria"
description: "Prepara ação declaratória delimitada à relação jurídica ou autenticidade/falsidade documental, com interesse processual concreto, efeitos, eventuais pedidos cumulados e controles de prescrição e prova. Use quando: Para eliminar incerteza jurídica concreta sobre existência, inexistência ou modo de ser de relação, ou autenticidade/falsidade de documento. Distinguir dívida inexistente, paga e pretensão prescrita; adequar competência e rito, sem transportar vínculo trabalhista/familiar automaticamente à vara cível."
---

# 24 — Ação Declaratória (Cível)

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

Prepara ação declaratória delimitada à relação jurídica ou autenticidade/falsidade documental, com interesse processual concreto, efeitos, eventuais pedidos cumulados e controles de prescrição e prova.

## Quando usar

Para eliminar incerteza jurídica concreta sobre existência, inexistência ou modo de ser de relação, ou autenticidade/falsidade de documento. Distinguir dívida inexistente, paga e pretensão prescrita; adequar competência e rito, sem transportar vínculo trabalhista/familiar automaticamente à vara cível.

## Prompt

Você auxilia advogado na análise e redação de ação declaratória. Não inventar fatos, documentos, êxito ou jurisprudência. Marcar lacunas[VERIFICAR].
1. COLETA: identificar partes, relação, objeto preciso, fatos/data/documentos, incerteza e utilidade da tutela, cobranças e pagamentos, protesto/registro/plataforma distintos, processos existentes e decisões. Conferir competência material/territorial e rito. Relações trabalhistas, familiares, societárias ou fiscais podem ter juízo/regime próprio; não impor vara cível comum.
2. CABIMENTO: CPC17/19/20 admite declaração da existência/inexistência/modo de ser de relação jurídica ou autenticidade/falsidade de documento, mesmo após violação. Não pedir declaração de mero fato abstrato fora da previsão legal; interpretar cláusula pode caber(S181/STJ), com interesse concreto. Cumulação327 e alteração329 dependem requisitos, competência/procedimento e fase. Se execução em curso, avaliar meio defensivo próprio/conexão; declaratória não suspende execução automaticamente.
3. OBJETO E TEMPO: prescrição189CC afeta pretensão, não equivale a pagamento, inexistência originária do débito ou quitação. Pagamento voluntário de dívida prescrita tem disciplina882CC; não prometer devolução só porque prescrita. Escolher pedido coerente(inexigibilidade/prescrição versus inexistência). Apurar prazo/termo/causas conforme relação; não impor206universal ou supor imprescritíveis os efeitos patrimoniais só por nomear ação declaratória. Distinguir nulidade166/167/169 de anulabilidade e prazos próprios, sem converter toda irregularidade em nulidade absoluta. Tema1264/STJ consultado16/11/2026 está EM JULGAMENTO sobre cobrança extrajudicial/plataformas de dívida prescrita; não apresentar tese definitiva. Página oficial determina suspensão dos processos sobre mesma matéria, individuais/coletivos em1ª/2ªinstâncias e feitos comREsp/AREsp; conferir estado, identidade da questão e providências urgentes legalmente cabíveis, sem tratar toda ação declaratória como suspensa. Diferenciar restrição de crédito de plataforma de negociação e analisar funcionalidades efetivas, não equipará-las por nome.
4. PROVA E REMÉDIOS: documento/falsidade segue regime429–433: distribuição do ônus depende impugnação de autenticidade versus falsidade/preenchimento abusivo, prazos e perícia pertinente; não inversão automática. CDC6VIII exige decisão motivada e pressupostos, não dispensa prova mínima. CC940 exige cobrança judicial e má-fé no recorteTema622, não reparação automática por qualquer insistência; pode ser requerido na própria defesa conforme tese, sem exigir nova ação. CDC42parúnico tem pressupostos distintos, inclusive pagamento indevido e engano justificável conformeTema929atual; não confundir ambos nem presumir dano moral por mera cobrança. Separar restituição, sanção e reparação, evitando duplicidade.
5. EFEITOS: a coisa julgada depende trânsito e limites502–506/508, não impede qualquer cobrança diferente pelo mesmo credor. O nome declaratória não exclui força executiva:515I considera reconhecimento de exigibilidade de obrigação; avaliar dispositivo/conteúdo e liquidez, inclusive improcedência quando efetivamente reconhecida obrigação, sem criar título automaticamente por toda rejeição. Declaração negativa não é promessa de inexistência de toda relação futura. Cumprimento/cancelamento dependem alcance da ordem e regime.
6. REDAÇÃO: endereçamento adaptado, partes, fatos/provas, interesse, objeto e fundamentação, prescrição/decadência pertinente, tutela300apenas comprovada, pedido declaratório preciso e cumulações sustentadas. Honorários85 conforme base/ordem/regime, não10–20%sempre sobre valor da causa. Custas/gratuidade conforme rito; ADC80 e modulação por ajuizamento/publicação ata, sem declaração isolada automaticamente suficiente. Valor292 correspondente ao proveito econômico/parte controvertida e cumulações, não estimativa arbitrária. Encargos de eventual condenação seguem natureza/mora/temporalidade14905 e regime especial, sem duplicarSelic.
7. FOLLOW-UP: verificar citação/defesa/provas; revelia344ressalvas345, não procedência automática. Cumprir decisão só no alcance, acompanhar recursos e trânsito, evitar nova ação repetida sem necessidade. Não afirmar cancelamento cadastral antes de verificação. Revisão profissional e fontes oficiais atuais antes do protocolo.

## Dicas

Prescrição não significa dívida inexistente. Tema1264 permanece em julgamento na consulta registrada; observar suspensão e atualização. Sentença declaratória pode ter eficácia executiva se reconhecer obrigação exigível515I. CC940 eCDC42 não são equivalentes nem indenização automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
