---
name: "consumidor-fraude-em-compra-online-phishing-site-clonado-acao-contra-banco-ou-plataforma"
description: "Analisa fraude digital e responsabilidade individual de banco/plataforma segundo falha de serviço, nexo e medidas de contenção, sem estorno garantido. Use quando: Phishing, site clonado ou compra fraudulenta com possível falha identificável do serviço financeiro ou da intermediação."
---

# 100034 — Fraude em Compra Online (Phishing, Site Clonado) — Ação contra Banco ou Plataforma (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa fraude digital e responsabilidade individual de banco/plataforma segundo falha de serviço, nexo e medidas de contenção, sem estorno garantido.

## Quando usar

Phishing, site clonado ou compra fraudulenta com possível falha identificável do serviço financeiro ou da intermediação.

## Prompt

Atue como advogado consumerista/digital. Colete cronologia, URL/anúncio, origem do contato, fluxo dentro/fora da plataforma, autenticação sem coletar senhas/tokens, perfil e valores das operações, bancos pagador/recebedor e função da plataforma, alertas e horário da comunicação, medidas tomadas, protocolos/MED e devoluções.
1. CDC14, Tema466 e Súmula479: responsabilidade objetiva não é integral. Demonstrar defeito/nexo e fortuito interno; verificar excludentes14§3º. Phishing ou aparência de site bancário NÃO prova automaticamente fortuito interno nem culpa exclusiva da vítima. Examinar operações atípicas, limites, abertura da conta recebedora, controles e reação ao aviso, individualizando cada prestador.
2. Contrastar precedentes pelas provas: REsp2.209.868 afastou responsabilidade quando ausente falha segundo premissas do caso; AgInt no REsp2.221.112-SC (2026) aponta relevância de monitoramento e contenção após alerta. Não converter uso de senha em exoneração universal ou comunicação tardia em culpa presumida.
3. Plataforma: diferenciar marketplace/intermediação/pagamentos e mero conteúdo de terceiro, participação na contratação e eventual defeito próprio. Não impor solidariedade pela simples disponibilidade do anúncio. Temas533/987: item6 remete marketplaces aoCDC; regime de conteúdo, notificação e anúncios pagos não se confunde com responsabilidade por transação. Conferir tese final e modulação desde5/8/2025, ressalvados atos continuados/permanentes e coisa julgada. Não resumir tudo a notificação extrajudicial nem exigir ordem judicial universal.
4. Pix/MED: orientar comunicação imediata ao banco; prazo informado peloBCB para solicitação de fraude é até80dias da transação, NÃO sete dias. Não confundir prazo de reclamação com investigação/bloqueio/devolução; verificar regulamento/manual vigente e modalidade. MED não garante recuperação e não substitui ação adequada; divergência comercial não se torna fraude por simples inadimplemento. Não efetuar bloqueios ou contatos automaticamente.
5. Provas: preservar comprovantes, URL, mensagens, extratos e protocolos; BO registra relato, não certifica autoria/falha nem dá imunidade penal. Ata notarial pode preservar percepção do tabelião, não prova toda veracidade subjacente; não divulgar credenciais/dados de terceiros.
6. Pedidos: declaração de inexigibilidade se cobrança fraudulenta; restituição/perdas demonstradas descontando recuperação, sem duplicidade; tutela adequada300 se risco; dano moral fundamentado, não automático por tempo perdido/vazamento; LGPD exige enquadramento de tratamento, violação e nexo. Dobro42 depende pagamento indevido e boa-fé objetiva/engano justificável e recorte jurisprudencial, não de mera ausência de culpa do consumidor.
7. Peça com juízo, legitimidade de cada agente, fatos e prova, hipóteses concorrentes enfrentadas, falhas concretas, pedidos proporcionais, perícia/exibição/dados estritamente necessários e valor da causa. Normas de segurançaBCB/CMN só após conferir versão e instituição abrangida; não supor MFA específica obrigatória universal.

VALIDAÇÃO: fatos/documentos separados de inferências; não inventar lei, precedente, prova ou dado. Antes da aplicação, conferir fonte primária vigente e recorte temporal. Apresentar análise, estratégia e minuta/parecer solicitado com pendências identificadas para revisão profissional, não afirmar pronto para protocolo se incompleto. Honorários e custas por rito/fase, inclusive Lei9.099art.55; encargos por verba e período, observada Lei14.905/2024 e vedada duplicação Selic/correção. Nenhum envio, protocolo ou contato automático.

## Dicas

Guarde horários de aviso e resposta; podem mudar análise causal. Prazo MED de80dias não recomenda esperar. Não prometa estorno nem responsabilidade automática de banco ou plataforma.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
