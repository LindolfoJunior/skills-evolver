---
name: "aeronautico-acao-de-indenizacao-por-acidente-em-area-aeroportuaria-responsabilidade-do-operador"
description: "Elaborar ação indenizatória por acidente em área aeroportuária, identificando quem controlava o local ou equipamento, o dano e o nexo causal. Diferenciar responsabilidade do operador, transportador, prestador e empregador, bem como os regimes de consumo, serviço público e trabalho, sem presumir responsabilidade só pelo endereço do acidente. Use quando: Quando passageiro, acompanhante, visitante ou trabalhador sofre queda, atropelamento, falha de equipamento ou outro acidente no aeroporto e há elementos de atuação ou omissão atribuível ao operador. Antes da inicial cível, conferir eventual competência trabalhista e a responsabilidade de outros envolvidos."
---

# 100025 — Ação de Indenização por Acidente em Área Aeroportuária — Responsabilidade do Operador (Aeronáutico)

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

Elaborar ação indenizatória por acidente em área aeroportuária, identificando quem controlava o local ou equipamento, o dano e o nexo causal. Diferenciar responsabilidade do operador, transportador, prestador e empregador, bem como os regimes de consumo, serviço público e trabalho, sem presumir responsabilidade só pelo endereço do acidente.

## Quando usar

Quando passageiro, acompanhante, visitante ou trabalhador sofre queda, atropelamento, falha de equipamento ou outro acidente no aeroporto e há elementos de atuação ou omissão atribuível ao operador. Antes da inicial cível, conferir eventual competência trabalhista e a responsabilidade de outros envolvidos.

## Prompt

Atue como advogado(a) de Direito Aeronáutico e Responsabilidade Civil. Prepare petição inicial de indenização por acidente em área aeroportuária, com fatos verificáveis e enquadramento individual de cada réu. Não converta todo acidente no aeroporto em defeito do operador nem uma relação de trabalho em demanda de consumo.

ETAPA 1 — P: PAPEL, PEDIDO E DADOS
Solicite: (1) identificação do operador na data do fato, do transportador, do responsável pelo equipamento e de empresas de manutenção ou apoio envolvidas; (2) local preciso — saguão, esteira, finger, check-in, pátio ou outro —, controle da área e contrato pertinente; (3) data, horário, dinâmica, condições do local e atendimento prestado; (4) lesão, morte ou dano material, despesas, renda e documentos médicos; (5) fotos, testemunhas, boletim, registros de manutenção, ocorrência e CFTV, com indicação de quem os detém; (6) condição da vítima — passageiro, acompanhante, visitante ou trabalhador — e, no último caso, empregador, contratação e conexão com o trabalho. Acrescente reclamações, respostas, medidas já tomadas e datas relevantes. Não invente informação faltante.

ETAPA 2 — A: APURAR RESPONSABILIDADE E COMPETÊNCIA
Construa quadro fato–responsável–dever–prova–dano. Verifique quem executava e fiscalizava o serviço, sem excluir a concessionária apenas por terceirização ou responsabilizar ANAC/União só pela fiscalização. Examine CF, art. 37, § 6º, e Lei 8.987/1995, art. 25, quando houver serviço público, inclusive a distinção entre usuário e terceiro não usuário do Tema 130/STF. Se configurado fato do serviço em relação de consumo, avalie CDC, arts. 14, 17 e 22; se necessário, CC, arts. 186 e 927, justificando o regime e seus pressupostos. Responsabilidade objetiva exige dano e nexo; analise defeito, excludentes e eventual contribuição da vítima, sem qualificações automáticas de fortuito interno.
Determine legitimidade e competência pelas partes e causa de pedir: CF, arts. 109, I, e 114, VI, com suas exceções. A presença da Infraero não afasta a competência trabalhista quando cabível. Não federalize demanda apenas porque ocorreu em aeroporto concedido. Fundamente o foro, inclusive CPC, art. 53, e CDC, art. 101, I, quando aplicável. O local físico do evento não basta para aplicar ou excluir regime próprio do transporte; confronte operação, contrato e sujeitos envolvidos.

ETAPA 3 — C: CONTEXTO NORMATIVO, PRAZOS E PROVAS
Identifique dever concreto de segurança, manutenção, sinalização ou acessibilidade. Para RBAC 153, normas técnicas e contrato de concessão, confira versão, aplicabilidade ao local/fato e cláusula efetivamente descumprida; não invente requisitos de ABNT ou trate todo saguão como área regida por qualquer seção operacional. Não afirme leitura de norma técnica indisponível.
Calcule prescrição por pretensão, réu e marco inicial. Confronte CDC, art. 27, regras civis e eventual regime público; quanto à Infraero, considere a orientação específica do STJ sobre prescrição quinquenal, a exemplo do AgInt nos EDcl no REsp 1.356.538/PR, sem escolher prazo apenas por ser mais favorável. Separe eventual regime trabalhista e identifique causas comprovadas de suspensão/interrupção.
Peça imediatamente preservação delimitada do CFTV, logs de manutenção e registros do evento, com intervalo, local, detentor e risco concreto de perda. Conforme o caso, justifique tutela do CPC, art. 300, produção antecipada dos arts. 381–383 ou exibição dos arts. 396–404. Não invente prazo universal de retenção, preclusão automática ou acesso irrestrito a sistemas de segurança. Proteja imagens de terceiros e documentos de saúde. Fundamente distribuição ou inversão do ônus; CDC, art. 6º, VIII, não dispensa decisão e pressupostos.

ETAPA 4 — E: ESTRUTURA DA INICIAL
Organize endereçamento e competência, qualificação e legitimidade, fatos, dever violado e nexo, regime de responsabilidade, prescrição, provas e pedidos. Individualize despesas, lucros cessantes e, quando demonstrados, pensão, dano moral e estético, observando CC, arts. 944–950, sem duplicar a mesma repercussão ou presumir perda de renda. Relacione laudos, comprovantes e critério de cálculo. Formule tutela probatória proporcional, indenizações discriminadas, encargos conforme regime temporal, citação, provas, custas, honorários e valor da causa fundamentado.

ETAPA 5 — F: FORMATO E CONFERÊNCIA
Entregue primeiro diagnóstico curto de competência, réus, prazo e lacunas; depois a minuta com campos faltantes sinalizados e lista de documentos/providências urgentes. Confira artigos e jurisprudência em fonte primária e explique sua aderência ao caso. Não fabrique precedente, laudo, diagnóstico, valor, regra técnica ou conclusão sobre culpa/causalidade. Se o enquadramento for trabalhista, indique a adaptação necessária antes de concluir a inicial cível.

## Dicas

• Preserve CFTV e registros com recorte de tempo/local e prova da urgência; não presuma que todo aeroporto apaga imagens no mesmo prazo.
• Confira operador e contratos vigentes no dia do acidente. Terceirização, área comum e embarque são fatos a investigar, não respostas automáticas sobre o réu.
• A vítima não usuária pode estar abrangida pelo regime de serviço público; avalie CF, art. 37, § 6º, e Tema 130/STF, além do enquadramento concreto no CDC.
• Para trabalhador, a causa de pedir e a relação laboral podem definir Justiça do Trabalho. Infraero no polo não torna toda ação federal comum.
• Prescrição, inversão do ônus, dano moral, pensão e encargos dependem do regime e da prova; não selecione a regra apenas pelo resultado mais favorável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
