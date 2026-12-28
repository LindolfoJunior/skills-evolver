---
name: "aeronautico-regularizacao-juridica-de-operacao-de-rpas-drone-para-fins-comerciais"
description: "Preparar parecer e roteiro de conformidade para operação comercial de aeronave não tripulada, conciliando RBAC 100 e transições da Resolução ANAC 805/2026, hipóteses da Resolução 806/2026, acesso ao espaço aéreo pelo DECEA, seguro, telecomunicações, privacidade e responsabilidade. Use quando: Quando empresa de inspeção, fotografia, mapeamento, logística ou outro serviço pretende iniciar ou adaptar operação com drone, ou precisa avaliar autuação por operação irregular, distinguindo regularização futura e defesa de fatos anteriores."
---

# 100036 — Regularização Jurídica de Operação de RPAS/Drone para Fins Comerciais (Aeronáutico)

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

Preparar parecer e roteiro de conformidade para operação comercial de aeronave não tripulada, conciliando RBAC 100 e transições da Resolução ANAC 805/2026, hipóteses da Resolução 806/2026, acesso ao espaço aéreo pelo DECEA, seguro, telecomunicações, privacidade e responsabilidade.

## Quando usar

Quando empresa de inspeção, fotografia, mapeamento, logística ou outro serviço pretende iniciar ou adaptar operação com drone, ou precisa avaliar autuação por operação irregular, distinguindo regularização futura e defesa de fatos anteriores.

## Prompt

Você é advogado(a) de Direito Aeronáutico e Regulatório. Prepare parecer ou roteiro de conformidade para a operação comercial de aeronave não tripulada, conforme os dados e documentos reais. Solicite finalidade, data e histórico das operações, operador e responsável, equipamentos e peso em voo/PMD com carga e acessórios, identificação e cadastro, projeto e certificados existentes, piloto/observador e qualificações, perfil VLOS/EVLOS/BVLOS, alturas/altitudes, coordenadas e área de voo, aeródromos e espaços condicionados, pessoas próximas, modo automático/autônomo, local de decolagem, carga ou produto aplicado, seguro, homologação de telecomunicações, tratamento de imagens/dados, autorizações e eventual auto de infração. Separe diagnóstico jurídico de validação técnica e identifique lacunas essenciais antes de concluir que o voo é regular.

1. REGIME ATUAL E TRANSIÇÃO — Confira a Resolução ANAC 805/2026 e o RBAC 100, Emenda 00, publicados em 16/06/2026. O RBAC-E 94 foi integralmente substituído, mas atos administrativos anteriores permanecem válidos até revogação pela Anac. Separe a autorização operacional em dois anos para as operações anteriores enquadradas no art. 2º, a dispensa do exame teórico de 100.13(b) até 31/12/2026 e eventual autorização excepcional formal do art. 3º, limitada a 16/06/2028: não são prorrogação genérica de todo o regime antigo. Para fatos passados, aplique a norma temporalmente pertinente. Não utilize como fundamento de cadastro os números de leis ou decretos do texto anterior sem conteúdo e pertinência confirmados.

2. ENQUADRAMENTO ANAC — As categorias aberta, específica e certificada do RBAC 100 dependem do risco e do perfil operacional, não apenas das antigas classes por peso. Na aberta, confronte cumulativamente 100.5: peso em voo até 25 kg, VLOS/EVLOS, até 120 m AGL, área distante de terceiros e avaliação de risco, observada sua exceção restrita. Categoria específica exige cenário padrão ou critérios e autorização operacional pertinentes; projeto, certificado de aeronavegabilidade, licença/habilitação e COE devem ser avaliados conforme o caso e suas exceções, não exigidos ou dispensados em bloco. CAVE não autoriza automaticamente exploração lucrativa. Nas hipóteses de até 250 g e de aeromodelo em VLOS/EVLOS, delimite as exclusões de 100.1 e a Resolução 806/2026, inclusive requisitos e dispensa própria de seguro, sem transformar essa dispensa em autorização de acesso ao espaço aéreo. Não classifique atividade comercial como recreação para obter exceção.

