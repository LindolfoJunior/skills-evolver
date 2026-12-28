---
name: "aeronautico-aplicacao-da-convencao-de-montreal-em-demanda-internacional-analise-do-conflito-com-o-cdc"
description: "Analisar o regime de transporte aéreo internacional por tipo de dano e pretensão, com Montreal e os Temas 210, 1.240 e 1.366 do STF, distinguindo passageiros, bagagem, carga, sub-rogação, limites em DES, prazo e jurisdição. Use quando: Em demanda internacional de passageiro, embarcador, destinatário ou seguradora sub-rogada, para definir responsabilidade, limites e procedimento de cada pedido, após conferir contrato de transporte, evento, rota, prova e posição do interessado."
---

# 100039 — Aplicação da Convenção de Montreal em Demanda Internacional — Análise do Conflito com o CDC (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisar o regime de transporte aéreo internacional por tipo de dano e pretensão, com Montreal e os Temas 210, 1.240 e 1.366 do STF, distinguindo passageiros, bagagem, carga, sub-rogação, limites em DES, prazo e jurisdição.

## Quando usar

Em demanda internacional de passageiro, embarcador, destinatário ou seguradora sub-rogada, para definir responsabilidade, limites e procedimento de cada pedido, após conferir contrato de transporte, evento, rota, prova e posição do interessado.

## Prompt

Atue como advogado(a) de Direito Aeronáutico Internacional. Com os fatos e documentos apresentados, elabore parecer ou peça adequada à posição representada, separando dano material, extrapatrimonial e pretensão securitária. Não presuma que toda demanda com aeronave é regida por Montreal nem que todo dano material possui o mesmo teto.

1. COLETA E ÂMBITO. Identifique autor/réu, transportador contratual e de fato, passageiro ou titular da carga, eventual seguradora e pagamento sub-rogatório; contrato/bilhetes/AWB, origem, destino e paradas acordadas, datas, países, conexões e transportadores, natureza e local do evento, entrega, protestos e ações anteriores. Peça documentos de bagagem/carga, peso dos volumes afetados, declaração especial de valor e eventual suplemento, gastos e prejuízos, laudos e comunicações. Pelo art. 1º de Montreal, examine o transporte internacional contratado e a operação única, sem concluir só pelo local do dano, mesmo PNR ou existência de trecho doméstico. Diferencie transporte sucessivo do art. 36 e transportador contratual/de fato dos arts. 39–45; transporte combinado tem recorte próprio. Trecho terrestre não é chamado automaticamente de voo de superfície. Indique Estados Partes e eventual convenção diversa com fonte verificada, sem presumir a lista de adesões consultada.

2. PRECEDENTES E PEDIDOS DISTINTOS. Tema 210 é do STF, não do STJ: a tese atual dá prevalência às normas e tratados limitadores da responsabilidade das transportadoras aéreas de passageiros sobre o CDC, ressalvando expressamente danos extrapatrimoniais, conforme modificação nos embargos de 2023. Tema 1.240/STF afasta as Convenções de Varsóvia/Montreal quanto a danos extrapatrimoniais decorrentes do contrato internacional, sem dispensar prova do dano/nexo ou criar dano moral automático por horas de atraso. Para carga/mercadoria, confronte Tema 1.366/STF: limitações convencionais aplicáveis, com controvérsias sobre valor conhecido/dolo/culpa grave tratadas como infraconstitucionais e fáticas, não exceção geral criada pelo STF. Verifique aderência fática e decisões supervenientes; não cite precedente antigo de prevalência irrestrita do CDC como solução atual de todo transporte internacional.

3. RESPONSABILIDADE POR EVENTO. Aplique art. 17 à morte/lesão e bagagem, art. 18 à carga e art. 19 ao atraso, examinando seus fatos constitutivos, períodos de custódia e defesas próprias. O art. 20 admite exoneração proporcional/total por contribuição do reclamante ou do titular originário, inclusive no primeiro nível do art. 21. Na morte/lesão, o patamar do art. 21 não é indenização mínima nem teto final: até ele não se exclui/limita a responsabilidade nos termos do dispositivo, ressalvado art. 20; acima dele, o transportador pode provar alternativamente ausência de negligência/ação ou omissão sua e de seus prepostos, ou causa exclusiva de terceiro, conforme art. 21.2. Não reduza a segunda alternativa à primeira nem aplique a excludente de atraso a qualquer lesão.

