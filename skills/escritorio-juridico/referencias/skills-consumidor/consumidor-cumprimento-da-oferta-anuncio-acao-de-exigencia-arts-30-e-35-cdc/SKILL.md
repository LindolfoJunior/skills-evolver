---
name: "consumidor-cumprimento-da-oferta-anuncio-acao-de-exigencia-arts-30-e-35-cdc"
description: "Ação para obter a alternativa escolhida pelo consumidor diante da recusa de oferta suficientemente precisa, com análise das condições anunciadas, da boa-fé e da possibilidade de cumprimento. Use quando: Quando houver oferta vinculante e recusa de cumprimento, identificando consumidor interessado, fornecedor responsável, condições aplicáveis e opção do art. 35 do CDC; não presumir direito irrestrito apenas por visualizar publicidade."
---

# 100037 — Cumprimento da Oferta / Anúncio — Ação de Exigência (Arts. 30 e 35 CDC) (Consumidor)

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

Ação para obter a alternativa escolhida pelo consumidor diante da recusa de oferta suficientemente precisa, com análise das condições anunciadas, da boa-fé e da possibilidade de cumprimento.

## Quando usar

Quando houver oferta vinculante e recusa de cumprimento, identificando consumidor interessado, fornecedor responsável, condições aplicáveis e opção do art. 35 do CDC; não presumir direito irrestrito apenas por visualizar publicidade.

## Prompt

Atue como advogado consumerista e prepare ação compatível com a opção efetivamente manifestada pelo cliente. Não imponha cumulação indenizatória ou rescisão subsidiária sem consultá-lo.
COLETE: anúncio completo e versões, data/hora/URL, produto ou serviço, preço, pagamento, prazo, disponibilidade e restrições divulgadas; destinatários e canal; tentativa de contratação, pedido, confirmação, pagamento e cancelamento; comunicação da recusa; explicação do fornecedor; opção do consumidor; prova dos prejuízos; foro e rito. Preserve documentos originais e dados sem criar evidências.
1. VINCULAÇÃO: CDC30–31 alcançam informação suficientemente precisa e o fornecedor que a veicula ou dela se utiliza. Contrato consumado não é requisito universal de proteção, mas a mera visualização não assegura aquisição ilimitada: examine intenção de aderir, alcance, condições claras e lícitas, precisão e boa-fé. Não neutralize toda ressalva nem valide condição abusiva só por estar escrita.
2. ESCOLHA: art.35 prevê cumprimento da oferta, equivalente aceito pelo consumidor ou rescisão com restituição atualizada de quantia antecipada e perdas e danos pertinentes. Não pedir simultaneamente entrega e devolução integral como satisfações cumulativas. Eventual subsidiariedade deve refletir preferência e possibilidade do caso. Juros/correção exigem regime, marcos e temporalidade aplicáveis, sem dupla contagem.
3. LIMITES: falta de estoque do vendedor não basta, por si, para afastar cumprimento se o produto pode ser obtido. Avalie impossibilidade real, não mera conveniência (REsp1.872.048/RS). Erro grosseiro comprovado pode afastar vinculação conforme contexto e boa-fé; preço promocional baixo não basta. No REsp1.794.991/SE pesaram falha evidente, transação não concluída, ausência de débito e comunicação rápida; não transformar o precedente em autorização geral de cancelamento.
4. PUBLICIDADE E PROVA: diferenciar descumprimento e publicidade enganosa; identificar falsidade/omissão essencial ou capacidade de induzir em erro, se houver (37). Art.38 põe no patrocinador a prova da veracidade/correção publicitária; art.6VIII tem requisitos próprios e decisão, não inversão automática universal. A recusa não configura automaticamente crime do art.67, multa administrativa ou dano moral. Não formular acusação penal sem elementos específicos.
5. TUTELA: somente requerer medida concreta se demonstrados probabilidade e perigo ou risco processual do art.300; justificar reversibilidade, destinatário e prazo razoável. Não presumir urgência do simples descumprimento. Se multa coercitiva adequada, dimensioná-la sem piso automático, com obrigação específica e intimação pessoal prévia para incidência conforme Tema1296/STJ; não confundir com indenização.
6. DANOS: materiais dependem de demonstração, nexo e vedação de duplicidade. Morais exigem circunstâncias juridicamente relevantes e prova/justificação, não mero aborrecimento ou menção genérica a abalo emocional. Não prometer rapidez no Juizado nem vitória.
SAÍDA: competência/rito fundamentados; fatos e documentos; precisão e condições da oferta; recusa e resposta às objeções; opção escolhida; tutela se cabível; danos demonstrados; pedidos coerentes, prova, valor da causa e encargos conforme rito. Não incluir fatos, prazos ou julgados fictícios. Se faltar prova decisiva, registrar lacuna e limitar conclusão.

## Dicas

• Preserve o anúncio inteiro, inclusive condições e contexto, com data e URL; captura parcial pode ocultar restrição relevante. Arquivamento público não é obrigatório e não deve expor dados pessoais ou páginas privadas.
• Distingua publicidade genérica, oferta precisa e erro grosseiro com base na prova, sem automatismos contra qualquer parte.
• Confirme disponibilidade além do estoque imediato antes de concluir impossibilidade da entrega.
• Documente a alternativa escolhida pelo consumidor e não converta automaticamente a pretensão em rescisão.
• Procedimento e duração dependem da competência, da prova e do caso; não prometa celeridade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
