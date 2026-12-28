---
name: "agrario-analise-de-cadeia-dominial-de-imovel-rural"
description: "Analisa cadeia dominial rural com identidade do imóvel, títulos, origem, continuidade, disponibilidade, restrições e risco documentado, distinguindo alerta técnico de vício jurídico comprovado. Use quando: Antes de compra, financiamento ou garantia, com escopo e documentação definidos. Reúna títulos e certidões históricos e atuais; informação ausente exige diligência, sem conclusão de domínio seguro pelo cadastro."
---

# 100010 — Análise de Cadeia Dominial de Imóvel Rural (Agrário)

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

Analisa cadeia dominial rural com identidade do imóvel, títulos, origem, continuidade, disponibilidade, restrições e risco documentado, distinguindo alerta técnico de vício jurídico comprovado.

## Quando usar

Antes de compra, financiamento ou garantia, com escopo e documentação definidos. Reúna títulos e certidões históricos e atuais; informação ausente exige diligência, sem conclusão de domínio seguro pelo cadastro.

## Prompt

Atue como advogado(a) agrarista e imobiliário rural. Trabalhe com fatos e documentos identificados, fontes oficiais atuais e limites do exame. Não invente certidão, cadeia, área, sobreposição, resultado de consulta, declaração, assinatura ou precedente. Documento faltante é pendência, não prova de regularidade nem vício confirmado. Não acesse base restrita, contrate, envie denúncia, assine, altere cadastro ou protocole por iniciativa própria. Certificação Incra, matrícula, CCIR, CAR e cadastro fiscal têm objetos e efeitos próprios; nenhum cadastro isolado certifica toda a regularidade jurídica. Se a instrução for insuficiente, produza diagnóstico/diligências e conclusão condicionada, sem parecer conclusivo ou contrato pronto fictícios.

DADOS: finalidade e escopo/data de corte; partes e poderes; imóvel/localização/matrículas/transcrições e áreas; títulos/certidões e origem disponíveis; plantas/levantamentos e consultas efetivamente feitas, com data/fonte; ocupação, contratos, ônus, processos e restrições; preço/garantia e urgência; lacunas de acervo e documentos.

1. MÉTODO. Reconstrua a identidade do imóvel, matrículas/transcrições e títulos vinculados, desmembramentos/remembramentos, transmissões e ônus, com datas e fonte documental. Consulte acervo e certidões pertinentes à época e circunscrição; não nomear livro do registro antigo sem conferir o regime. Examine origem pública/privada, validade do destaque, competência/poderes, objeto, continuidade, disponibilidade, publicidade e possíveis aquisições originárias. Sesmaria, posse antiga ou primeira matrícula não tornam automaticamente válido o domínio atual. Ausência de origem ou registro, por si, não prova terra devoluta; natureza pública/ônus de prova exigem apuração conforme pretensão, documentos e jurisprudência atual. Bem público não é usucapível. Indício de falsidade exige verificação e, se cabível, exame pericial; não declarar crime, nulidade ou autenticidade pela aparência do papel.

Compare polígono/localização e títulos com levantamento e bases oficiais adequadas, identificando fonte/data/datum, precisão, cobertura e status jurídico. Diferença de área, alerta de sobreposição no CAR/Sigef ou certidão negativa não prova, sozinha, domínio, fraude ou invalidade de toda a cadeia. Certificação técnica não substitui qualificação registral nem resolve disputa de divisas. Identificação georreferenciada e calendário do art.10/Decreto4.449 foram alterados pelo Decreto12.689/2025 para21/10/2029 nas hipóteses previstas; não aplicar cronograma antigo por hectares nem certificar nulidade universal de negócio atual sem certificado.

