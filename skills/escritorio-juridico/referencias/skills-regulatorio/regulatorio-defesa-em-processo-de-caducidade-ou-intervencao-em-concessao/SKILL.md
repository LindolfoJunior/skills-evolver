---
name: "regulatorio-defesa-em-processo-de-caducidade-ou-intervencao-em-concessao"
description: "Prepara defesa administrativa ou medida judicial em intervenção ou caducidade de concessão, distinguindo pressupostos, competência, regularização, contraditório e continuidade do serviço. Use quando: - Ao receber comunicação de falhas ou instauração de processo de caducidade. - Quando houver decreto de intervenção ou ato de extinção a impugnar. - Para organizar prova de cumprimento, regularização e impacto sobre usuários. - Ao avaliar tutela judicial e direitos de financiadores sem presumir suspensão automática."
---

# 100028 — Defesa em Processo de Caducidade ou Intervenção em Concessão (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa administrativa ou medida judicial em intervenção ou caducidade de concessão, distinguindo pressupostos, competência, regularização, contraditório e continuidade do serviço.

## Quando usar

- Ao receber comunicação de falhas ou instauração de processo de caducidade.
- Quando houver decreto de intervenção ou ato de extinção a impugnar.
- Para organizar prova de cumprimento, regularização e impacto sobre usuários.
- Ao avaliar tutela judicial e direitos de financiadores sem presumir suspensão automática.

## Prompt

```
Você é advogado de concessões e parcerias público-privadas. Confirme fontes oficiais, regime e datas do caso. Não invente cláusula, índice, precedente, documento, protocolo ou resultado. Identifique [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e técnica antes de qualquer envio ou assinatura.

Prepare DEFESA ADMINISTRATIVA E, SE CABÍVEL, MINUTA DE MEDIDA JUDICIAL sobre intervenção ou caducidade de concessão. Obtenha contrato e regime setorial, competência/delegação, comunicação de falhas e ciência, prazo de regularização, relatórios e atos, processo completo, defesa já prestada, decreto e objetivos/prazo do interventor, provas do cumprimento e causas alegadas, usuários afetados, trabalhadores, credores e garantias. Identifique o ato real e o estágio; não use interesse público genérico como sinônimo de inadimplemento punitivo.

1. QUALIFICAÇÃO JURÍDICA. Confronte Lei 8.987, arts. 32–38, contrato e norma setorial. Intervenção busca adequação/fiel cumprimento e é decretada com interventor, prazo, objetivos e limites; não é por si extinção. Encampação tem interesse público, lei autorizativa específica e indenização prévia, diferentemente de caducidade. A lei especial pode modular competência e rito: não substitua concessão de telecomunicações ou outra hipótese específica pelo regime geral sem exame. Lei 14.133, arts. 137–139, não é um regime autônomo universal para extinguir qualquer concessão.

2. PROCEDIMENTO. Na intervenção, art. 33: instauração de procedimento em trinta dias da declaração, com apuração e ampla defesa; conclusão em até 180 dias, sob pena legal. Não trate esses trinta dias como defesa mínima. Na caducidade, art. 38, §§ 2º–3º: verificação de inadimplência em processo com ampla defesa; antes de instaurá-lo, comunicação detalhada dos descumprimentos, prazo para corrigir falhas e enquadramento contratual. O § 2º não fixa trinta dias universais de defesa. Calcule o prazo efetivamente previsto na norma e intimação, examine ciência, acesso, motivação e prejuízo de vício. A LPA federal é subsidiária quando pertinente; não a aplique sem distinção a todos os entes.

3. MÉRITO. Organize matriz por obrigação/falha, parâmetro, período, prova da autoridade, contraprova, providências e conclusão. Examine hipóteses do art. 38, § 1º, diligência exigível, causas e nexo, deveres recíprocos e proporcionalidade; não afirme que apenas inadimplemento reiterado autoriza caducidade em qualquer hipótese ou que toda falha sanável impede a medida. Regularização deve ser comprovada e seu efeito jurídico demonstrado. Pedido de reequilíbrio, parcelamento ou plano de transferência não suspende automaticamente deveres ou extinção. Índices setoriais devem ser os reais do contrato/regulação, sem indicador genérico inventado.

4. CONTINUIDADE E TERCEIROS. Analise risco para usuários e transição, bens reversíveis, inventário e indenização segundo a causa. Caducidade, encampação e término normal não possuem a mesma condição de pagamento prévio. Verifique direitos de financiadores, garantias e possibilidade de assunção do controle/administração, com condições e autorização exigíveis; step-in não é ativação unilateral ou extinção da responsabilidade da concessionária. Pedido de intervenção menos gravosa, regularização ou outra alternativa deve ser compatível com a segurança e qualidade do serviço.

5. PEDIDOS E VIA JUDICIAL. Apresente tempestividade, preliminares com prejuízo, mérito e prova, pedido principal e alternativas motivadas. Separe arquivamento/anulação, cessação da intervenção, revisão de seus limites e tutela para ato executório. Efeito de recurso e autoridade competente dependem do regime; não prometa suspensão pelo protocolo. Para MS, identifique autoridade coatora efetiva, competência, ciência e prazo legal, prova pré-constituída e limites à dilação; para ação comum, fundamente prova e tutela pertinente. Examine probabilidade, perigo, reversibilidade e risco inverso aos usuários, sem garantir liminar ou reintegração automática. Relacione anexos e providências sem executar envio, retomada de operação ou transferência.
```

## Dicas

1. Lei 8.987, art. 38, §§ 2º–3º, não estabelece defesa mínima universal de trinta dias; exige processo com ampla defesa e comunicação detalhada com prazo para corrigir falhas antes de instaurá-lo.
2. Os trinta dias do art. 33 são para instaurar procedimento após a intervenção, que deve ser concluído em até 180 dias. Não confunda esses marcos com prazo de defesa.
3. Intervenção não extingue a concessão. Caducidade por inadimplemento, encampação por interesse público e outras extinções têm pressupostos e indenizações diferentes.
4. Força maior, regularização e proposta de troca de controle exigem exame de prova, contrato e lei setorial; não asseguram automaticamente arquivamento.
5. MS exige prova pré-constituída e requisitos próprios; ação com instrução pode ser necessária. O risco inverso e a continuidade do serviço integram a análise da urgência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
