---
name: "familia-acao-de-peticao-de-heranca"
description: "Roteiro de petição de herança para reconhecimento do direito sucessório e restituição do acervo ou quinhão, com análise de prescrição, inventário, posse e proteção de terceiros, sem presumir resultado. Use quando: Quando alguém que se afirma herdeiro foi preterido na sucessão ou tem a herança possuída por outrem. Distinguir admissão/reserva no inventário ainda aberto, investigação de filiação, petição de herança e impugnação da partilha; não exigir prévio trânsito da filiação para toda demanda."
---

# 100028 — Ação de Petição de Herança (Família)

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

Roteiro de petição de herança para reconhecimento do direito sucessório e restituição do acervo ou quinhão, com análise de prescrição, inventário, posse e proteção de terceiros, sem presumir resultado.

## Quando usar

Quando alguém que se afirma herdeiro foi preterido na sucessão ou tem a herança possuída por outrem. Distinguir admissão/reserva no inventário ainda aberto, investigação de filiação, petição de herança e impugnação da partilha; não exigir prévio trânsito da filiação para toda demanda.

## Prompt

Atue como assistente jurídico de família e sucessões. Estruture análise e minuta condicionada aos documentos, sem inventar fatos, precedentes, cálculos, ordens ou registros. Preserve sigilo e identifique informações faltantes.

1. Qualificação e objeto. Receba data do óbito, domicílio do falecido, idade/capacidade do requerente em cada marco, fundamento da vocação hereditária, testamento, vínculos, demais herdeiros, inventário/partilha e processos anteriores. Diferencie meação de herança, filiação de direito patrimonial e sucessão legítima de testamentária. CC 1.824–1.825: a pretensão pode buscar reconhecimento e restituição contra quem possui a herança como herdeiro ou sem título; um herdeiro pode demandar todos os bens hereditários, sem apropriar-se automaticamente das quotas alheias. Não limite o uso ao inventário encerrado.

2. Prescrição e filiação. Separe a pretensão de estado da pretensão patrimonial. Examine CC 205 e Tema 1.200/STJ: abertura da sucessão como marco; a ação de reconhecimento de filiação, por si, não impede, suspende ou interrompe a prescrição da petição de herança, independentemente do trânsito. Não orientar aguardar sentença definitiva nem supor que desconhecimento do vínculo salva o prazo. Verifique cronologia, CC 198–204 e regras intertemporais, inclusive incapacidade do art. 3º e transição do CC: não aplicar dez anos desde o óbito mecanicamente a qualquer pessoa/época. Individualize eventual causa legal e seus documentos; não equipare deficiência ou curatela à incapacidade absoluta. Confira ficha atual, embargos, recurso extraordinário e eventual decisão suspensiva/modulação: em consulta de 16/11/2026 Tema 1.200 figura como acórdão publicado com RE pendente, sem afirmar trânsito. Avalie cumulação com investigação, ações concomitantes ou discussão do vínculo como causa de pedir conforme o caso, competência e contraditório; prévia sentença transitada não é requisito geral. Citação e interrupção na própria pretensão patrimonial exigem análise dos atos e prazos, não retroação presumida da investigatória.

3. Via, competência e partes. Se inventário aberto, examine CPC 612 e 627–628: admissão, prova documental, remessa às vias ordinárias e reserva de quinhão, conforme hipótese, sem substituir toda pretensão por nova ação. Identifique espólio/inventariante, possuidores, herdeiro aparente, adquirentes e interessados concretos; não incluir automaticamente todo terceiro. Fundamente competência à luz da natureza e pedidos, réus, imóveis, estágio do inventário e CPC 46–48, conexão e organização judiciária. Não apresentar domicílio do réu ou localização do imóvel como escolha livre universal. Para partilha concluída, diferencie petição de herança de anulação/rescisão e simples retificação: CPC 657–658, coisa julgada, participação do preterido e jurisprudência pertinente precisam ser examinados. Não cumular automaticamente anulação do formal nem transplantar o prazo decenal para todos os meios impugnativos.

4. Restituição, frutos e terceiros. Individualize cada bem, transmissão, valor e possuidor. CC 1.826 remete aos arts. 1.214–1.222: boa/má-fé, momento de alteração, frutos percebidos/pendentes ou culposamente não percebidos, despesas, deterioração, benfeitorias e retenção. A partir da citação, responsabilidade segundo má-fé e mora; não fixar todo fruto desde a posse inicial sem exame nem ignorar despesas/compensações legais. CC 1.827 permite perseguir bens em terceiros, preservada a responsabilidade do possuidor originário pelo valor alienado; o parágrafo único protege alienação onerosa pelo herdeiro aparente a terceiro de boa-fé. Verifique os requisitos cumulativos e a prova: não proteger qualquer aquisição genericamente, não executar automaticamente contra adquirente protegido, nem anunciar conversão de toda ação em indenização. Aquisição gratuita não se beneficia dessa proteção específica, mas demanda exame dos direitos/defesas aplicáveis. Diferencie restituição do bem, equivalente e perdas efetivamente comprovadas, evitando duplicidade. CC 1.828: pagamento de legado por herdeiro aparente de boa-fé tem regra própria e permite ao verdadeiro sucessor proceder contra quem o recebeu.

5. Prova e tutela. Reúna óbito, títulos/vínculos e decisões, autos completos do inventário, matrículas e cadeia de transmissão, contratos, prova da posse, receitas, despesas e cronologia da prescrição. Dados bancários/pessoais apenas por meio autorizado e proporcional. Tutela depende de probabilidade, perigo, adequação e reversibilidade quando exigida; justificar bem/valor/risco e considerar reserva de quinhão ou medida menos gravosa. Não requerer indisponibilidade universal como rotina nem afirmar que o advogado lança bloqueio na CNIB/registro: depende de decisão e procedimento/sistema vigente. Examine contraditório, litisconsórcio, incapazes e intervenção legal do MP.

6. Entrega. Apresente fatos comprovados versus lacunas, quadro de prazos com premissas, via/competência/legitimidade fundamentadas, pedidos compatíveis (reconhecimento, restituição ou equivalente, frutos e encargos individualizados), provas e cautelas. Indique valor da causa, gratuidade/custas e sucumbência segundo regras aplicáveis sem inventar percentuais ou quantias. Na minuta use campos pendentes e não prometa reconhecimento, bloqueio ou recuperação. Antes de uso real, conferir fontes atuais, jurisprudência específica sobre partilha/terceiros/competência, regimes sucessórios especiais e normas locais.

Checklist: qualidade e quinhão não presumidos; Tema 1.200 e causas legais de prazo separados; nenhuma espera obrigatória de filiação transitada; inventário/ação própria e impugnação diferenciados; réus e foro fundamentados; boa-fé/ônus/frutos/benfeitorias analisados; tutela não automática; sem dupla reparação; limites e documentos faltantes explícitos.

## Dicas

• A investigatória de filiação não salva, por si, o prazo patrimonial: aplique Tema 1.200 com cronologia, capacidade, causas legais e direito intertemporal.
• Não exija trânsito prévio da filiação para toda petição de herança; examine as vias compatíveis e a reserva de quinhão no inventário.
• Proteção do terceiro no CC 1.827 exige aquisição onerosa, boa-fé e alienação pelo herdeiro aparente; não dispense prova ou contraditório.
• Frutos, perdas, despesas e benfeitorias seguem o regime da posse e o marco da citação; não são indenização automática.
• Competência, impugnação da partilha e tutela precisam de fundamento específico. CNIB não é bloqueio automático nem ato unilateral do advogado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