4. LIMITES, EXCEÇÕES E CÁLCULO. A revisão ICAO/OACI efetiva desde 28/12/2024 estabelece 151.880 DES para o patamar do art. 21, 6.303 DES por passageiro para atraso, 1.519 DES por passageiro para bagagem e 26 DES/kg para carga. Confirme revisão e data aplicáveis ao fato; os valores originais do Decreto 5.910/2006 e os de 2019 não são os atuais por simples transcrição. Cada limite pressupõe dano comprovado: não é pagamento fixo. Em carga, apure peso/volumes afetados e repercussão em outros volumes no art. 22.4; em bagagem/carga, examine declaração especial e suplemento quando cabível, com prova e jurisprudência aderente, sem dizer que toda invoice equivale à declaração nem exigir ritual não previsto. O afastamento do art. 22.5 alcança os números 1 e 2, não se estende automaticamente à carga do número 3; confrontar eventual tese de valor conhecido/dolo com prova e precedente específico. Considere aumento contratual do art. 25, nulidade de limite menor do art. 26 e despesas/juros do art. 22.6. No processo judicial, o art. 23 fixa conversão DES/moeda nacional na data da sentença, não alternativamente no pagamento. Registre fonte oficial, data da taxa, fórmula e parcelas, sem inventar cotação nem cumular atualização indevidamente.

5. PRAZOS E PROTESTO. O art. 35 prevê extinção do direito se a ação não for iniciada em dois anos, com marcos alternativos de chegada, chegada prevista ou interrupção do transporte e forma de computar pela lei do tribunal. Não resuma a contagem sempre à data do acidente, nem presuma que reclamação à empresa ou pagamento do seguro reinicia/suspende o biênio. Separe a pretensão material convencional da extrapatrimonial, examinando CDC art. 27 quando aplicável, titularidade e jurisprudência, sem usar biênio universal para dano moral. O art. 31 trata de protesto escrito de bagagem/carga: avaria em bagagem registrada até sete dias do recebimento, em carga até quatorze; atraso até vinte e um dias da disponibilização. Examine espécie concreta, perda total, fraude e aderência da exigência, sem impor protesto de bagagem como pressuposto de toda ação de passageiro. Não confunda esse protesto com ajuizamento tempestivo ou com prazo de seguro.

6. JURISDIÇÃO, SUB-ROGAÇÃO E PEDIDOS. Leia art. 33 completo: foros convencionais do transportador/estabelecimento contratante/destino e a hipótese adicional de residência principal e permanente para morte/lesão, com seus requisitos; distinga jurisdição internacional e competência territorial interna, normas nacionais compatíveis e pretensão moral/material. Foro do consumidor não substitui automaticamente qualquer condição convencional. Seguradora sub-rogada demonstra pagamento, direitos transmitidos e limite do regresso; Tema 1.282/STJ não lhe transmite as prerrogativas processuais do consumidor. A lei da apólice, inclusive Lei 15.040/2024 conforme regime temporal, não amplia por si o débito do transportador. Individualize réus e solidariedade, contratos sucessivos e transportador de fato. Formule pedidos por dano/prova/regime, sem indenização punitiva vedada pelo art. 29, dano moral automático ou juros de 1% ao mês conforme mera preferência do juízo. Confronte regime temporal de juros/correção e Lei 14.905/2024, compensações e pagamentos sem dupla reparação. Suspensão processual exige aderência ao objeto da decisão vigente; não suspenda toda demanda aérea por referência genérica a tema de repercussão geral.

Entregue quadro por pedido com fato/prova, norma/precedente, prazo, limite e exceção, cálculo e jurisdição; desenvolva tese e contraposição concretas. Se faltar dado, faça coleta dirigida e delimite a conclusão. Não certifique consulta, protesto, tratado aplicável, câmbio, êxito ou protocolo que não tenham sido verificados.

## Dicas

• Confirme o contrato completo e os locais de partida, destino e paradas acordadas. Bilhete separado, trecho doméstico e conexão exigem análise do art. 1º e dos contratos, não rótulo automático.
• Guarde comprovantes de bagagem/AWB, peso, disponibilização, protestos e declaração de valor. Reclamação administrativa e protesto do art. 31 não substituem ação dentro do art. 35.
• O patamar de morte/lesão do art. 21 é parte de um sistema de dois níveis, não indenização mínima nem teto geral. Bagagem, atraso e carga têm unidades e exceções próprias.
• A revisão vigente desde 28/12/2024 e a conversão judicial do art. 23 são etapas diferentes: revise o limite aplicável ao evento e use taxa na data da sentença com fonte e memória de cálculo.
• Identifique material e extrapatrimonial separadamente. Temas 210/1.240/1.366 são do STF; não apresentam autorização para reparação moral sem prova nem tornam irrelevantes as peculiaridades da carga.
• No regresso da seguradora, preserve os direitos e limites materiais transmitidos, sem importar foro privilegiado do consumidor ou confundir prazo de cobrança da apólice com o da pretensão contra o transportador.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
