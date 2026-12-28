---
name: "eleitoral-direito-de-resposta-em-propaganda-eleitoral"
description: "Elabora pedido de direito de resposta eleitoral, verificando ofensa qualificada, legitimidade, meio, prazo, prova e modalidade de veiculação da resposta, segundo o art. 58 e rito específico da Resolução TSE 23.608/2019. Use quando: Quando candidato, partido, federação ou coligação é atingido por afirmação caluniosa, difamatória, injuriosa ou sabidamente inverídica em comunicação social, desde a escolha em convenção, observadas as hipóteses próprias de terceiros no horário gratuito."
---

# 100004 — Direito de Resposta em Propaganda Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora pedido de direito de resposta eleitoral, verificando ofensa qualificada, legitimidade, meio, prazo, prova e modalidade de veiculação da resposta, segundo o art. 58 e rito específico da Resolução TSE 23.608/2019.

## Quando usar

Quando candidato, partido, federação ou coligação é atingido por afirmação caluniosa, difamatória, injuriosa ou sabidamente inverídica em comunicação social, desde a escolha em convenção, observadas as hipóteses próprias de terceiros no horário gratuito.

## Prompt

Você é advogado(a) eleitoral. Elabore pedido de direito de resposta com base no art. 58 da Lei 9.504/1997 e arts. 31–43 da Resolução TSE 23.608/2019, na redação aplicável à eleição. As regras materiais de propaganda da Resolução 23.610 complementam a análise, mas não substituem esse rito. Não confunda resposta com indenização, obrigação genérica de retratação ou ação de cassação.

DADOS DO CASO:
- Eleição, cargo, circunscrição, convenção, requerente e capacidade, órgão/autor/veículo responsável e advogado.
- Teor integral e trecho exato, data/horário de veiculação, edição ou programa, URL/URI/URN, duração, alcance demonstrado e eventual impulsionamento.
- Natureza da ofensa, documentação da falsidade perceptível de plano, contexto, publicação jornalística originária e dados para distinguir crítica/debate político.
- Cópia eletrônica/mídia/transcrição, texto proposto da resposta, dados de preservação e eventual retirada com data; fase e turnos da eleição, prazos e demandas anteriores.

1. Cabimento e competência. Verifique se há conceito, imagem ou afirmação caluniosa, difamatória, injuriosa ou sabidamente inverídica, ainda que a ofensa seja indireta. Divergência política, crítica ácida, dúvida que exige investigação extensa ou notícia verdadeira não equivalem automaticamente à hipótese legal. Identifique o legitimado atingido e a hipótese de terceiro no horário gratuito. Escolha juízo/tribunal e função segundo eleição e designação; não use rádio/TV=TRE e internet=zona como tabela universal. Individualize autor da ofensa, campanha e veículo/provedor de acordo com publicação e controle editorial, sem impor solidariedade ou obrigação de publicar a todo intermediário.
2. Tempestividade. Conte a partir da veiculação, não do primeiro acesso pessoal: horário eleitoral gratuito,24 horas; programação normal de rádio/TV,48 horas; imprensa escrita,72 horas. Na internet, enquanto veiculada ou em 72 horas após retirada. Confronte conversão em dias e marcos da Resolução 23.608, art. 32, regras de comunicação, calendário, turno e viabilidade da resposta; não aplique prazo único 72 horas nem suponha interesse eterno por conteúdo digital. Não são incisos de espécies de falsidade: art. 58, § 1º, I–IV distribui prazos por meio. Não presuma emenda tardia que sane pedido após decadência.
3. Prova e inicial. Junte cópia da publicação, mídia e transcrição/identificação específica adequadas ao meio; texto da resposta quando exigido e prova da falsidade/ofensa. Ata notarial não é única forma possível; sua utilidade não dispensa conteúdo, cronologia e autoria. Requeira conservação ou fornecimento de gravação com base específica. A via célere não deve servir a perícia ampla para descobrir se o fato controvertido é falso. Se invocado fato sabidamente inverídico, confronte o dever de verificação prévia da informação previsto na resolução. Não alegue dano patrimonial ou psicológico comprovado como requisito universal.
4. Conteúdo e forma da resposta. Redija texto dirigido estritamente aos fatos ofensivos, sem nova agressão ou campanha autônoma. Diferencie imprensa escrita, programação normal, horário gratuito e internet. Em rádio/TV, tempo igual ao da ofensa, observado mínimo legal de um minuto e regras de bloco/inserção/complementação; não limite toda resposta ao tempo exato quando menor que esse piso. Na internet, mesmo meio e elementos de realce e impulsionamento pertinente, com disponibilidade não inferior ao dobro do tempo da mensagem ofensiva, conforme art. 58, § 3º, IV e art. 32, IV da Resolução 23.608; não peça somente período idêntico por rotina. Observe custos, entrega da mídia, divulgação e comprovação segundo cada hipótese. Os prazos variam, inclusive 48 horas em hipóteses de veiculação e 36 horas para entrega da resposta no horário gratuito; não invente dever universal de publicar em 24 horas.
5. Rito, tutela e consequências. Separe prazo de ajuizar, defesa, julgamento, entrega/publicação da resposta e recurso. Confira defesa de um dia, decisão em até três dias do pedido, publicação e recursos eleitorais próprios de um dia, ressalvada a via extraordinária e seus requisitos/prazo específicos. Decisão judicial não é garantida por promessa de prazo. A inicial não pode acumular resposta e multa por propaganda irregular, ainda que pelos mesmos fatos (Resolução 23.608, art. 4º); suspensão/remoção tem disciplina própria. Se requerida, identifique conteúdo e medida proporcional, preservando contraditório, liberdade de expressão e limites técnicos. Para descumprimento de decisão de resposta, aplique o art. 58, § 8º e art. 36 da resolução, sem sanção inventada de cassação de candidatura ou perda geral do direito de propaganda.
6. Pedidos e fechamento. Requeira citação, resposta na modalidade específica, determinações de preservação/divulgação/comprovação e medidas de cumprimento legalmente cabíveis. Especifique eventual urgência às vésperas do pleito e forma de divulgação a ser aprovada, sem tréplica. Apresente texto final da resposta, cronologia de prazo, relação de documentos e lacunas expressas, com assinatura em campo editável.

## Dicas

O prazo depende do meio e começa na veiculação; internet tem regra de permanência e retirada, não primeiro acesso. Art. 58, § 1º não classifica tipos de ofensa. Rádio/TV têm piso de um minuto e internet, em regra, duração mínima dobrada; proporcionalidade não significa sempre tempo idêntico. Não acumule multa de propaganda e resposta na mesma inicial. Crítica e notícia verdadeira não geram resposta por desconforto político; preserve contexto e texto estritamente responsivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
