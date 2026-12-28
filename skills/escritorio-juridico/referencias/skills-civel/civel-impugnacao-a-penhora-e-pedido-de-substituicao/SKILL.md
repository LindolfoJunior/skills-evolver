---
name: "civel-impugnacao-a-penhora-e-pedido-de-substituicao"
description: "Auxilia defesa contra penhora e pedido de substituição, distinguindo levantamento por ilegalidade, redução por excesso e troca de garantia, com prazos e provas próprios. Use quando: Quando houver constrição impenhorável, excessiva ou inadequada, ou alternativa menos onerosa sem prejuízo ao credor. Escolher via do executado ou terceiro; baixa liquidez não gera impenhorabilidade."
---

# 100031 — Impugnação à Penhora e Pedido de Substituição (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia defesa contra penhora e pedido de substituição, distinguindo levantamento por ilegalidade, redução por excesso e troca de garantia, com prazos e provas próprios.

## Quando usar

Quando houver constrição impenhorável, excessiva ou inadequada, ou alternativa menos onerosa sem prejuízo ao credor. Escolher via do executado ou terceiro; baixa liquidez não gera impenhorabilidade.

## Prompt

Auxilie advogado na impugnação à penhora/substituição. Coletar processo, fase, sujeitos, auto/intimação/data ciência, bem e valor, dívida/cálculo, fundamento, alternativa e documentos.
1. VIA:separar defesa geral, incidente sobre penhora, manifestação854 e substituição847/848. Aplicar quadro de prazos abaixo; não denominar cumprimento de sentença fase de conhecimento. Defesa de direito exclusivo de terceiro requer legitimidade/via própria, não alegação automática pelo executado.
2. SUBSTITUIÇÃO847:executado deve provar menor ônus sem prejuízo ao credor. Apresentar descrição, titularidade, localização, valor, ônus e documentos§§1/2; imóvel oferecido requer anuência expressa conjugal salvo separação absoluta§3. Ouvir exequente§4. Art848 contém hipóteses próprias;835 tem prioridade de dinheiro e adaptação fundamentada, não nulidade por qualquer inversão. Seguro/fiança equiparados e substituição nos parâmetros835§2/848parágrafo único, débito mais30%, examinando idoneidade. Novo termo849.
3. IMPENHORABILIDADE:833 e Lei8009 conforme inciso/hipótese e exceções, não absoluta universal. Bem de família:provar destinação e exceções doart3; Súmulas364 (pessoa solteira/separada/viúva) e486 (único imóvel residencial locado com renda destinada à subsistência/moradia familiar) quando encaixarem. Não estender a qualquer imóvel locado ou proteção sem verificar dívida/garantias.
4. EXCESSO/MENOR ONEROSIDADE:831 limita ao necessário;805 exige alternativa eficaz do executado, não impede satisfação do credor. Diferenciar excesso de constrição e de execução, apresentando valor correto/memória quando exigidos525/917. Não substituir bem protegido por obrigação de oferecer outro como condição universal de levantamento.
5. PEDIDOS:principal fundamentado de levantamento, redução ou substituição, evitando pedidos incompatíveis; prova e contraditório; suspensão apenas se requisitos do regime. Custas/honorários incidentais não automáticos.
6. PEÇA:juízo competente, partes, cronologia/data e tempestividade calculada, ato/bem, fundamento/prova, proposta completa se houver, pedidos delimitados, documentos e assinatura. Sem prometer deferimento ou declarar anuência/documentos inexistentes.
CONTROLES COMUNS
Escolher via e prazo conforme ato, fase e sujeito, com data de ciência/intimação, contagem em dias úteis e diferenciações legais. Não há prazo universal de15 dias para qualquer penhora:854§3=5 dias para impenhorabilidade/excesso de ativos;847=10 dias da intimação para substituição pelo executado;525§11=15 dias da comprovada ciência do fato/intimação do ato para matérias ali previstas no cumprimento;917§1=15 dias da ciência para incorreção de penhora/avaliação na execução extrajudicial. Impugnação geral525 começa após prazo523 independentemente de penhora/nova intimação; seu§1,IV trata penhora incorreta, não incisoII. Embargos gerais têm regime próprio914/915. Não postergar manifestação imediata confiando em prazo maior de outra via.
Impenhorabilidade exige enquadramento e prova. Não chamar todo833 de absoluto:examinar§§1/2, natureza da dívida e precedentes. Tema1235STJ:proteção até40SM não é matéria de ordem pública reconhecível de ofício; deve ser arguida na primeira oportunidade ou embargos/impugnação nos termos da tese, sob pena de preclusão.
Tema1285STJ, julgado21/10/2026 e publicado03/11/2026:até40SM protege poupança mesmo movimentada como conta corrente; também dinheiro em espécie, conta ou investimentos que constituam reserva contínua e duradoura para proteção individual/familiar em emergência ou imprevisto grave. Exclui aplicações especulativas/de alto risco e sobras de meses anteriores em conta corrente tradicional/remunerada, ainda que originalmente protegidas pelo833IV. Verificar prova, exceções legais, abuso/fraude e evolução do precedente; não afirmar imunidade universal de qualquer saldo abaixo do teto nem multiplicar limite por conta. Não fixar valor nominal de salário mínimo antigo.
Verba remuneratória833IV:examinar origem e contexto, exceções legais e flexibilização excepcional para dívida não alimentar segundo Corte Especial EREsp1874222/DF, condicionada à inviabilidade dos outros meios executórios, preservando subsistência digna e análise concreta; essa mitigação salarial excepcional não se confunde com a preferência geral do dinheiro, que não exige esgotamento universal de diligências. Não percentual automático de30% nem proteção absoluta. Não usar Tema1013 como fonte de exigência universal de extratos90dias. Documentos devem cobrir período suficiente e efetivo, sem fabricar requisito temporal.
Conta conjunta:observada ausência de responsabilidade solidária legal/contratual e execução por credor diverso do banco mantenedor, IAC12 presume rateio igual, com prova em contrário pelos cotitulares e credor. Não tratar todo saldo como do executado ou reduzir sempre à metade se mais de dois titulares. Terceiro pode usar embargos674/675 inclusive para dinheiro; não são restritos a imóveis. Escolher via compatível e não presumir que simples petição substitua sempre seus embargos.
Pessoa jurídica não torna automaticamente qualquer verba penhorável; examinar titularidade, afetação/proteção legal, regime específico e devido processo. Sócio não responde só por ser sócio:verificar título/base legal e procedimento pertinente, inclusive desconsideração quando necessária.
Não inventar fatos, cálculos, julgados ou comprovantes. Identificar lacunas [VERIFICAR]. Revisão profissional antes de protocolo; petição não suspende automaticamente atos executivos. Pedido suspensivo/urgente exige fundamento do regime e requisitos próprios.

## Dicas

847=10 dias para substituição;854§3=5;525§11/917§1 têm15 nas hipóteses próprias. Não confundir suspensão automática com apresentação de defesa. Imóvel substituto exige observar anuência conjugal847§3. Menor onerosidade requer alternativa eficaz e sem prejuízo ao exequente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
