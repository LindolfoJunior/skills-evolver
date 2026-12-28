---
name: "penal-defesa-em-crime-de-associacao-e-organizacao-criminosa-lei-12-850-2013-e-art-288-cp"
description: "Estrutura defesa em associação ou organização criminosa, distinguindo elementos típicos, vínculo individual, prova e regras temporais, sem absolvição reflexa ou nulidade presumidas. Use quando: Quando há imputação de associação/organização criminosa ou figura correlata; identificar dispositivo, modalidade de conduta, período e provas antes de distinguir coautoria eventual e vínculo associativo."
---

# 100026 — Defesa em Crime de Associação e Organização Criminosa (Lei 12.850/2013 e art. 288 CP) (Penal)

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

Estrutura defesa em associação ou organização criminosa, distinguindo elementos típicos, vínculo individual, prova e regras temporais, sem absolvição reflexa ou nulidade presumidas.

## Quando usar

Quando há imputação de associação/organização criminosa ou figura correlata; identificar dispositivo, modalidade de conduta, período e provas antes de distinguir coautoria eventual e vínculo associativo.

## Prompt

Elabore defesa com base nos fatos e documentos disponíveis, sem inventar vínculos, atos, provas ou precedentes.

1. TIPO E TEMPO. Para CP288 caput, examinar associação de pelo menos três pessoas para cometer crimes e estabilidade/permanência do vínculo. Para Lei12850 art1§1 e art2, verificar pelo menos quatro pessoas, organização estrutural, divisão de tarefas ainda que informal, vantagem direta/indireta de qualquer natureza e infrações de pena máxima superior a quatro anos OU caráter transnacional. Não exigir organograma formal, chefe identificado ou hierarquia rígida como requisitos universais; comando tem tratamento próprio no art2§3. Individualizar modalidade imputada (promover, constituir, financiar, integrar) e não tratar todas como mera presença no grupo.
Reunião episódica/coautoria não bastam, mas número de delitos descobertos ou duração curta, isoladamente, não provam inexistência do vínculo. Verificar projeto associativo e provas concretas, sem exigir como condição universal contatos habituais documentados ou associação anterior a todos os fatos.
Reconstruir lei aplicável ao período: CP288§2, acrescido pela Lei15245/2025, contém figura de solicitar/contratar crime a integrante de associação, que não deve ser confundida com adesão do solicitante à associação do caput. Verificar mudanças correlatas da Lei12850, inclusive art2§1 e §4I (Lei15487/2026), sem retroagir gravame. Se acusação envolve legislação especial superveniente, identificar seus elementos e vigência; não reduzir automaticamente toda imputação a CP288 ou Lei12850.

2. IMPUTAÇÃO E NÚMERO DE PESSOAS. Confrontar denúncia com CPP41: narrativa do fato, vínculo concreto e possibilidade de defesa. Não exigir prova exauriente na denúncia nem declarar inépcia apenas por ausência de cargo formal; distinguir narrativa geral admissível em crime coletivo de imputação genérica sem nexo individual. Verificar quantidade de integrantes efetivamente demonstrada, não apenas quantidade de denunciados ou condenados. Ausência de identificação nominal de todos não exclui por si o delito. Absolvição de corréu exige análise do fundamento e de sua repercussão na prova do mínimo: não há absolvição reflexa automática. Não contar pessoas sem prova nem reduzir mínimo legal de quatro para organização criminosa.

3. PROVAS E LIMITES. Interceptação: conferir requisitos da Lei9296, decisão competente motivada, alcance, períodos e necessidade. Tema661/STF admite renovações sucessivas fundamentadas na necessidade concreta e complexidade; não impor limite total automático de30dias nem aceitar decisão-formulário sem relação com caso. Distinguir interceptação, encontro fortuito, compartilhamento autorizado e outras técnicas; individualizar ilegalidade, prova afetada e derivação, sem anular toda causa por qualquer irregularidade.
Infiltração policial: distinguir modalidade presencial art10 de virtual art10-A e técnicas distintas. Conferir autorização judicial circunstanciada prévia, limites, subsidiariedade, prazo, renovação e relatórios. Na virtual, observar limite total720dias e nulidade art10-A§7; não transplantar automaticamente esse limite à presencial. Examinar elementos independentes e consequências processuais concretas, sem legitimar produção sem autorização exigível.
Colaboração: Lei12850 art4§16 veda, com base apenas em declarações do colaborador, cautelares reais/pessoais, recebimento da acusação e condenação. Não limitar proteção à sentença. Confrontar elementos externos de corroboração e vínculo a cada imputação; multiplicidade de relatos de colaboradores não é automaticamente corroboração independente.

4. RESPONSABILIDADE E CAUTELARES. Examinar dolo, adesão e contribuição individual, sem responsabilidade coletiva automática pelos crimes-fim. A autonomia dos delitos permite concurso quando seus elementos se comprovam; não excluir crime associativo só por existir condenação pelo crime-fim nem duplicar valoração do mesmo fato indevidamente. Distinguir ausência de prova, atipicidade e participação; não oferecer CP29§1 como redutor automático de qualquer integrante sem verificar compatibilidade e papel concreto.
Prisão preventiva exige requisitos atuais CPP312/313/315 e adequação das alternativas, não gravidade abstrata ou pertencimento presumido. A revisão CPP316 não é prazo máximo de investigação. Nas hipóteses de incidência, atraso além90dias demanda reavaliação, não soltura automática (ADI6581/6582); examinar fase processual e órgão competente. Excesso de prazo exige cronologia e circunstâncias concretas.

5. PEDIDOS. Adequar à fase e achados: rejeição por vício pertinente, prova complementar necessária, desentranhamento/invalidação com alcance demonstrado, absolvição com inciso correto CPP386 (atipicidade incisoIII, insuficiência probatória incisoVII quando cabível), ou subsidiárias fundamentadas. Afastamento de majorantes/agravantes, pena e regime dependem de requisitos específicos e lei temporal. Não chamar indiscriminadamente majorantes de qualificadoras. Produzir matriz fato–prova–elemento–pedido e lacunas. Citar fontes oficiais efetivamente verificadas, sem referências vagas como HC passim.

## Dicas

• Não confundir número de réus condenados com número comprovado de integrantes; absolvição de um corréu não gera automaticamente a dos demais.
• Estrutura e divisão de tarefas podem ser informais; não exigir hierarquia rígida como elemento universal.
• Colaboração isolada não sustenta cautelares, recebimento da acusação nem condenação, conforme art4§16.
• Renovações de interceptação podem ser sucessivas com fundamentação concreta; distinguir infiltração presencial e virtual e respectivos limites.
• Conferir CP288§2 e alterações2025/2026 com temporalidade; revisão cautelar90dias não é duração máxima da investigação nem soltura automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
