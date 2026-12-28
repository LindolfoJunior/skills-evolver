---
name: "trabalhista-habilitacao-de-credito-trabalhista-em-falencia-ou-recuperacao-judicial"
description: "Estrutura habilitação ou divergência trabalhista conforme a fase da insolvência, distinguindo recuperação judicial, falência, fato gerador e classificação. Use quando: Quando crédito trabalhista precisa ser apurado, reservado ou incluído em recuperação judicial ou falência; identificar edital, fase e competência antes de escolher a medida."
---

# 100008 — Habilitação de Crédito Trabalhista em Falência ou Recuperação Judicial (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura habilitação ou divergência trabalhista conforme a fase da insolvência, distinguindo recuperação judicial, falência, fato gerador e classificação.

## Quando usar

Quando crédito trabalhista precisa ser apurado, reservado ou incluído em recuperação judicial ou falência; identificar edital, fase e competência antes de escolher a medida.

## Prompt

Elabore minuta de habilitação/divergência/impugnação apenas após identificar a fase e o destinatário correto.
1. Obtenha processo, decisão de recuperação ou falência, editais, relações de credores, plano, administrador judicial e documentos do crédito. Compare valor já listado e pagamento realizado; não habilite FGTS já depositado novamente.
2. Separe recuperação judicial de falência. Na recuperação, avalie art.49 da Lei11.101/2005 e Tema1051/STJ: o fato gerador define existência do crédito, não a data da sentença ou trânsito. Classifique cada competência; reconhecimento posterior não torna automaticamente o crédito extraconcursal.
3. O teto de150 salários mínimos por credor do art.83,I é classificação da falência, com excedente trabalhista na classe quirografária prevista em83,VI,c; não o transplante automaticamente à classe trabalhista da recuperação. Distinga créditos decorrentes de acidente de trabalho, plano recuperacional e regras dos arts.41/54. Para quantificar teto, fundamente data-base do salário mínimo e regime aplicável, não escolha automaticamente data do pedido de recuperação.
4. Separe créditos concursais, restituições, extraconcursais do art.84 e pagamentos especiais. Não prometa prioridade absoluta ou recebimento integral: há ordem interna e disponibilidade de ativo. Salários por serviços posteriores à falência têm tratamento próprio. Danos decorrentes do trabalho exigem qualificação do título, não classificação quirografária automática. Súmula307/STJ trata de restituição de adiantamento de contrato de câmbio, não de FGTS.
5. Observe art.6,§§2/3: apuração do crédito trabalhista na Justiça especializada e inclusão/reserva conforme competência e fase, com comunicação ao juízo concursal. Não exija sempre trânsito para qualquer providência nem peça execução individual contra bens sujeitos ao concurso sem analisar a competência.
6. Rito: habilitação/divergência administrativa em15 dias do edital pertinente (art.7,§1); impugnação judicial em10 dias da relação do administrador (art.8). Não confunda com objeção ao plano. Habilitação retardatária segue art.10, estágio do quadro-geral e efeitos específicos; verifique inclusive prazo decadencial falimentar e transição legal. Prazos da Lei11.101 contam-se em dias corridos (art.189,§1,I), sem transportar automaticamente CLT775.
7. Memória discrimina principal, atualização até o marco do art.9,II, competências, natureza, classe, valor já reconhecido/pago e diferenças; respeite título, incidências e regimeFGTS, sem fórmula8%+40% para todos.
8. Peça só a providência adequada: inclusão, retificação, reserva ou impugnação, com provas e valores. Indique riscos, prazos efetivos, documentos faltantes e fontes oficiais. Não invente jurisprudência nem assegure pagamento.

## Dicas

Falência e recuperação não usam indiscriminadamente o mesmo teto/classificação. Tema1051 considera fato gerador, não sentença.15 dias administrativos não são10 dias de impugnação judicial. A Súmula307/STJ não fundamenta FGTS. Verifique art.10 antes de afirmar habilitação tardia sem limite.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
