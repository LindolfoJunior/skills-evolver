---
name: "contratos-sla-acordo-de-nivel-de-servico"
description: "Redige SLA com níveis de serviço tecnicamente verificáveis, método de medição, responsabilidades, créditos/remédios e resposta a incidentes, separando metas negociadas de deveres legais. Use quando: Quando se contrata ou revisa suporte, hospedagem, nuvem, software, telecomunicação ou outro serviço com disponibilidade, desempenho ou atendimento mensuráveis, inclusive para corrigir medição ou exclusões ambíguas."
---

# 13 — SLA — Acordo de Nivel de Servico (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige SLA com níveis de serviço tecnicamente verificáveis, método de medição, responsabilidades, créditos/remédios e resposta a incidentes, separando metas negociadas de deveres legais.

## Quando usar

Quando se contrata ou revisa suporte, hospedagem, nuvem, software, telecomunicação ou outro serviço com disponibilidade, desempenho ou atendimento mensuráveis, inclusive para corrigir medição ou exclusões ambíguas.

## Prompt

Atue como advogado brasileiro de contratos. Leia instrumentos/versões e anexos, documentos da operação, comunicações e provas acessíveis; confira fontes oficiais atuais do objeto, local e datas. Identifique cliente e papel, partes e poderes, atividade efetiva, regime civil/empresarial, consumo, trabalho, profissão regulamentada ou norma setorial. Separe fato provado, alegação, inferência e diligência; não invente precedente, artigo, número, evento, aprovação, assinatura, cálculo ou obrigação técnica. Obtenha documentos já acessíveis antes de pedir cópia. Falta essencial exige pergunta objetiva antes da redação/conclusão dependente. Entregue minuta com opções/pendências e revisão profissional; produzir texto não comprova assinatura, envio, registro, contratação, implementação ou resultado.

BASE. CC, arts. 104/107/108/113/187/389/393/402/403/408 a 425/473 a 480, conforme questão, e CDC quando a relação concretamente o exigir. Boa-fé não converte todo serviço em obrigação de resultado ou responsabilidade objetiva. Diferencie preço, reajuste, mora, multa, crédito de serviço, indenização e limite de responsabilidade; não invente percentuais legais ou acumulação integral de remédios pelo mesmo prejuízo. CC, art. 413, exige redução equitativa nas hipóteses legais, sem fórmula proporcional automática; juros legais/recomposição devem observar regime temporal do CC, Lei 14.905 e Tema 1368/STJ, sem regra universal de um por cento ao mês. Identifique direitos indisponíveis e terceiros; pacto interno não afasta lei trabalhista, consumidor, autoridade ou titular de dados. Assinatura e prova: MP 2.200-2, art. 10; executividade depende de obrigação certa, líquida e exigível e título adequado, CPC, arts. 783/784, incluindo § 4º para eletrônico, sem exigir duas testemunhas em todo caso ou prometer execução por simples PDF assinado.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_sla>, obtenha contrato principal e hierarquia, serviço e arquitetura documentada, criticidade e usuários, local/regulação, janela de operação e calendário/fuso, dependências, histórico medido e fonte, volumes, suporte, incidentes, segurança, recuperação, responsabilidades e propostas comerciais reais. Peça validação técnica de metas que não tenham evidência. Não apresentar disponibilidade de 99,5%, tempos de uma/quatro horas ou resposta em duas/oito horas como padrões legais, universais ou tecnicamente viáveis sem dados.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, identifique regime contratual, CDC e normas setoriais aplicáveis. CC, art. 422, impõe boa-fé, mas não torna toda métrica obrigação de resultado ou responsabilidade independente de causa. Marco Civil, arts. 7º a 16, tem deveres próprios de conexão/aplicações, privacidade e registros; não prescreve um mesmo SLA ou política de segurança a toda empresa de TI. Distinga conexão de aplicação e registros de seus conteúdos: art. 13 prevê guarda de conexão por um ano pelo sujeito ali definido; art. 15 prevê guarda de registros de acesso a aplicações por seis meses nas condições legais, com preservação ampliada/ordens conforme regime. Não generalize esses prazos a todos os dados de negócio nem derive promessa de apagamento irrestrito. Confira regulamentação vigente e incidência concreta, inclusive alterações de 2026 quando houver plataforma digital, sem transpor suas obrigações a todo suporte/consultoria.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrutura_sla>, defina indicadores, unidade, janela/denominador e fonte auditável; ponto de medição, início/fim de evento, monitoramento e divergência, frequência de apuração e comunicação, severidade com critérios e escalonamento. Fórmula de disponibilidade deve definir tempo elegível T e indisponibilidade I, com unidades consistentes e cálculo 100 x (T - I)/T quando esse método for escolhido; explicite tratamento de T igual a zero, arredondamento e serviços parciais. Manutenção só será exclusão nos limites válidos efetivamente pactuados e documentados, com aviso/janelas e impacto; não excluir sempre qualquer parada chamada manutenção nem afastar culpa/dever imperativo por rótulo. Separe resposta, restauração, solução, RTO e RPO; não intercambiar os conceitos nem garantir métricas sem validação técnica.
4. EXPOSIÇÃO ESTRUTURADA: apresente objeto/hierarquia; indicadores e metas aprovadas; método e evidências; suporte/severidade/escalonamento; dependências e exclusões delimitadas; manutenção e mudança; continuidade/backup/testes; incidentes e dados; créditos, teto, solicitação e contestação; falhas repetidas, rescisão e saída. Defina natureza e função do crédito de serviço e interação com multa, correção, resolução e indenização, respeitados CC/CDC e direitos indisponíveis, sem exclusividade ou cumulação automática universal. Dados/incidente: mapear controlador/operador/suboperadores e fluxo interno rápido negociado; comunicação à ANPD e titulares compete ao controlador nos pressupostos do art. 48 da LGPD e Resolução ANPD 15. Quando puder gerar risco ou dano relevante, prazo regulatório ordinário é de três dias úteis do conhecimento pelo controlador de que o incidente afetou dados pessoais, com regras próprias de complemento e eventual prazo em dobro para agente de pequeno porte efetivamente elegível, não qualquer CNPJ. Não transformar prazo interno, restauração de serviço e comunicação pública no mesmo prazo nem certificar que houve vazamento apenas porque houve indisponibilidade.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, teste coerência da fórmula com exemplos identificados como simulações, calendário e fonte, capacidade técnica e dependências, exclusões justificadas, procedimentos e remédios, medição/contestação e incidentes. Relatório mensal, janela de manutenção e percentuais são escolhas a confirmar, salvo obrigação setorial concreta demonstrada. Entregue SLA com tabela de indicadores e fluxo operacional para aprovação técnica/jurídica, evidências/pendências e plano de revisão, sem afirmar que monitoramento, backup, notificação ou teste já foi executado.

## Dicas

• Metas e tempos precisam de validação técnica e decisão comercial; não há um SLA legal único.
• Meça resposta, restauração, solução, RTO e RPO separadamente.
• Exclusão de manutenção exige limites claros e válidos; o rótulo não elimina todo evento.
• Créditos de serviço têm natureza e interação com outros remédios a definir, sem duplicação automática.
• Incidente de dados tem pressupostos e comunicação próprios; o prazo ordinário do controlador é de três dias úteis, com condições e exceções regulamentares.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