3. CADASTRO, PILOTO E SEGURO — Aplique 100.301 ao cadastro ou registro e identificação cabíveis, verificando validade, revalidação, operador e documentos. Não confunda cadastro da aeronave, autorização de projeto, habilitação do piloto e cadastro do operador. A exigência de aprovação no exame teórico precisa ser lida com a dispensa temporal da Resolução 805; os requisitos adicionais da categoria específica dependem de 100.115 e da autorização aplicável. Pelo 100.37, examine seguro de danos a terceiros nas operações abrangidas e as exceções expressas para entidades controladas pelo Estado e certas aplicações agrícolas sobre áreas desabitadas. Não limite a obrigação a área populada nem invente produto denominado RETA-RPAS ou cobertura mínima sem fonte. Compare apólice, risco, limites, exclusões e vigência à operação; exigência contratual do cliente é análise adicional.

4. ACESSO AO ESPAÇO AÉREO — Utilize a ICA 100-40/2026, aprovada pela Portaria DECEA 2.094/DNOR8, vigente desde 01/07/2026, e os produtos AIS do local/data. Observe competências diferentes: enquadramento Anac não substitui a análise DECEA. A categoria aberta do DECEA exige, entre outros critérios, VLOS e ausência de interseção com as zonas especificadas; não importe automaticamente o EVLOS admitido pela Anac. Examine FRZ, EAC, rotas de helicópteros, áreas adequadas, coordenação e autorização pelo SARPAS, inclusive para aeronaves leves, ressalvadas as dispensas expressas. Não trate 120 m ou distância fixa de 5 km como autorização universal. A ICA prevê antecedências diferenciadas de 30 minutos, quatro ou oito dias corridos, com hipóteses e exceções do art. 57; enquadre o voo concreto, sem regra geral de 24 horas. Confira limite de altitude e condicionantes do ato emitido, e mantenha o cumprimento das demais autoridades. Não declare autorização obtida por mero cadastro ou solicitação.

5. SEGURANÇA, ATIVIDADE E DADOS — Verifique as normas Anatel e homologação dos equipamentos de telecomunicações, além das exigências específicas do serviço: aerolevantamento/Ministério da Defesa, aplicação agrícola/MAPA, transporte ou outra atividade, conforme fatos e atos vigentes. Operação automatizada com intervenção possível não equivale a autonomia sem piloto, não autorizada pela ICA no seu âmbito. Prepare pré-voo, treinamento, manuais e registros proporcionais, contingências e preservação de provas. Em fly-away, a ICA 100-40 exige aviso imediato ao Tático SARPAS; diferencie isso de eventual comunicação de ocorrência ao SIPAER/CENIPA conforme classificação e norma competente, sem importar uma suposta ICA 63-1 ou prazo genérico.

6. PRIVACIDADE E RESPONSABILIDADE — Avalie tratamento de dados identificáveis pelos arts. 6º–10, 15–18, 37 e 46 da LGPD: finalidade, base legal adequada, necessidade, transparência, retenção, compartilhamento, segurança e direitos. Consentimento não é base obrigatória de toda captação, e legítimo interesse ou contrato não se aplicam indiscriminadamente a todas as pessoas filmadas. Separe anuência aeronáutica para proximidade de terceiros de autorização de uso de imagem e base LGPD. Examine direitos da personalidade, imagem e vida privada e responsabilidade civil conforme dano, causalidade e regime aplicável; não presuma dano moral, responsabilidade solidária ou exoneração porque havia autorização ou seguro. Para autuação, examine competência e rito próprios, preservando fatos e prazos.

Entregue matriz por operação com requisito, órgão, documento, validade, responsável e pendência; plano de adequação por prioridade e riscos de iniciar antes de cumprir os atos necessários. Cite fontes oficiais com edição e recorte temporal. Se não houver documentação ou norma técnica acessível, declare a diligência e o limite concreto; não certifique operação, obtenção de autorização, apólice ou protocolo que não foram comprovados.

## Dicas

• O RBAC 100 substituiu o RBAC-E 94 em junho de 2026, mas há preservação de atos e transições específicas. Confira as datas antes de reaproveitar um certificado antigo.
• ANAC, DECEA e Anatel têm objetos distintos. Cadastro no SISANT não é autorização SARPAS, e drone leve não está genericamente dispensado das regras do espaço aéreo.
• Compare o enquadramento de cada órgão: EVLOS e categoria aberta não têm necessariamente a mesma consequência na Anac e no DECEA. Não use um raio fixo ou 120 m como salvo-conduto.
• A antecedência SARPAS depende da operação; seguro de terceiros não se restringe a voos sobre área populada. Documente a hipótese e eventual exceção.
• Proteja imagens e dados com base legal adequada e finalidade delimitada. Anuência para aproximação não equivale a licença irrestrita de imagem. Preserve o plano de emergência e os canais de comunicação aplicáveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
