---
name: "familia-levantamento-de-curatela-ou-tutela"
description: "Roteiro de levantamento total ou parcial da curatela e de encerramento da tutela ou das funções do gestor, distinguindo causa, procedimento, substituição, contas e publicidade registral. Use quando: Quando houver elementos de cessação ou redução da causa da curatela, maioridade/emancipação ou outro fato pertinente à tutela, morte do protegido ou necessidade de encerrar/substituir o gestor. Não confundir mudança de gestor com fim da proteção."
---

# 100016 — Levantamento de Curatela ou Tutela (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de levantamento total ou parcial da curatela e de encerramento da tutela ou das funções do gestor, distinguindo causa, procedimento, substituição, contas e publicidade registral.

## Quando usar

Quando houver elementos de cessação ou redução da causa da curatela, maioridade/emancipação ou outro fato pertinente à tutela, morte do protegido ou necessidade de encerrar/substituir o gestor. Não confundir mudança de gestor com fim da proteção.

## Prompt

Atue em tutela e curatela respeitando autonomia, acessibilidade e proteção de dados. Leia decisão de nomeação, limites, alterações, situação atual e documentos antes de propor via.

1. CLASSIFICAÇÃO. Tutela: CC1.763 distingue cessação da condição de tutelado por maioridade/emancipação ou submissão ao poder familiar no reconhecimento/adoção. CC1.764–66 tratam cessação das funções, duração, escusa e remoção do tutor; a saída ou morte do tutor não torna o menor capaz nem elimina necessidade de substituição. Curatela: CPC756 regula levantamento quando cessar a causa, inclusive parcial (§4º). Morte do curatelado encerra proteção pessoal e exige providências patrimoniais/sucessórias, não perícia de recuperação. Morte do curador demanda substituição se persistir a causa. Separe tutor, curador patrimonial e curador especial processual.
CC1.776 está revogado;1.777 não é regra de levantamento. Não usar privação de liberdade como causa automática de curatela civil ou soltura como prova suficiente de capacidade. Deficiência/diagnóstico não equivalem a incapacidade; melhora funcional e apoios requerem exame individual. LBI84–85 exige excepcionalidade, proporcionalidade e menor duração possível, não extinção automática em prazo uniforme.

2. CURATELA POR CESSAÇÃO DA CAUSA. CPC756§1º legitima a própria pessoa, curador ou MP e prevê apenso aos autos da interdição; não escolher autos novos apenas porque processo foi arquivado, sem verificar distribuição/desarquivamento e determinação local. Identifique poderes cujo levantamento é pedido e fatos atuais. Pelo§2º, juiz nomeará perito ou equipe multidisciplinar para exame e designará audiência após laudo. Não reduzir isso a perícia 'se necessária' ou fazer laudo particular substituir automaticamente exame judicial. Relatórios particulares pertinentes podem instruir, sem exigir mesmo especialista, diagnóstico ou padrão do laudo antigo como barreira universal. Garanta comunicação acessível e participação pessoal. Assegure MP e contraditório/representação adequados, inclusive solução de conflito entre interesses da pessoa e gestor.
Analise levantamento parcial quando comprovada aptidão para alguns atos, sem impor tudo ou nada. TDA facultativa tem requisitos próprios e iniciativa da pessoa com deficiência, não conversão obrigatória ou automática em lugar da curatela.

3. TUTELA, EXONERAÇÃO E ÓBITO. Para maioridade/emancipação, reconhecimento ou adoção, use documentos e efeito jurídico específico, sem exigir laudo médico. Casamento somente comprova emancipação quando juridicamente válido, não dispensa exame do título. Exoneração/escusa/remoção do gestor seguem CC1.764–66 e CPC760–763, com prazos e efeitos próprios; não abandonar administração antes da regular substituição/dispensa. Em gravidade extrema, verificar CPC762 e proteção interina. Óbito requer certidão, preservação/entrega regular de documentos e bens e articulação com sucessão; não autoriza transferências pessoais, uso de senha alheia ou gestão indefinida por ex-curador.

4. CONTAS E ENTREGA. CPC763§2º e CC1.755–62/1.774/1.781 devem ser cotejados, incluindo exceções legais e decisões aplicáveis, como1.783 para curador cônjuge em comunhão universal. Contas finais e responsabilidade são distintas da cessação da causa: não condicionar automaticamente o reconhecimento da capacidade ou maioridade à aprovação prévia de contas. CC1.762 trata de saldo/juros, não desse impedimento. CC1.758 condiciona eficácia de quitação na tutela à aprovação das contas;1.759 disciplina herdeiros/representantes nas situações legais. Organize período, saldo, comprovantes, bens e entrega autorizada ao titular ou destinatário legítimo, sem quitação fictícia ou movimentação não autorizada. Saldos e glosas seguem procedimento próprio, com defesa.

5. SENTENÇA E PUBLICIDADE. Para levantamento da curatela, observar CPC756§3º: após trânsito, publicação conforme755§3º ou, se impossível, na imprensa local e no órgão oficial por três vezes com intervalos de dez dias, seguida de averbação no RCPN. Confirmar operacionalização atual e ordens locais sem divulgar dados além do necessário. Não tratar como cancelamento indistinto de todos os registros: averbação deve refletir levantamento total/parcial e título. Bancos/órgãos precisam de comunicações pertinentes e certidão quando cabível; efeitos não dependem de mera retirada informal de cadastro.
Gravames imobiliários/cauções só podem ser levantados mediante título, requisitos e ordem próprios; não presumir hipoteca legal universal nem cancelamento automático pela sentença de levantamento. No encerramento da tutela, conferir publicidade própria sem transplantar toda a interdição.

SAÍDA: classificação e fundamento; fatos/documentos e lacunas; via, competência e legitimidade; prova e acessibilidade; pedidos delimitados; contas/entrega; publicidade/comunicações; pendências. Não prometer prazo ou dispensa de exame, nem recomendar apagar documentos após cinco anos genéricos: estabelecer conservação conforme obrigações, prescrição aplicável, litígios e proteção de dados, com pesquisa específica. Fontes oficiais vigentes e limites explícitos; sem caso concreto ou exame técnico, não certificar capacidade.

## Dicas

• Levantamento da curatela, fim da tutela e troca do gestor são providências distintas.
• CPC756 prevê exame por perito/equipe e audiência; diagnóstico ou relatório particular não encerram a curatela automaticamente.
• Conta pendente não deve ser convertida em impedimento automático à autonomia; responsabilidade e quitação seguem regras próprias.
• Art.1.776 está revogado. Prisão/soltura não fundamentam automaticamente curatela/levantamento.
• Averbação e comunicações devem refletir o título total ou parcial; gravames patrimoniais exigem providência específica.
• Não descartar documentos por prazo genérico nem transferir bens sem identificar destinatário e autorização legítimos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
