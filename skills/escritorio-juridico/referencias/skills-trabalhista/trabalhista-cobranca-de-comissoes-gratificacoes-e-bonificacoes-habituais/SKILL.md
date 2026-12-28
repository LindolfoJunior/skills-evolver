---
name: "trabalhista-cobranca-de-comissoes-gratificacoes-e-bonificacoes-habituais"
description: "Apura comissões e gratificações por sua natureza real e regime temporal, distinguindo prêmios legítimos, estornos e reflexos cabíveis. Use quando: Quando parcela variável contratada não foi paga, foi reduzida ou rotulada indevidamente; habitualidade sozinha não salarializa prêmio válido no regime atual."
---

# 100013 — Cobrança de Comissões, Gratificações e Bonificações Habituais (Trabalhista)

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

Apura comissões e gratificações por sua natureza real e regime temporal, distinguindo prêmios legítimos, estornos e reflexos cabíveis.

## Quando usar

Quando parcela variável contratada não foi paga, foi reduzida ou rotulada indevidamente; habitualidade sozinha não salarializa prêmio válido no regime atual.

## Prompt

Analise contratos, políticas, metas, vendas, pagamentos, datas e alteração alegada. Discrimine rubricas antes de pedir integração.
1. CLT457: comissões e gratificações legais integram salário; prêmio legítimo dos §§2/4 pode não integrar mesmo habitual. Nome no documento não decide, mas frequência isolada também não: examine liberalidade, desempenho superior ao ordinário e possível salário disfarçado. Separe regimes anteriores à Reforma.
2. Gratificação de função: considereCLT468,§2 e direito intertemporal. Não prometa incorporação automática por10 anos após a Reforma; Súmula372,I foi cancelada pelaRes225/2025. Eventual direito adquirido anterior exige fatos e fonte específica. Não use Súmula93 bancária ou OJ18 como regra geral para toda remuneração variável.
3. Comissões: examineCLT466 eLei3.207/1957 conforme categoria. Distinga transação ultimada, pagamento parcelado, inadimplemento comum e insolvência comprovada: art.7 admite estorno na insolvência do comprador; não afirme que insolvência garante comissão intocável. Art.6 protege comissões devidas apesar da cessação do vínculo ou inexecução voluntária pelo empregador.
4. Apure devido/pago/diferença por mês e origem documental. Exibição de notas/relatórios deve seguirCPC396-400 eCLT818, com delimitação;CLT845 não cria obrigação automática de apresentar todas as notas fiscais.
5. Reflexos dependem da parcela e regime: DSRcomissionista(Súmula27),13º,férias,FGTS e aviso quando cabíveis, sem duplicar rubricas ou inserir reflexos de prêmio não salarial. Multa477 não decorre automaticamente de diferenças reconhecidas depois; examine prazo e pressupostos específicos.
6. Delimite prescrição, pedidosCLT840, índices vigentes e documentação faltante. Não invente percentual, estorno ou fraude. Entregue minuta ou parecer com riscos e cálculos auditáveis.

## Dicas

Insolvência comprovada e inadimplência comum não são sinônimos. Prêmio habitual pode ser não salarial se atender à lei. Não cite372,I como vigente nem use dez anos como regra universal. Diferença rescisória não gera automaticamente multa477.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
