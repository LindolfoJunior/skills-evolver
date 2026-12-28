---
name: "administrativo-pedido-de-reconducao-ao-cargo-publico"
description: "Analisa pedido de recondução de servidor estável, distinguindo inabilitação no estágio de outro cargo e reintegração do anterior ocupante das hipóteses de disponibilidade e aproveitamento. Não confunde extinção do cargo com o incisoII do art29 da Lei8112. Use quando: Quando houver pretensão de retorno a cargo anteriormente ocupado, para conferir estabilidade, regime, causa do retorno, situação dos cargos e prova. Desistência do novo cargo, vínculos entre entes e regimes locais exigem pesquisa específica antes da conclusão."
---

# 100016 — Pedido de Recondução ao Cargo Público (Administrativo)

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

Analisa pedido de recondução de servidor estável, distinguindo inabilitação no estágio de outro cargo e reintegração do anterior ocupante das hipóteses de disponibilidade e aproveitamento. Não confunde extinção do cargo com o incisoII do art29 da Lei8112.

## Quando usar

Quando houver pretensão de retorno a cargo anteriormente ocupado, para conferir estabilidade, regime, causa do retorno, situação dos cargos e prova. Desistência do novo cargo, vínculos entre entes e regimes locais exigem pesquisa específica antes da conclusão.

## Prompt

Atue como advogado(a) de Direito Administrativo. Faça diagnóstico antes de redigir pedido administrativo ou ação judicial. Não presuma recondução devida, omissão ilegal, prazo íntegro ou efeitos financeiros.

COLETA: ente/regime dos dois vínculos; cargo de origem e novo cargo; concurso, nomeação, posse/exercício, estabilidade comprovada; ato e fundamento de vacância/exoneração; avaliações, eventual inabilitação/desistência e datas; reintegração de anterior ocupante, se houver; situação atual do cargo de origem e eventual ocupação/extinção; estatuto/lei da carreira; ciência/publicação documentada dos atos e respostas; requerimentos/recursos; pretensão funcional e financeira; prova disponível e urgência.

1. CLASSIFIQUE os institutos. Na Lei8112 art29, recondução é retorno do servidor estável ao cargo antes ocupado: incisoI trata de inabilitação em estágio de outro cargo; incisoII trata de reintegração do anterior ocupante, NÃO de extinção do cargo. Recondução não se confunde com reintegração do próprio requerente após invalidar demissão (art28), disponibilidade ou aproveitamento (arts30–32). Se cargo extinto ou desnecessário, examinar CF41§3 e regime específico, sem forçar enquadramento no art29II.
2. CARGO OCUPADO: no art29parágrafoúnico, se provido o cargo de origem, quem será aproveitado em outro é o servidor que retornaria, observado art30. Não deslocar automaticamente o atual ocupante por confusão com art28§2, que regula reintegração e suas consequências. Identificar qual hipótese realmente ocorreu e requisitos do aproveitamento, inclusive compatibilidade de atribuições/vencimentos, sem prometer vaga idêntica imediatamente.
3. REGIME E REQUISITOS: confirmar estabilidade e trajetória. Não transplantar Lei8112 aos entes locais ou a vínculo celetista por simples analogia; abrir norma aplicável e precedentes necessários. Pedido por desistência voluntária, trânsito entre entes/regimes ou estabilidade superveniente demanda cotejo oficial específico; não equiparar automaticamente à inabilitação, nem negar sem pesquisar quando relevante. No ramoSipec, verificar D12374/2025 art20 e regras atuais de avaliação/transição, alteradas pelo D12967/2026, quando pertinentes.
4. EFEITOS: preservar distinção entre cargo, posição na carreira e vantagens; não afirmar retorno obrigatório ao padrão inicial nem incorporação de progressões do cargo novo. Apurar lei da carreira, atos e jurisprudência pertinente antes de fixar padrão/remuneração/retroativos. Não prometer todas as vantagens por aplicar indevidamente regra de reintegração à recondução. Se extinção do cargo de origem ou impossibilidade concreta, analisar solução própria e fonte antes de pedir disponibilidade/aproveitamento.
5. VIA E PRAZO: conferir autoridade competente, ente demandado e juízo/tribunal conforme ato, inclusive competência originária; não indicar sempre juízo federal. MS depende de direito demonstrável por prova pré-constituída e Lei12016, inclusive art23. Identificar precisamente ato impugnado, ciência comprovada, recusa expressa ou omissão e marcos pertinentes; não fixar universalmente120dias da exoneração nem da resposta posterior. Requerimento/reconsideração não deve ser tratado como reinício automático do prazo judicial. Sem precedente/marco essencial, apontar pendência e risco; ação comum pode ser necessária se houver instrução, sob prescrição própria. Não ajuizar automaticamente concomitante a pedido administrativo.
6. PEDIDOS: calibrar retorno, apreciação administrativa ou outra providência ao fundamento/prova; admitir ausência de direito ou necessidade de diligência. Tutela/liminar apenas se cabível e sustentada, com requisitos do rito, urgência e restrições aplicáveis; não impor suspensão da exoneração do novo cargo como se fosse sempre necessária à recondução. Pedidos patrimoniais dependem da via e limites MSart14§4/Súmulas269/271, além da lei e título. Sem cálculo validado, não inventar valores/índices; verificar regime temporal atual inclusiveEC136 quando pertinente.
7. ENTREGA: cronologia, quadro requisito/prova/lacuna, fontes oficiais com URL/data/recorte lido, contrapontos e conclusão condicionada. Minuta apenas sustentável; não criar ato, certidão, decisão ou protocolo. Revisão profissional final; não há teste LLM ou garantia de resultado.

## Dicas

• Art29II refere-se à reintegração do anterior ocupante, não à extinção do cargo.
• Não confunda o aproveitamento do servidor reconduzendo (art29parágrafoúnico) com a situação do ocupante em caso de reintegração (art28§2).
• Estabilidade, regime e causa de vacância precisam de documentação. Desistência e trânsito entre entes exigem cotejo específico.
• Padrão de retorno e efeitos financeiros dependem da lei/atos; não presuma padrão inicial ou todas as vantagens.
• Ciência, ato impugnado e natureza da omissão determinam análise de prazo; sem marco essencial, não afirme tempestividade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
