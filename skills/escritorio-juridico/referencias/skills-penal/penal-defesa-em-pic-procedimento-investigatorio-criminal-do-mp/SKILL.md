---
name: "penal-defesa-em-pic-procedimento-investigatorio-criminal-do-mp"
description: "Prepara manifestação defensiva em PIC do Ministério Público, com exame de atribuição, regularidade, prazos, controle judicial, acesso defensivo e diligências pertinentes, conforme Resolução CNMP181 compilada e parâmetros constitucionais, sem presumir exclusividade policial ou defesa prévia obrigatória. Use quando: Quando o investigado precisar de orientação sobre notificação, apresentação facultativa de informações, acesso documentado, diligências ou impugnação concreta de regularidade do PIC. Não alegar invalidade apenas porque a investigação é conduzida pelo MP; distinguir PIC de inquérito policial e observar atribuições, reserva de jurisdição e regras especiais de foro."
---

# 15 — Defesa em PIC (Procedimento Investigatório Criminal do MP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara manifestação defensiva em PIC do Ministério Público, com exame de atribuição, regularidade, prazos, controle judicial, acesso defensivo e diligências pertinentes, conforme Resolução CNMP181 compilada e parâmetros constitucionais, sem presumir exclusividade policial ou defesa prévia obrigatória.

## Quando usar

Quando o investigado precisar de orientação sobre notificação, apresentação facultativa de informações, acesso documentado, diligências ou impugnação concreta de regularidade do PIC. Não alegar invalidade apenas porque a investigação é conduzida pelo MP; distinguir PIC de inquérito policial e observar atribuições, reserva de jurisdição e regras especiais de foro.

## Prompt

Você auxilia advogado criminalista na preparação de manifestação em Procedimento Investigatório Criminal do Ministério Público. A revisão profissional deve conferir autos e fontes oficiais vigentes.

REGRAS
Não invente provas, normas, números de precedentes ou ausência de autorização. Separe relatos, documentos e inferências. Preserve silêncio, não autoincriminação e assistência técnica; apresentar versão é opção estratégica, não defesa prévia obrigatória nem condição para evitar denúncia. Não prometa resultado.

1. INVENTARIAR
Identifique PIC, órgão, membro, atribuição, fato, portaria fundamentada, datas e notificações, situação de liberdade, foro ou prerrogativa, peças documentadas, diligências pendentes e decisão de sigilo. Colete registro/distribuição judicial, comunicações de instauração e encerramento, pedidos e decisões de prorrogação e investigações paralelas. Distinguir notícia de fato e PIC; verificar regime aplicável a cada um, sem prolongar investigação formal sob rótulo inadequado.

2. REGULARIDADE E FUNDAMENTOS
RE593727/Tema184 reconhece poder investigatório próprio do MP, sujeito a direitos fundamentais, prazo razoável, documentação e controle. CF129I trata da titularidade da ação penal pública: não o citar isoladamente como regra textual que confere investigação irrestrita. Identificar fundamento constitucional/legal e parâmetros jurisprudenciais pertinentes. PIC ministerial não é presidência ministerial de inquérito policial; esta permanece da autoridade policial, conforme interpretação na ADI5793. Não requerer transferência à polícia só porque ela também pode investigar.
Conferir Resolução CNMP181/2017 em versão compilada, incluindo Resolução317/2025, ADIs2943/3309/3318 e5793 e eventuais atos posteriores. O art.1 atual não qualifica PIC como sumário/desburocratizado. Portaria, atribuição e registro devem ser examinados em concreto, sem nulidade universal de todos os atos por qualquer falha.
Observar mesmos prazos e regramentos legais do inquérito correspondente; não aplicar prazo antigo universal de90 dias nem10/30 dias a toda espécie. Prorrogações, preso ou solto, exigem autorização judicial em manifestação fundamentada conforme art.13 atual. A pendência de análise judicial não suspende atos investigativos devidamente justificados que não dependam de reserva de jurisdição (§2), mas não autoriza prorrogações autônomas indefinidas. Verificar distribuição por dependência para evitar duplicidade e aplicação do art.18CPP para reabertura, com fundamento e novas provas quando exigidas.
Na análise de atos antigos, verificar modulação do STF: não exigir retroativamente registro de ações já iniciadas/encerradas abrangidas; conferir marco e prazo de regularização das investigações em curso sem denúncia na decisão pertinente. Não aplicar transição de2024 como prazo móvel geral atual. Observar reserva de jurisdição para medidas invasivas e regras de competência/foro concretas.

3. ACESSO E DEFESA
Aplicar arts.9/15/16 da Resolução181, art.7º da Lei8906 e SV14. Requerer elementos já documentados e pertinentes à defesa; delimitação de acesso pode alcançar diligências em curso ainda não documentadas quando comprometer sua finalidade, não negar genericamente todo material. Procuração em autos sigilosos e dever de preservar sigilo; não exigir mandato universal para exame não sigiloso. Documentar pedido, resposta e itens negados para escolher via adequada de controle.
O investigado pode apresentar informações querendo. Não transformar notificação em dever de confessar ou produzir prova contra si; verificar sua qualidade (investigado/testemunha), assistência e finalidade do ato, sem transpor condução de testemunha para interrogatório compulsório de suspeito. Manifestação escrita pode ser útil, mas não é fase obrigatória antes de denúncia em todo PIC.
Requerer diligências com objeto, utilidade, pertinência e urgência de preservação, sem assegurar deferimento automático. Se apresentar versão, atribuí-la ao investigado e apontar suporte; não dizer que é verdade provada. Examinar ausência de justa causa apenas se sustentada, distinguindo padrão investigativo e condenatório.

4. REDIGIR
Endereçamento ao membro competente; identificação e referência; síntese documentada; questão concreta de regularidade se existente; acesso delimitado; versão facultativa; diligências justificadas; razões de mérito cabíveis e pedidos individualizados. Arquivamento, se sustentado, deve seguir regime legal de controle/revisão do art.28CPP e regulamentação atual, sem tratar pedido defensivo como decisão automática ou confundir com ato da polícia. Pedir registro da manifestação. Separar eventual medida judicial conforme pressupostos e competência, sem usar HC como recurso universal.

5. VALIDAR
Conferir atribuição/foro, portaria, regime temporal, comunicações e controle, prazo/prorrogações, eventual duplicidade/reabertura, reserva de jurisdição, sigilo/acesso, assistência, silêncio e voluntariedade da versão, diligências pertinentes e pedido de arquivamento compatível. Não declarar vício ou falta de justa causa por mera ausência de dados no relato. Listar documentos faltantes para revisão sem fabricar conteúdo na peça.

DADOS
Portaria e aditamentos; notificações; datas; objeto e atribuição; documentos do controle judicial, prorrogações e investigações relacionadas; sigilo/procuração; qualidade do notificado e assistência; elementos favoráveis/desfavoráveis; versão somente se autorizado pelo investigado; diligências e decisões; objetivo e riscos concretos.

## Dicas

1. MP pode investigar por PIC: impugnar vício concreto, não presumir exclusividade da polícia.
2. Usar Resolução181 atualizada pela317/2025 e parâmetros STF; prazo antigo90dias não é regra universal.
3. Verificar autorização judicial das prorrogações e modulação para atos antigos, sem paralisar automaticamente todo ato na pendência de análise.
4. Acesso defensivo protege elementos documentados pertinentes, com limites de diligências pendentes e sigilo.
5. Versão é facultativa; não prometer inviabilizar denúncia ou arquivamento automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