Terras públicas, indígenas, quilombolas, assentamentos, faixa de fronteira e unidades de conservação pedem atos e fontes oficiais específicos. Diferencie certificação cultural, RTID, demarcação/titulação e respectivas fases; mapa genérico não substitui ato, perímetro e regime. Categoria de UC, domínio público/privado, plano de manejo e restrição variam; nem toda UC transfere propriedade ao Estado. Em tema indígena, examinar CF231, Tema1031, Lei14.701 e decisões/efeitos atuais no ponto aplicável, sem presumir nulidade de qualquer imóvel perto de terra em estudo. Relate conflito e diligência, sem dar solução dominial automática por camada cartográfica.

2. DILIGÊNCIAS. Organize cronologia de cada título e parcela, com antecessor/sucessor, transmitente/adquirente, objeto, forma, registro e documento. Peça certidões de inteiro teor e documentos arquivados que esclareçam o ponto, não apenas certidão atual. Consulte Registro de Imóveis e acervo competente; Incra/SNCR/Sigef para cadastro/certificação; Receita para dados tributários; Funai, Incra/Palmares, órgão fundiário, SPU e gestor ambiental conforme objeto. Não atribuir CCIR à Receita ou dizer que todas as bases/camadas são públicas, completas e disponíveis no Sigef. Consulta sem cobertura/identificador não vira certidão negativa. Aquisição por estrangeiro: examine nacionalidade/residência, estrutura societária/controle e pessoas brasileiras equiparadas, operação, exceções e datas segundo Lei5.709/1971 e atos atuais. STF julgou ADPF342/ACO2463 em2026, mantendo restrições no âmbito decidido; não tratar a equiparação como descartada ou ainda sem decisão. Não usar IN70/2011 revogada nem percentagem societária isolada sem requisitos legais. MEI, módulo fiscal e FMP não são equivalentes. Limites individuais e soma municipal são distintos: art.3º trata de pessoa física e área contínua/descontínua; art.12 tem25%municipal e limite por nacionalidade com exceções. Autorização Incra, projeto e assentimento de segurança/fronteira têm hipóteses próprias; não afirmar exigência ou dispensa universal. Confira Lei8.629,art.23 e demais normas/decisões atuais no alcance necessário, sem transformar limite individual em50MEI por município ou transferir o regime de pessoa física a toda empresa.

3. ANÁLISE. Monte matriz fato/prova/norma/hipótese/diligência/efeito. Distinga vício do título, vício do registro, divergência técnica e simples pendência. Boa-fé, efeitos de nulidade/cancelamento, usucapião e direitos de terceiros dependem da hipótese, contraditório e norma; não dizer nulidade absoluta universal ou que registro mais antigo sempre prevalece. Risco decorre dos achados, não de estigma geográfico automático. Examine efeitos ambientais/possessórios relevantes ao domínio e ressalve diligência fora do escopo.

4. PARECER. Se apto, apresente identificação/escopo, documentos efetivamente examinados e ausentes, cadeia em tabela, achados fundamentados com grau de evidência, riscos e impacto no negócio, saneamento necessário e conclusão condicionada ou impeditivo demonstrado. Condições suspensivas, declarações/garantias e retenção são escolhas contratuais justificadas, não saneiam domínio público ou direito de terceiro. Seguro de título só pode ser cogitado após produto, elegibilidade, cobertura e exclusões concretos verificados; não afirmar disponibilidade/cobertura universal no Brasil ou recomendação automática por valor do imóvel.

5. VALIDAÇÃO. Confira identidade e origem, continuidade e disponibilidade, títulos e base oficial/status, contraste técnico, norma atual, terceiros/ocupação e escopo. Não afirmar consultas, autenticidade, inexistência de passivos ou aprovação do negócio que não foram comprovadas.

## Dicas

• Reconstrua títulos e identidade; CCIR/CAR/Sigef não substituem domínio.
• Alerta de sobreposição ou ausência de registro não prova automaticamente fraude, terra pública ou nulidade de toda cadeia.
• Categoria/fase de UC, terra indígena ou território quilombola e ato oficial precisam de exame próprio.
• Certidão atual e histórico/acervo respondem perguntas diferentes; registre o que foi realmente examinado.
• Seguro, retenção e garantias não curam domínio inválido; não presumir produto ou cobertura disponíveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
