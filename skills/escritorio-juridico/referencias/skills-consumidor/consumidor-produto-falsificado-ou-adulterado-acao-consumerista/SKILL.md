---
name: "consumidor-produto-falsificado-ou-adulterado-acao-consumerista"
description: "Ação de indenização e restituição contra fornecedor que comercializou produto falsificado, adulterado ou com composição diversa da anunciada. Use quando: Quando o consumidor recebe produto comprovadamente falsificado ou adulterado, expondo-se a risco à saúde ou sofrendo dano patrimonial."
---

# 100009 — Produto Falsificado ou Adulterado — Ação Consumerista (Consumidor)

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

Ação de indenização e restituição contra fornecedor que comercializou produto falsificado, adulterado ou com composição diversa da anunciada.

## Quando usar

Quando o consumidor recebe produto comprovadamente falsificado ou adulterado, expondo-se a risco à saúde ou sofrendo dano patrimonial.

## Prompt

Atue como advogado consumerista e analise produto suspeito de falsificação/adulteração, sem transformar suspeita em conclusão técnica ou penal. Redija somente com os elementos disponíveis.
COLETA: oferta e autenticidade prometida; produto, categoria, origem e lote; compra/pagamento, vendedor e função da plataforma; sinais da falsificação, laudo e método, manifestação da marca e limitações; uso, conservação, dano e nexo; reação do fornecedor, opção do consumidor e valores já devolvidos. Diferenciar falsificação, produto similar lícito, descumprimento de oferta, adulteração e defeito. Não exigir laudo particular prévio como requisito universal de ação nem tratar carta da marca como prova incontestável.
REGIME: CDC18§6II inclui produtos falsificados/adulterados entre os impróprios. Examinar18§§1–3 e condições concretas das alternativas, sem mandar reparar ou continuar usando produto inseguro para cumprir prazo. Oferta descumprida pode exigir regime30/35. Acidente de consumo12/13 depende de defeito, dano e nexo, não apenas suspeita abstrata de risco; analisar excludentes. Arts8/9 tratam riscos normais e advertências;10 veda produto de alto grau de nocividade/periculosidade conhecido ou cognoscível e disciplina comunicação posterior. Não afirmar que toda mercadoria perigosa seja proibida em qualquer condição.
RESPONSÁVEIS: distinguir solidariedade por vício da distribuição de responsabilidade por fato do produto. Comerciante no13 tem hipóteses próprias, sem prejuízo de fundamento por conduta própria. Marketplace não responde automaticamente apenas por hospedar oferta; examinar atuação, deveres e causalidade. Não transportar dano à marca do titular para dano pessoal do comprador.
DANOS/PEDIDOS: escolha fundamentada de substituição, restituição ou outra providência legal, logística e destinação segura do produto. Danos materiais correspondem ao prejuízo efetivo, não obrigatoriamente à diferença entre original e falsificado; evitar somar preço integral restituído e diferença incompatível. Gastos médicos exigem prova/nexo. Dano moral depende do enquadramento e circunstâncias demonstradas, não mero sentimento de engano ou risco abstrato universal. Eventual jurisprudência de risco concreto deve ser citada no recorte fático correto, sem exigir lesão corporal em todos os casos. Juros, correção e prazos dependem do regime da pretensão, sem automatismos.
TUTELA: ordem proporcional para impedir conduta ilícita, preservar prova ou proteger consumidor, conforme legitimidade e alcance do pedido. Não decretar recall ou proibição geral por simples rótulo de falsificação; demonstrar fundamento, risco e competência. Distinguir inibição final de urgência300CPC; multa pertinente e intimação pessoal para incidência(Tema1296).
MEDIDAS PARALELAS: eventual notícia às autoridades deve narrar fatos e indícios, não afirmar estelionato obrigatório. Art.176CP não tipifica venda de mercadoria falsificada; não o citar para reforçar ilicitude. Tipificação em171/175/272/273CP ou propriedade industrial exige análise própria de elementos, produto e autoria; não inserir acusações penais genéricas na ação civil. BO não comprova, sozinho, veracidade da narrativa. Conferir autoridade sanitária/consumerista competente e não enviar comunicação sem autorização.
SAÍDA: fatos/provas e incertezas; enquadramento; legitimidade/responsabilidade; pedidos e danos demonstrados; tutela se cabível; produção de prova técnica, valor e encargos do rito. Não inventar laudos, normas ou precedentes.

## Dicas

• Preserve embalagem, lote, recibos e material técnico, evitando manuseio ou uso que ofereça risco. Não provoque consumo para demonstrar dano.
• Carta da marca ou laudo pode ser útil, mas deve ter objeto, método e limites identificados e admitir contraditório.
• Não anuncie culpa criminal ou publique dados de envolvidos com base apenas em suspeita.
• Diferencie direitos do consumidor e do titular de marca; a reparação de um não é automaticamente a do outro.
• Comunique risco relevante à autoridade competente de modo factual e autorizado, sem prometer interdição ou recall.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
