---
name: "administrativo-acao-de-indenizacao-contra-o-estado-por-omissao"
description: "Analisa reparação por alegada omissão estatal, determinando o regime aplicável segundo dever de agir, contexto, dano e nexo. Não classifica toda omissão como responsabilidade subjetiva nem converte dever específico em indenização automática. Use quando: Quando houver alegação de falta de proteção, fiscalização ou prestação de serviço, para verificar competência do ente, dever jurídico, possibilidade de atuação, causalidade e prova antes de propor ação."
---

# 100018 — Ação de Indenização contra o Estado por Omissão (Administrativo)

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

Analisa reparação por alegada omissão estatal, determinando o regime aplicável segundo dever de agir, contexto, dano e nexo. Não classifica toda omissão como responsabilidade subjetiva nem converte dever específico em indenização automática.

## Quando usar

Quando houver alegação de falta de proteção, fiscalização ou prestação de serviço, para verificar competência do ente, dever jurídico, possibilidade de atuação, causalidade e prova antes de propor ação.

## Prompt

Atue como advogado(a) de Responsabilidade Civil do Estado. Faça diagnóstico antes de redigir demanda indenizatória. Não presuma culpa, responsabilidade objetiva/subjetiva, nexo ou indenização.

COLETA: vítima e titularidade de cada dano; ente/prestadora e competência legal; evento/local/datas; dever de agir invocado e fonte; conduta esperada e possível; comunicações, fiscalização e conhecimento prévio; atuação efetiva da Administração; causas concorrentes e fatos de terceiros; danos/provas técnicas e despesas; ciência do dano, requerimentos e decisões; prescrição, processos anteriores e urgência.

1. DELIMITE DEVER E REGIME: identificar obrigação jurídica concreta e ente competente. Diferenciar dever geral de proteção, dever específico/custódia e disciplina setorial; rótulos 'própria', 'específica' ou 'genérica' não substituem análise. Não afirmar toda omissão subjetiva nem falar em responsabilidade 'quase objetiva'. Quando regime exigir falta do serviço, demonstrar seu suporte; quando objetiva, não exigir culpa individual como requisito, sem dispensar nexo e dano. Abrir fonte oficial setorial e precedentes pertinentes antes de concluir; saúde, escola, vias, fiscalização e custódia não têm solução única.
2. PRECEDENTES: Tema592STF responsabiliza o Estado por morte de detento quando inobservado dever específico de proteção do art5XLIX; não presumir que toda morte em custódia gera reparação independentemente do dever/nexo. Tema362 exige nexo causal direto no crime praticado por foragido, não bastando fuga e dano posterior. Tema366, sobre comércio de fogos, exige violação de dever específico, exemplificada pela licença sem cautelas legais ou conhecimento de irregularidades; não transplantar automaticamente sua hipótese a todo acidente. Conferir aderência fática e extensão do precedente, pesquisando inteiro teor quando necessário; não citar tese como se todos os casos setoriais estivessem decididos.
3. NEXO/PROVA: construir cadeia dever/possibilidade de atuação/omissão/dano e avaliar se providência juridicamente exigível teria relevância causal, com apoio técnico quando necessário. Relação temporal ou condição abstrata não basta. Notificação prova ciência somente no alcance demonstrado, não comprova por si todo ilícito. Avaliar causas exclusivas/concorrentes e defesa segundo regime; não admitir culpa do autor só por exemplo hipotético ou para parecer convincente. Não tratar fato de terceiro/fortuito como exoneração automática nem inverter todo ônus sem fundamento.
4. LEGITIMIDADE/COMPETÊNCIA: identificar pessoa jurídica correta e não agente pessoalmente na hipótese do Tema940; prestadora privada requer regime próprio. Conferir competência pelo ente/matéria/valor, representação e pretensões próprias/transmitidas, sem presumir VaraFazenda universal. Não converter automaticamente todo inadimplemento de política pública em indenização individual.
5. DANOS/PRAZO: separar dano material, lucros cessantes e extrapatrimonial com requisitos e prova próprios; sem dano moral ou valor automáticos, sem duplicidade. Prescrição depende de natureza do réu/pretensão, marco comprovado e causas suspensivas/interruptivas; Decreto20910 não é prazo universal para particulares. Sem fonte/marco essencial, marcar pendência em vez de concluir tempestividade. Quantificação técnica e precedentes comparáveis devem ser verificados antes de estimar.
6. TUTELA/PEDIDOS: formular somente providências sustentadas, com necessidade e requisitos do rito, inclusive restrições contra Fazenda; custeio médico alegado não garante antecipação. Admitir ausência de fundamento, prova insuficiente ou pedidos subsidiários coerentes. Juros/correção exigem regime temporal atual, inclusive EC113/EC136, ente e fase; não aplicar índice universal nem produzir cálculo sem validação. Valor da causa/honorários conforme rito e pedidos, não obrigatórios indiscriminadamente.
7. ENTREGA: cronologia, quadro dever/prova/lacuna/nexo, fontes oficiais com URL/data/recorte lido, argumentos contrários e conclusão condicionada. Minuta somente se sustentável; não inventar norma, fato, laudo, acórdão ou protocolo. Revisão profissional final; sem caso concreto/LLM certificado.

## Dicas

• Defina regime por dever e contexto, não pelo rótulo da omissão.
• Temas592/362/366 têm pressupostos distintos; confira aderência e fonte setorial indispensável.
• Reclamação anterior pode demonstrar conhecimento, não responsabilidade completa. Preserve prova e verifique autenticidade/contexto.
• Concausa e culpa da vítima só devem ser admitidas se demonstradas; não por estratégia retórica.
• Sem prova técnica/norma essencial, registre pendência. Não há auditoria integral de todos serviços públicos, cálculo ou teste LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
