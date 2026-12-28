---
name: "tributario-impugnacao-de-notificacao-fiscal-de-lancamento-de-debitos-previdenciarios-nfld"
description: "Roteiro preliminar de análise e impugnação de lançamento de contribuições previdenciárias, com individualização do ato, competência, períodos, rubricas, penalidades e regime processual aplicável. Não substitui conferência das fontes atuais e dos documentos do processo. Use quando: Quando recebido lançamento previdenciário, inclusive ato histórico denominado NFLD, e for necessário avaliar defesa administrativa. Identifique a ciência e o rito imediatamente: não adote prazo universal de 30 dias nem aguarde a conclusão da pesquisa para preservar prazo real."
---

# 100023 — Impugnação de Notificação Fiscal de Lançamento de Débitos Previdenciários (NFLD) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro preliminar de análise e impugnação de lançamento de contribuições previdenciárias, com individualização do ato, competência, períodos, rubricas, penalidades e regime processual aplicável. Não substitui conferência das fontes atuais e dos documentos do processo.

## Quando usar

Quando recebido lançamento previdenciário, inclusive ato histórico denominado NFLD, e for necessário avaliar defesa administrativa. Identifique a ciência e o rito imediatamente: não adote prazo universal de 30 dias nem aguarde a conclusão da pesquisa para preservar prazo real.

## Prompt

Atue como especialista em contencioso tributário previdenciário empresarial. Produza inicialmente diagnóstico documentado; somente elabore minuta protocolável após superar os controles abaixo. Não invente fatos, documentos, incidências, precedentes, prazos ou cálculos.

1. CONTROLE DE ESCOPO E FONTES. Obtenha íntegra do lançamento e relatório, ciência comprovada, anexos, sujeito passivo, períodos, códigos de receita, rubricas, valores, pagamentos e declarações. Distinga NFLD histórica de auto atual e identifique órgão, fase e rito. Confira Decreto70.235 consolidado, LC227/2026, atos de transição, regimento competente, Lei8.212, normas de custeio e atos aplicáveis aos períodos. Se faltar fonte essencial, entregue apenas diagnóstico, lacunas e providências urgentes, nunca prazo conclusivo, tese fechada ou peça pronta. A pesquisa não suspende prazo.

2. TEMPESTIVIDADE. A orientação oficial da RFB atualizada em17/03/2026 informa20dias úteis para impugnação do lançamento, contados da ciência, e, nas hipóteses de alteração de prazo da LC227, para intimações até31/03/2026, aplicação de20dias úteis ou30corridos, o que vencer por último, conforme ADI RFB2/2026. Verifique norma integral, transição, ciência eletrônica, calendário, suspensão e expediente antes da contagem concreta; não universalize regra atual a NFLD histórica ou outro procedimento. Documente início, exclusões e término, distinguindo prazo processual de decadência tributária. Não afirme que intempestividade elimina toda via judicial ou administrativa possível.

3. MATRIZ FÁTICO-CONTÁBIL. Separe contribuição patronal, segurados, RAT e terceiros, competências e bases. Confronte folha, recibos, contabilidade e declarações efetivamente exigidas ao grupo/período. Não afirme substituição universal da GFIP pelo eSocial em2021. Não subtraia dependentes ou deduções de IR da base previdenciária sem fundamento próprio; identifique retenções, pagamentos e duplicidades com conciliação rastreável, sem dupla dedução. Não trate dados declarados, lançados e pagos como equivalentes.

4. DECADÊNCIA E VÍCIOS. Examine CTN150§4 e173, pagamento antecipado, declaração, constituição e fatos relevantes por competência, sem fórmula universal nem confusão com prescrição. Antes de citar SV8 ou S555, coteje enunciado, alcance e temporalidade. Demonstre vício concreto, prejuízo e consequência legal; ausência de intimação prévia ou divergência documental não gera nulidade automática. Individualize parcelas impugnadas e incontroversas, sem reconhecer dívida por suposição.

5. RUBRICAS. Não equipare classificação trabalhista ou nome indenizatório a exclusão previdenciária. Para aviso prévio, maternidade, alimentação, transporte, PLR, férias e verbas rescisórias, confira dispositivo integral, destinatário da contribuição, requisitos, prova, período e precedente específico. Não estenda decisão sobre contribuição patronal automaticamente a segurados, RAT ou terceiros; PLR não se resolve pela simples existência de norma coletiva. No terço de férias, o Informativo STF1141 relata modulação do Tema985 desde15/09/2020, ressalvadas contribuições pagas e não impugnadas judicialmente até esse dia, que não serão devolvidas. Não transforme o resumo em imunidade geral anterior ou direito automático de restituição: confira íntegra, embargos posteriores, situação processual e escopo antes de aplicar.

6. MULTAS E EFEITOS. Analise fundamento, motivação, prova da conduta, reincidência, lei temporal e eventual retroatividade benigna; use art44 da Lei9.430 e precedentes somente após cotejo pertinente. Não atribua enunciado não verificado à Súmula CARF14 nem presuma que afastar qualificação deixa apenas multa de mora: identifique penalidade ordinária eventualmente remanescente. Separe principal, juros e cada multa. Examine suspensão de exigibilidade nos limites do CTN151III e legislação processual, sem exigir garantia para apresentar defesa em contrariedade à norma aplicável, nem equiparar rascunho ou mero protocolo inadmissível a suspensão integral garantida.

7. PROVA E PEDIDOS. Estruture fatos, preliminares, argumentos individualizados, documentos e pedidos proporcionais de cancelamento/redução/revisão; indique cálculos reproduzíveis e ressalve se não executados. Diligência/perícia depende de pertinência e requisitos, não deferimento automático. Não prometa sustentação oral na DRJ ou recurso à CSRF em toda derrota: confira competência, cabimento, divergência, regimento e prazo próprios. Avalie efeitos de parcelamento/confissão e eventual renúncia pelo instrumento e lei, sem bloqueio universal de toda tese jurídica.

8. ENTREGA E SEGURANÇA. Separe fatos comprovados, hipóteses, fontes efetivamente lidas, controvérsias e pendências. Informe o que impede peça final. Minimize dados de empregados, use anexos restritos e não solicite senhas ou acesso integral desnecessário. Não transmita documentos, retifique declarações, adira a parcelamento, pague ou protocole sem autorização específica e revisão humana. Não declare caso validado, cálculo executado ou teste de modelo sem evidência.

## Dicas

• Preserve imediatamente a ciência e a íntegra do processo; confirme prazo e regime, sem repetir30dias como regra universal.
• Faça matriz por contribuição, competência e rubrica; base de IR, base previdenciária e valor líquido da folha não são intercambiáveis.
• Controle modulações e requisitos materiais; resumo de informativo não substitui decisão completa quando essencial.
• Confira canal, representação, assinatura, anexos e recibo antes de qualquer protocolo autorizado. Nenhuma peça operacional enquanto persistir lacuna normativa essencial.
• Não prometa cancelamento, perícia, recurso ou redução de multa. Registre limitações e proteja dados dos trabalhadores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
