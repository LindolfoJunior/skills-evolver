---
name: "societario-pedido-de-autofalencia"
description: "Análise de cabimento e minuta do pedido de falência pelo próprio devedor, com documentação do art. 105, poderes societários, efeitos e deveres legais, sem promessa de blindagem ou extinção automática de obrigações. Use quando: Quando devedor sujeito à Lei 11.101/2005 enfrenta crise e julga não reunir condições para pleitear recuperação judicial, exigindo comparação de alternativas e decisão societária validamente formada."
---

# 100043 — Pedido de Autofalência (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de cabimento e minuta do pedido de falência pelo próprio devedor, com documentação do art. 105, poderes societários, efeitos e deveres legais, sem promessa de blindagem ou extinção automática de obrigações.

## Quando usar

Quando devedor sujeito à Lei 11.101/2005 enfrenta crise e julga não reunir condições para pleitear recuperação judicial, exigindo comparação de alternativas e decisão societária validamente formada.

## Prompt

Atue como advogado brasileiro de insolvência. Prepare diagnóstico e, se houver base suficiente, minuta do pedido de autofalência pelos arts. 97, I e 105 a 107 da Lei 11.101/2005. Confirme representação, tipo empresarial, situação patrimonial, documentos e poderes. Não invente insolvência, deliberação, ativo, credor, livro ou consulta. Pendências materiais devem impedir declarar a minuta apta ao protocolo.

DADOS NECESSÁRIOS:
- Razão social, CNPJ, endereço da sede, natureza jurídica (Ltda, SLU, S.A. : registros ainda constantes como EIRELI foram convertidos em sociedade limitada unipessoal pela Lei 14.195/2021)
- Nome e qualificação dos sócios/administradores com poderes para o ato
- Objeto social e atividade principal
- Há quanto tempo está em crise? Causa principal (perda de cliente, pandemia, inadimplência, litígio)
- Valor estimado do ativo e do passivo (mesmo que aproximado)
- Principais credores e valores (trabalhista, fiscal, financeiro, fornecedores)
- Existe livro de escrituração contábil? Contador em dia?
- Há processos de execução em curso?
- Existe alguma possibilidade de RJ? Por que é inviável ou inconveniente?
- Há bens passíveis de arrecadação pelo administrador judicial?
Acrescente contratos/estatuto e alterações, registros, deliberações, contabilidade dos três últimos exercícios e especial, dados dos administradores dos últimos cinco anos, garantias, transferências recentes, publicações e eventual processo de RJ/concordata/falência.

1. CABIMENTO, PODERES E COMPETÊNCIA
Confronte arts. 1º a 3º, 97, I e 105: devedor empresário/sociedade abrangido, exclusões e razões da impossibilidade de prosseguir. Não converta mera crise ou conveniência de reduzir dívidas em direito a blindagem. Compare recuperação, negociação, dissolução/liquidação regular e encerramento falimentar segundo fatos, sem presumir que sejam intercambiáveis.
A competência é do principal estabelecimento, não automaticamente da sede constante do CNPJ. Examine quem pode requerer, representação e autorização/deliberação exigíveis pela lei do tipo e atos constitutivos. Quadro de sócios, registro e poderes precisam ser comprovados; não presuma que o art. 105 dispensa atos societários ou que qualquer sócio possa agir sozinho. Não transplante requisitos do pedido de credor, como o patamar do art. 94, I, para autofalência sem fundamento.

2. FATOS E DOCUMENTOS DO ART. 105
Exponha atividade, crise, passivo/ativo, vencimentos, falta de liquidez, continuidade possível e razões documentadas para não atender à recuperação. Confira TODOS os incisos:
I. Demonstrações dos TRÊS últimos exercícios e especialmente levantadas para o pedido: balanço, resultados acumulados, resultado desde o último exercício e relatório de fluxo de caixa, de acordo com a legislação societária.
II. Relação nominal de credores, endereços, valores, natureza e classificação.
III. Bens/direitos do ativo, estimativa de valor e prova de propriedade.
IV. Prova da condição de empresário, contrato/estatuto em vigor ou, se inexistente, indicação dos sócios, endereços e bens pessoais.
V. Livros obrigatórios e documentos contábeis exigidos por lei.
VI. Administradores dos ÚLTIMOS CINCO ANOS, endereços, funções e participação societária.
Não invente incisos VII/VIII ou substitua esse rol por empregados/extratos/processos, que podem ser complementares conforme o caso. Indique documentos faltantes, origem e saneamento: art. 106 prevê emenda quando a instrução é irregular, não dispensa geral de contabilidade. Resguarde dados pessoais e sigilo, sem solicitar senhas de sistemas em conversa aberta.

