---
name: "consumidor-produto-entregue-em-desconformidade-com-o-anunciado-acao-de-conformidade-ou-restituicao"
description: "Ação para exigir entrega de produto com as características, especificações e modelo exatamente anunciados ou, alternativamente, restituição integral do preço pago. Use quando: Quando o consumidor recebe produto diferente do anunciado (cor, modelo, capacidade, versão) e o fornecedor se recusa a efetuar a troca ou reembolso."
---

# 100047 — Produto Entregue em Desconformidade com o Anunciado — Ação de Conformidade ou Restituição (Consumidor)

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

Ação para exigir entrega de produto com as características, especificações e modelo exatamente anunciados ou, alternativamente, restituição integral do preço pago.

## Quando usar

Quando o consumidor recebe produto diferente do anunciado (cor, modelo, capacidade, versão) e o fornecedor se recusa a efetuar a troca ou reembolso.

## Prompt

Atue como advogado consumerista. Analise produto diferente do anunciado e prepare a medida adequada ao pedido do cliente, distinguindo descumprimento de oferta, vício e arrependimento.
COLETA: anúncio completo, especificações, condições e versões; produto efetivamente recebido, fotos, nota e embalagem; datas de contratação/entrega/descoberta/reclamação/resposta; valor, frete e pagamento; canal da compra; fornecedores envolvidos; tentativa de solução e opção preferida. Registre lacunas sem inventar fatos.
ENQUADRAMENTO: arts.30–31 e35CDC, se oferta suficientemente precisa descumprida. Não exigir sempre prejuízo funcional: cor, acabamento ou modelo expressamente contratados podem importar. Analise prova e contexto; não presuma que qualquer imagem ilustrativa constitua especificação vinculante. No35 as opções são cumprimento, equivalente aceito pelo consumidor ou rescisão/restituição e perdas e danos cabíveis. Abatimento não é inciso do35: se requerido, indicar base pertinente, como18§1III no regime de vício, ou composição válida.
VÍCIO: se aplicar18, distinguir seus pressupostos dos da recusa de oferta. Regra-base de30dias para saneamento, pacto válido18§2 e alternativas imediatas18§3 devem ser analisados; não exigir reparo prévio indistintamente para toda entrega de objeto diverso, nem dispensá-lo de todo vício. Não cumular restituição integral com retenção definitiva do produto sem fundamento. Prever logística de devolução/troca e custos conforme responsabilidade, evitando impor ao consumidor ônus indevido.
PRAZOS: art.26 tem30dias para não duráveis e90 para duráveis, marco de entrega para vício aparente e evidenciação para oculto, com causas obstativas legais. Não aplicar decadência do26 automaticamente a toda pretensão de cumprimento ou indenização. Art.27 é fato do produto/serviço, não todo inadimplemento. Qualificar pedidos, fundamento e cronologia. Art.49 é via distinta nas contratações fora do estabelecimento: conferir prazo de7dias e marco legal de assinatura/recebimento, manifestação tempestiva e restituição; não somar resultados incompatíveis.
PEDIDOS: documentar escolha do consumidor; adaptar entrega, substituição, restituição ou abatimento à base correta, com subsidiariedade expressa quando desejada. Danos materiais exigem prova/nexo e não duplicidade; morais não derivam automaticamente de frustração ou 'transtorno significativo'. Correção/juros precisam de regime e marcos próprios, sem dupla contagem.
TUTELA: motivo como presente ou uso profissional não demonstra urgência sozinho; fundamentar probabilidade, perigo, reversibilidade e ordem exequível(300CPC). Multa, se adequada, com prazo razoável e intimação pessoal prévia para incidência(Tema1296/STJ), sem piso padrão.
COMPETÊNCIA: para JEC estadual verificar Lei9099, natureza, partes, prova e limite em salários mínimos; não presumir que qualquer demanda até40SM caiba ou que todo exame técnico exclua. Assistência facultativa em1ºgrau até20SM, obrigatória acima; recurso exige advogado. Não usar limite fixoR$2.000 nem prometer rapidez. Distinguir regimes federal/fazendário se envolvidos.
SAÍDA: juízo/rito; partes; fatos comparados e documentos; enquadramento/prazos; opção e efeitos; tutela/danos se cabíveis; pedidos, provas, valor e encargos compatíveis. Não inventar precedentes ou atribuir má-fé ao fornecedor sem evidência.

## Dicas

• Preserve a publicidade completa sem divulgar dados privados em arquivos públicos. Não afirme que todo fornecedor alterará a página.
• Compare características anunciadas e recebidas; uma diferença estética contratada não é irrelevante apenas por não afetar funcionamento.
• Separe os regimes dos arts.18,35 e49 e registre a escolha do cliente.
• Guarde produto, documentos e embalagem disponíveis; não trate embalagem original como condição universal de exercício de direitos.
• JEC não tem limite de dispensa de advogado deR$2.000; confira salários mínimos, fase e regras próprias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
