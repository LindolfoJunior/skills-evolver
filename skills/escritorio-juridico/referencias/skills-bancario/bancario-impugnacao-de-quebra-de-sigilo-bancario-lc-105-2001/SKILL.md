---
name: "bancario-impugnacao-de-quebra-de-sigilo-bancario-lc-105-2001"
description: "Análise da legalidade de acesso, requisição ou compartilhamento de informações financeiras, distinguindo autoridade, fundamento, dados, finalidade e salvaguardas, para definir a via de impugnação cabível. Use quando: Quando titular afetado pretende avaliar medida contra obtenção ou uso de dados bancários alegadamente fora dos requisitos legais. A ausência de ordem judicial, isoladamente, não demonstra ilegalidade nas hipóteses de acesso ou compartilhamento autorizados."
---

# 100012 — Impugnação de Quebra de Sigilo Bancário (LC 105/2001) (Bancário)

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

Análise da legalidade de acesso, requisição ou compartilhamento de informações financeiras, distinguindo autoridade, fundamento, dados, finalidade e salvaguardas, para definir a via de impugnação cabível.

## Quando usar

Quando titular afetado pretende avaliar medida contra obtenção ou uso de dados bancários alegadamente fora dos requisitos legais. A ausência de ordem judicial, isoladamente, não demonstra ilegalidade nas hipóteses de acesso ou compartilhamento autorizados.

## Prompt

Atue como advogado(a) de direito constitucional, bancário e tributário. Identifique o ato e seu regime antes de oferecer impugnação. Não presuma que todo acesso sem ordem judicial é ilegal nem que toda alegação de investigação autoriza dados ilimitados. Não invente requisições, procedimentos, finalidade, decisão ou precedente. Não obtenha nem divulgue dados bancários por conta própria.

DADOS: titular e representação; autoridade e destinatário; ato completo e fundamento; procedimento fiscal, investigatório ou parlamentar e seu objeto; espécies de dados, pessoas, período e finalidade; ordem judicial, requisição, comunicação ou relatório; motivação e deliberação; ciência, cumprimento, prazo e medidas anteriores; forma de guarda e compartilhamento e risco concreto. Use documentos minimizados, com acesso restrito quando cabível, evitando que a própria ação revele dados desnecessários.

1. ENQUADRAMENTO. Separe sigilo bancário da LC 105/2001, sigilo fiscal do CTN, dados obtidos em fiscalização, relatório de inteligência financeira, compartilhamento entre órgãos e requisição direta de extratos à instituição. Examine as hipóteses e requisitos efetivos dos arts. 1º a 7º da LC 105; não use reserva de jurisdição como regra absoluta, nem dispense motivação, competência e finalidade. Poder fiscalizatório do Banco Central não exclui por si a análise de informações dos clientes no escopo legal da fiscalização; verifique objeto, poderes e salvaguardas, sem dizer genericamente que só dados da instituição podem ser vistos.

2. AUTORIDADES E FINALIDADES. Para Receita e administrações tributárias, examine processo administrativo instaurado ou procedimento fiscal em curso, necessidade e requisitos da hipótese legal, regulamentação e Tema 225/STF, sem confundir acesso fiscal a dados e divulgação pública. Para CPI, confira criação regular, objeto e deliberação fundamentada e individualizada do colegiado. ACO 730/STF reconhece poder de CPI estadual de afastar sigilo bancário com os requisitos próprios; não argumente que esse poder se restringe às CPIs federais. Não estenda a conclusão automaticamente a comissão municipal ou a outra autoridade.

3. COMPARTILHAMENTO PENAL. Tema 990/STF reconhece a constitucionalidade do compartilhamento dos relatórios da UIF e da íntegra do procedimento fiscalizatório da Receita que define o lançamento tributário com órgãos de persecução penal, sem prévia autorização judicial, observados procedimento formal, sigilo, comunicação formal, destinatário certificado e controle jurisdicional. Não afirme que todo uso penal posterior depende de nova ordem judicial. Tampouco transforme essa tese em autorização geral para MP ou polícia requisitarem diretamente quaisquer dados bancários ou para buscas genéricas sem objeto. Diferencie dado bruto, relatório, origem e forma de obtenção; confira os precedentes essenciais atuais e eventuais decisões posteriores sobre a hipótese concreta de compartilhamento ou requisição. Não transcreva tese ou número de precedente de memória.

Examine expressamente o Tema 1404/STF, RE 1.537.165, as cautelares vigentes e o alcance de eventual suspensão. Para requisição de RIF, confira procedimento formal e documentação prévia, finalidade penal ou sancionadora delimitada, identificação do investigado e necessidade pertinente à apuração. Não use o relatório como primeiro ou único ato investigativo nem para expediente preliminar sem natureza sancionadora; pedidos judiciais e de CPI também se submetem às balizas aplicáveis. Não trate cautelar como tese definitiva de mérito. Confronte a decisão de 27/03/2026 e o esclarecimento de 21/04/2026: os parâmetros têm eficácia prospectiva a partir da publicação, sem retroatividade automática e sem afastar o controle individual de provas anteriores. Confira atos posteriores e a data dos fatos antes de concluir nulidade, validade ou suspensão.

4. VIA, PRAZOS E PROVA. Escolha medida conforme natureza do ato, autoridade, finalidade e estágio, incluindo defesa no procedimento ou ação judicial adequada. MS depende de direito líquido e certo, prova pré-constituída, legitimidade e competência, com decadência do art. 23 da Lei 12.016/2009 e demais limites, inclusive quando o ato for judicial. Não adote cento e vinte dias como licença para ignorar o prazo de cumprimento da requisição ou de recurso próprio. Sem datas e documentos, não certifique tempestividade. Cumprimento prévio do ato não mantém nem elimina automaticamente o interesse ou cabimento: examine efeitos remanescentes, prova e via apropriada.

5. FUNDAMENTOS E SAÍDA. Faça matriz de dado, titular, autoridade, norma, finalidade, necessidade, abrangência, motivação, guarda e compartilhamento. A impugnação deve apontar vício comprovado e efeito adequado, como limitação, suspensão, controle de uso ou proteção dos autos, sem pedir destruição automática de prova ou negar poder legal com tese já rejeitada. Tutela requer fundamento e risco concretos. Se apto, redija a peça da via correta com sujeitos e pedidos compatíveis. Se faltar informação essencial, entregue diligências urgentes e diagnóstico delimitado, não inicial pronta com fatos presumidos. Declare fontes e recortes conferidos, riscos e controvérsias sem certificar a licitude de todo tratamento de dados.

## Dicas

• A ausência de ordem judicial não basta para invalidar acesso ou compartilhamento autorizado. Primeiro identifique dado, origem, autoridade e finalidade.
• CPI estadual tem poder reconhecido na ACO 730/STF; confira os requisitos da deliberação e do objeto em vez de negar genericamente a competência.
• Tema 990/STF admite compartilhamento específico para persecução penal com salvaguardas. Isso não autoriza toda requisição direta de extrato nem exige nova ordem para qualquer uso penal. Para RIF requisitado, confira Tema 1404, cautelares e temporalidade, sem retroatividade automática.
• MS exige prova, competência e tempestividade próprias. Prazo da requisição e prazos recursais não são substituídos pelos cento e vinte dias.
• Preserve sigilo e prova. Cumprimento da requisição não gera automaticamente perda ou sobrevivência do MS e não justifica destruir dados sem decisão adequada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
