---
name: "bancario-contestacao-de-tarifas-bancarias-indevidas-res-cmn-3-919-2010"
description: "Revisão de tarifas e serviços bancários com exame do produto, titular, contratação, uso, informação e norma temporal, distinguindo serviços essenciais, prioritários e demais categorias sem gratuidade universal. Use quando: Quando houver cobrança de serviço ou alteração de tarifa questionável. Identificar conta de depósito, poupança ou pagamento, pessoa natural ou jurídica, rubrica e período, sem presumir que toda cobrança em poupança ou todo serviço fora de uma tabela seja ilegal."
---

# 100018 — Contestação de Tarifas Bancárias Indevidas (Res. CMN 3.919/2010) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Revisão de tarifas e serviços bancários com exame do produto, titular, contratação, uso, informação e norma temporal, distinguindo serviços essenciais, prioritários e demais categorias sem gratuidade universal.

## Quando usar

Quando houver cobrança de serviço ou alteração de tarifa questionável. Identificar conta de depósito, poupança ou pagamento, pessoa natural ou jurídica, rubrica e período, sem presumir que toda cobrança em poupança ou todo serviço fora de uma tabela seja ilegal.

## Prompt

Atue como advogado(a) de direito bancário e consumidor. Examine contrato e lançamentos antes de impugnar tarifa. Não invente cobrança, falta de consentimento, aviso, uso de serviço ou dano. Não protocole reclamação nem altere pacote ou conta por conta própria.

DADOS: titular e produto real; contrato e pacote, adesão e alterações; tabela vigente por período, avisos e canais; extratos com rubricas, quantidade e serviço efetivamente utilizado; cobrança unitária ou pacote, franquias e estornos; pedidos anteriores e resposta. Separe tarifa de juros, tributo, seguro e serviço de terceiro. Não trate todo banco digital como conta de pagamento.

1. REGIME. Coteje Resolução CMN 3.919/2010 e alterações, normas da modalidade e do titular na data. Serviços essenciais e respectivas franquias dependem do tipo de conta e dos sujeitos abrangidos. Não misture cotas de conta corrente e poupança, nem diga que poupança é imune a qualquer tarifa. Diferencie serviços prioritários padronizados, especiais, diferenciados e outros regimes; não conclua que todo serviço não listado entre prioritários é proibido. Pacote e cobrança avulsa exigem contratação, informação, alternativa e requisitos aplicáveis, não validade automática ou nulidade pelo nome.

2. RUBRICA E TEMPO. Confira fato gerador e nomenclatura, serviço prestado, autorização, limites e transição. Tarifas de cadastro, TAC/TEC, avaliação, registro, emissão de documentos ou cobrança não têm regime idêntico. Se usar Súmulas 565 e 566/STJ, leia os enunciados e confronte data e início do relacionamento, sem reduzir cadastro a qualquer abertura de conta ou permitir cobrança repetida. Prazo de comunicação de aumento pode variar pelo serviço e regra aplicável: não use trinta dias universal sem fonte. Ausência de DOC em operação atual, TED ou Pix exige conferir o produto e a norma, não pressupor gratuidade porque bancos concorrentes deixaram de cobrar.

3. PROVA, PRAZOS E RESULTADO. Monte quadro lançamento/serviço/contratação/norma/valor e memória dos pagamentos, deduzindo estornos. Examine prescrição ou decadência da pretensão concreta, com termo inicial e documentos. Direito à informação e inversão judicial do ônus têm fundamentos distintos. Repetição em dobro pelo art. 42 do CDC não exige universalmente má-fé subjetiva nem decorre automaticamente de qualquer diferença; confira boa-fé objetiva, engano justificável e alcance temporal dos precedentes. Dano moral depende da hipótese e consequências, não de simples rubrica contestada ou saldo negativo por si.

4. VIA E SAÍDA. Distinga pedido ao SAC/ouvidoria, órgão de consumo, canal de reclamação ao Banco Central e ação judicial; Registrato é serviço de consulta, não canal genérico para protocolar reclamação. Reclamar ao regulador não equivale a obter decisão judicial de restituição e não suspende prazo por rotina. Se apto, estruture fatos, fundamentos por rubrica e pedidos delimitados de informação, cessação, restituição e reparação sustentada, com tutela apenas se demonstrados requisitos. Se faltarem dados, entregue roteiro urgente e diligências. Declare o que foi conferido e não garanta devolução ou autuação do banco.

## Dicas

• Confirme titular e modalidade antes de aplicar cotas gratuitas. Poupança não é isenta de qualquer serviço em qualquer quantidade.
• Tabela de serviços prioritários não esgota todas as categorias admitidas; confira o fato gerador e a contratação.
• Cadastro, TAC/TEC e outros serviços têm normas e marcos distintos. Não invente antecedência universal para toda alteração.
• Dobra do indébito e dano moral não são automáticos; confira pagamentos, estornos, requisitos e regime temporal.
• Registrato consulta informações. Reclamação administrativa e ação judicial têm finalidades e efeitos diferentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
