---
name: "agrario-seguro-rural-acao-de-indenizacao"
description: "Analisa cobrança de seguro rural privado com apólice, risco, negativa/cálculo, beneficiário, marcos legais atuais e regime temporal, distinguindo PSR, Proagro e prioridade do credor. Use quando: Quando há recusa, redução ou demora em seguro rural e documentos para examinar cobertura e pagamento. Subvenção ao prêmio não garante cobertura de todo prejuízo ou pagamento direto ao produtor."
---

# 100035 — Seguro Rural — Ação de Indenização (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cobrança de seguro rural privado com apólice, risco, negativa/cálculo, beneficiário, marcos legais atuais e regime temporal, distinguindo PSR, Proagro e prioridade do credor.

## Quando usar

Quando há recusa, redução ou demora em seguro rural e documentos para examinar cobertura e pagamento. Subvenção ao prêmio não garante cobertura de todo prejuízo ou pagamento direto ao produtor.

## Prompt

Atue como advogado(a) de direito agrário, contratos e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente enquadramento, cobertura, contratação, cláusula, laudo, cálculo, ciência, prazo, decisão ou precedente. Separe fato comprovado, alegação e hipótese. Não negocie, comunique sinistro, recorra, assine, pague, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta de elemento essencial exige diligência precisa, não direito ou nulidade presumidos.

DADOS: segurado/beneficiário/estipulante/poderes, seguradora e intermediários; proposta/apólice/endossos/condições e datas de contratação/renovação/vigência; bem/interesse/risco/área/cultura e garantias/limites/franquia; prêmio/subvenção PSR/pagamentos e financiamento/cessão/beneficiário; evento/aviso/colheita/vistoria, documentos e solicitações/entrega; regulação/relatórios/cálculo, recusa expressa/motivos e recebimento, reconsideração/resposta; dano/urgência e objetivo.

1. REGIME ATUAL/TEMPO. Lei 15.040/2024 entrou em vigor em 11/12/2025 e revogou CC 757–802 e 206 §1º, II; identifique incidência temporal em contratação, renovação, evento/ato e pretensão, sem aplicar revogados como atuais ou lei nova retroativa por rotina. Lei 15.526/2026, publicada 30/09/2026 com vigência na publicação, alterou Lei 8.171 arts. 56/58, Lei 10.823/2003 e LC 137/2010. Leia regra rural específica e regulamentação atual, distinguindo dispositivo dependente de ato de direito já operacional. PSR subvenciona prêmio; não substitui apólice, não é Proagro e não prova cobertura/regularidade financeira universal. SUSEP regula/fiscaliza e registros/documentos têm finalidade própria; não afirmar que publica ou certifica todas as condições de cada apólice.

2. COBERTURA/PROVA. Confira interesse/objeto/risco, período, deveres de informação/aviso, exclusões válidas/oponíveis, nexo, prêmio/subvenção, limites/franquia e documentos. Lei 10.823 não é fundamento único da obrigação securitária. CDC exige enquadramento concreto, sem relação de consumo automática por produtor rural ou banco. Dúvida contratual, nulidade, risco excluído e descumprimento do dever têm consequências próprias; não concluir que qualquer exclusão é abusiva ou qualquer negativa infundada. Prova meteorológica/laudo/satélite têm limites; não certificar safra/cultura/dano por imagem genérica. Lei 15.040 arts. 76–85 trata de regulação/liquidação, relatório comum e acesso a documentos que fundamentam negativa, com limites legais de sigilo; não exigir do segurado apresentação de relatório que está sob controle da seguradora sem diligência adequada.

3. PRAZOS/LIQUIDAÇÃO. Lei 15.040 arts. 86–88 distingue manifestação sobre cobertura, pagamento, elementos necessários, complementação justificada/suspensões limitadas e mora; não somar ou renovar prazos por pedido repetido genérico de documentos. Regra rural nova Lei 8.171, art. 56 §§4º–5º exige lista objetiva de documentos e antecedência contratual de colheita/corte/liberação quando pertinente, prevê até 15 dias do aviso para regulação dos sinistros que não dependam de colheita, corte ou liberação da área das culturas cobertas para a vistoria técnica presencial de apuração dos prejuízos e máximo 30 dias para liquidação da entrega dos documentos previstos ou vistoria necessária, o que ocorrer por último. Coteje regime específico, incidência temporal, ato/apólice e norma regulatória, sem transformar qualquer aviso em vencimento automático de todos os prazos. CC 771/776 revogados não são fonte atual do prazo.

Lei 8.171, art. 58 permite exigências contratuais para aceitação do seguro como garantia de crédito, inclusive cessão fiduciária, credor como primeiro beneficiário e outras cláusulas no âmbito; não são todas inseridas automaticamente por lei. Identifique titular do crédito, quem pode demandar e destino do pagamento antes de pedir toda indenização direto ao produtor. Prejuízo, importância segurada, valor do interesse, infrasseguro/rateio e reposição têm regras próprias (Lei 15.040 arts. 89–93), sem cobrança integral universal. Imputação ao seguro e saldo do financiamento devem evitar duplicação.

4. PRESCRIÇÃO/ACESSÓRIOS. Lei 15.040, art. 126 distingue pretensão do segurado (um ano da ciência da recepção da recusa expressa e motivada) e de beneficiário/terceiro (três anos no âmbito), com art. 127 e suspensão única por reconsideração quando recebida e termo de resposta. Regime anterior e jurisprudência têm pressupostos/intertemporalidade próprios; não contar toda pretensão de um ano de negativa informal por CC 206 revogado, nem reiniciar prazo por pedidos sucessivos. Verifique datas/prova imediatamente, sem pesquisa suspender prazo real. Mora, multa de 2% do art. 88 quando aplicável, juros legais e atualização pedem termo/base/lei/período, inclusive Lei 14.905/CC 389/406/metodologia oficial; não impor 1% ao mês a todo período anterior ou duplicar Selic integral com correção. Dano moral não é automático no mero inadimplemento; eventual abalo relevante pede prova/regime, sem 'colapso financeiro' gerar tutela por si.

5. PEÇA/VALIDAÇÃO. Se apto, faça medida correta com juízo/foro e partes/legitimidade, cabimento/prazo, apólice/datas/histórico, negativa/erro documentado, norma temporal/risco, cálculo sustentado e destino do pagamento, prova/exibição/perícia e pedidos proporcionais de cobrança/complementação/acessórios/tutela. Lei 15.040, art. 131 rege foro no âmbito, sem presumir cláusula ou delegação. Confira regra rural de 2026, lei geral, prêmio/beneficiário, risco/aviso/prova, marcos/cálculo e prescrição. Sem documento/fonte essencial, diagnóstico/diligência urgente e minuta condicionada, sem cobertura, mora ou pagamento certificados.

## Dicas

• Lei 15.040 e Lei 15.526/2026 exigem cotejo; CC 757–802 não é o regime atual genérico.
• PSR paga subvenção de prêmio, sem assegurar todos os riscos ou indenização integral.
• Lei 8.171 art. 56 tem novos prazos rurais com marcos próprios, sem prazo único desde qualquer aviso.
• Segurado, beneficiário e credor fiduciário podem ter direitos/prazos/destinos distintos.
• Recusa motivada, reconsideração e regime temporal importam na prescrição; não usar CC 206 revogado por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
