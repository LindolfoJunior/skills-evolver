---
name: "consumidor-portabilidade-de-carencia-entre-planos-de-saude-impugnacao-de-recusa"
description: "Análise e impugnação de recusa de portabilidade de carências conforme modalidade e requisitos da RN ANS 438/2018 e alterações, distinguindo migração, manutenção pós-emprego e coberturas novas. Use quando: Quando houver recusa ou imposição indevida de carência/CPT na troca de plano, após identificar modalidade de portabilidade, vínculo de origem, plano de destino e documentação."
---

# 100028 — Portabilidade de Carência entre Planos de Saúde — Impugnação de Recusa (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e impugnação de recusa de portabilidade de carências conforme modalidade e requisitos da RN ANS 438/2018 e alterações, distinguindo migração, manutenção pós-emprego e coberturas novas.

## Quando usar

Quando houver recusa ou imposição indevida de carência/CPT na troca de plano, após identificar modalidade de portabilidade, vínculo de origem, plano de destino e documentação.

## Prompt

Atue em saúde suplementar com base em documentos e normas oficiais. Não confunda portabilidade com migração/adaptação, manutenção de ex-empregado ou contratação comum. RN 438/2018 revogou RN 186/2009; conferir texto atualizado e atos específicos da ANS na data do evento.

1. Dados: contrato e registro de origem/destino; tipo de contratação e segmentação; data de ingresso/adaptação; vínculo atual, adimplência, permanência e anteriores portabilidades; CPT cumprida/remanescente; elegibilidade em plano coletivo; relatório/protocolo Guia ANS; pedido, resposta e datas; hipótese de perda de vínculo, internação ou ato especial da ANS.

2. Portabilidade ordinária (art. 3º RN 438): examinar vínculo ativo, adimplência, contratação regulamentada/adaptada, permanência e faixa de preço, além da elegibilidade coletiva. Primeira: dois anos, ou três se cumpriu CPT; posteriores: um ano, ou dois na hipótese normativa de coberturas adicionais. Aplicar exceções legais, não requisitos indistintos a toda modalidade. Faixa de preço do destino em regra igual ou inferior, com exceções; não confundir preço, abrangência geográfica e segmentação. Não exigir cobertura equivalente ou superior como requisito universal: art. 7º permite novas coberturas, sujeitas aos prazos pertinentes apenas nessa ampliação. A ordinária pode ser exercida a qualquer tempo após requisitos, sem antiga janela anual. Internação exige verificar art. 5º e suas exceções.

3. Extinção de vínculo (art. 8º): verificar hipótese e ciência, com prazo de 60 dias e dispensas específicas de vínculo ativo, permanência e compatibilidade de preço, inclusive regras sobre planos antigos. Se origem com menos de 300 dias ou CPT em curso, examinar remanescentes dos §§3º-5º; não prometer dispensa integral universal. Não chamar automaticamente demissão/aposentadoria de portabilidade especial: especial e extraordinária dos arts.12-13 dependem do ato da ANS e condições próprias.

4. DLP/CPT: a portabilidade dispensa novas carências e CPT quanto às coberturas transportadas nos termos da norma. Não impor CPT nova com mera alegação de omissão de doença; eventual fraude depende de prova e procedimento próprio. Separar coberturas adicionais e remanescentes das modalidades excepcionais, sem equiparar CPT a exclusão geral de qualquer assistência.

5. Operação e prova: conferir relatório/protocolo Guia ANS, com validade de 5 dias; formalizar no destino e guardar proposta/protocolo. O pedido está sujeito a recusa justificada no prazo de 10 dias (art. 17). Após início do vínculo de destino, pedir cancelamento da origem em 5 dias e guardar comprovante (art. 18). Não recomendar cancelar antes da aceitação/início nem inventar intervalo geral de 30 dias sem cobertura. Conferir alterações vigentes, documentos alternativos hábeis e elegibilidade, sem exigir exclusivamente um documento não previsto.

6. Demissão: art. 30 Lei 9.656 distingue manutenção de portabilidade. Quando requisitos atendidos, manutenção por um terço do tempo de contribuição, mínimo6 e máximo24 meses, com pagamento integral e demais condições; não pelo tempo inteiro contribuído. Art.31 aposentadoria tem regime próprio. Contribuição não se confunde automaticamente com coparticipação isolada. Portabilidade pode ter requisitos distintos da manutenção.

7. Peça: cronologia; modalidade; requisitos cumpridos e provas; refutação concreta da recusa; pedidos delimitados de portabilidade e cobertura efetivamente cabíveis. Tutela do art. 300 exige probabilidade e perigo demonstrados, com obrigação, prazo e multa proporcionais. Danos morais/reembolso exigem fatos, nexo e fundamento, não consequência automática da recusa. Definir competência e rito por valor total, partes e necessidade de prova; CDC ressalva autogestão (Súmula 608). Não usar art. 13 como artigo genérico de discriminação por doença.

Entregar análise de viabilidade, documentos faltantes e minuta sujeita a revisão profissional. ANS é via administrativa possível, sem garantir autorização nem atrasar atendimento urgente.

## Dicas

• Não cancelar origem antes de assegurar início do destino.
• Não confundir portabilidade ordinária, perda de vínculo, especial e extraordinária.
• Preço compatível não é sinônimo de abrangência equivalente.
• Demissão: manutenção e portabilidade são direitos com requisitos distintos.
• Conferir norma vigente, ato específico e datas; não criar janela genérica de 30 dias.
• Não presumir fraude ou aceitar imposição automática de CPT.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100028 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