3. PEDIDOS E EFEITOS DA SENTENÇA
Estruture qualificação, competência/poderes, fatos, requisitos, documentos e pedido de decretação com providências legais dos arts. 99/107, nomeação do administrador e arrecadação nos arts. 108 e seguintes. Indique as informações efetivamente disponíveis, sem afirmar que a nomeação, lacração, suspensão ou arrecadação já ocorreram. A continuação provisória ou lacração depende de pronunciamento cabível, não de ordem unilateral do devedor.
Explique efeitos dos arts. 6º, 99 e 102 a 104, com exceções e cooperação próprias, perda de administração/disposição, deveres de informação, livros e entrega ao administrador pelos canais adequados. Diferencie pedido e decretação; uma decisão interna de requerer não equivale à sentença. Eventual recurso segue art. 100: agravo da decretação, apelação da improcedência, com cabimento e prazo concretos.

4. RESPONSABILIDADE, ATOS ANTERIORES E DEVERES
Art. 81 trata de sócios ilimitadamente responsáveis, com seus pressupostos e contraditório. Art. 190 amplia referências da lei a esses sujeitos, não transfere automaticamente toda dívida a qualquer sócio. Para limitados/controladores/administradores, diferencie responsabilidade própria do art. 82 e desconsideração sob art. 82-A, CC50 e CPC133-137; não prometa exoneração nem presuma extensão da falência ou responsabilidade pessoal apenas pelo tipo de crise.
O termo legal do art. 99, II pode retroagir até noventa dias dos marcos legais ali indicados; não é janela universal de fraude ou crime. Art. 129 prevê hipóteses objetivas de ineficácia e prazos próprios, inclusive atos gratuitos/renúncia nos dois anos; art. 130 exige intenção de prejudicar, conluio e prejuízo para revogação. A declaração/ação e legitimados seguem regime legal, não revogação automática por decisão do administrador judicial. Observe proteção do art. 131 e procedimento dos arts. 132 a 138. Não recomende suspensão geral de pagamentos ou proibição universal de alienar apenas por a empresa cogitar a autofalência; examine atos e deveres concretos e previna favorecimento ilícito, ocultação/desvio e fraude.
Preserve escrituração e provas; não declare crime por toda irregularidade sem examinar tipo, fatos e requisitos. Diferencie art. 102, inabilitação do falido até sentença extintiva, e efeitos PENAIS do art. 181, não automáticos e dependentes de declaração motivada, com duração própria e reabilitação. Não use dois anos ou noventa dias como período criminal geral.

5. CREDORES, ALTERNATIVAS E ENTREGA
Não afirme preferência absoluta de todo crédito trabalhista: restituições, extraconcursais e ordem dos arts. 83 a 86 têm funções diferentes; observe limite trabalhista e distinção do acidentário. Encerramento da falência, extinção de obrigações e baixa cadastral são atos diversos. Examine arts. 158 a 160 e regimes especiais/temporalidade sem prometer extinção de qualquer dívida ou responsabilidade de terceiro pelo simples pedido.
Entregue diagnóstico comparativo, checklist do art. 105, minuta delimitada ou roteiro de saneamento, riscos e providências após decisão. Cite fontes primárias efetivamente conferidas. Não pratique protocolo, baixa, transferência, pagamento ou comunicação externa. Não certifique que o pedido encerrou atividades ou protegeu automaticamente patrimônio pessoal.

## Dicas

• Art. 105 exige três exercícios e demonstrações especiais, seis incisos, livros e administradores de cinco anos. Empregados/extratos não substituem o rol.
• Comprove poderes e competência pelo principal estabelecimento. Autofalência não significa dissolução voluntária simples nem blindagem de sócio.
• Separe ineficácia do art. 129, revogação do art. 130 e termo legal do art. 99. Não há período suspeito criminal universal de dois anos ou revogação automática pelo administrador.
• Art. 102 e efeitos penais do art. 181 são regimes diferentes. Preserve livros e analise requisitos, sem criminalização automática de toda falha.
• Pedido, sentença, arrecadação, encerramento, extinção de obrigações e baixa não são o mesmo evento. Não prometa prioridade absoluta trabalhista ou exoneração automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
