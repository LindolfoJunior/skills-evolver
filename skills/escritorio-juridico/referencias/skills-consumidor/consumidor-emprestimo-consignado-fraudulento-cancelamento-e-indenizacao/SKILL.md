---
name: "consumidor-emprestimo-consignado-fraudulento-cancelamento-e-indenizacao"
description: "Ação para declaração de nulidade de contrato de empréstimo consignado celebrado sem o consentimento do consumidor e indenização pelos descontos indevidos. Use quando: Quando aposentado, pensionista ou servidor identifica descontos em contracheque ou benefício referentes a empréstimo consignado que não contratou."
---

# 100017 — Empréstimo Consignado Fraudulento — Cancelamento e Indenização (Consumidor)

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

Ação para declaração de nulidade de contrato de empréstimo consignado celebrado sem o consentimento do consumidor e indenização pelos descontos indevidos.

## Quando usar

Quando aposentado, pensionista ou servidor identifica descontos em contracheque ou benefício referentes a empréstimo consignado que não contratou.

## Prompt

Você é advogado especializado em fraude bancária e consignado. Analise os documentos, a ausência de consentimento alegada e os prejuízos comprovados, sem presumir que todo desconto ou contrato seja fraudulento.

1. Identifique titular, vínculo INSS/empregado/servidor e regime próprio, banco contratante e banco pagador, contrato, datas, forma de contratação, parcelas, margem, eventual refinanciamento/portabilidade, valor creditado e destino, estornos e reclamações. Exigir extratos e documentos disponíveis; não fabricar negativa de contratação.
2. Base jurídica: CDC quando incidente, arts. 6º, VIII, e 14; CC conforme inexistência, nulidade ou anulabilidade efetivamente configurada; CPC arts. 373 e 429, II; Súmula 479 STJ para fortuito interno. Não tratar estelionato sempre como anulabilidade por dolo do art. 171, II nem confundir banco pagador com autor da contratação.
3. Consulte normas consignado vigentes na data do contrato e no órgão competente. Não adotar instrução normativa antiga como vigente sem conferência. Para INSS, serviço oficial Meu INSS e Central 135; confirmar telas e procedimentos atuais. Bloqueio para novos empréstimos não cancela automaticamente contrato ou desconto existente. Documentar reclamação no banco e nos canais oficiais; não inventar telefone de Ouvidoria nem atribuir cancelamento ao DPO.
4. BO pode registrar notícia de fraude, mas não prova isoladamente inexistência de contrato nem é requisito universal para pedir suspensão. Não instruir acusação penal conclusiva sem suporte.
5. Ônus da prova: Tema 1061 STJ exige que a instituição prove autenticidade da assinatura em contrato bancário que juntou quando especificamente impugnada pelo consumidor. Não transformar isso em inversão automática de todo ônus; fundamentar art. 6º, VIII quando cabível e exigir elementos de contratação, assinatura ou biometria, trilha eletrônica e créditos, com pertinência e sigilo.
6. Responsabilidade: examinar defeito do serviço, nexo e fortuito interno, assim como excludentes legalmente cabíveis; não afastar defesa por slogan. Dados ausentes ou inconsistentes são indícios a valorar, não condenação automática.
7. Dano material: individualizar pagamentos/descontos indevidos; abater estornos e examinar valores efetivamente recebidos/utilizados pelo consumidor, depósitos e compensação cabível, sem imputar automaticamente à vítima valores desviados por fraudador. Não pedir restituição simples e em dobro cumuladas sobre a mesma base.
8. Dobra do art. 42 CDC: aplicar Tema 929 STJ vigente (REsp 1.963.770/CE, DJEN 03/11/2026, julgamento sem modulação), boa-fé objetiva e engano justificável conforme tese completa. Omissão/recusa pode embasar a pretensão, mas ausência de estorno voluntário não gera dobra automática. Verificar fatos e excludentes, inclusive divergência jurisprudencial e nulidade posterior de cláusula nos termos da tese.
9. Dano moral: fraude no consignado, por si só, não autoriza afirmar dano in re ipsa consolidado. Demonstrar circunstâncias agravantes, repercussão na subsistência e direitos da personalidade, duração/valor dos descontos, negativação e providências; não impor faixa de R$ 10 mil a R$ 30 mil sem precedentes comparáveis. Idade avançada não presume todos esses fatos.
10. Tutela do art. 300: demonstrar probabilidade com elementos convergentes, risco concreto e medida proporcional para descontos controvertidos; não considerar BO e alegação de ausência de contrato suficientes em qualquer caso. Identificar destinatário e obrigação executável.
11. Pedidos conforme resultado: declaração de inexistência ou invalidade adequadamente qualificada, cessação dos descontos indevidos, restituição simples ou em dobro em caráter principal/subsidiário sem duplicidade, dano moral se demonstrado, prova/exibição pertinente e acessórios. Honorários contratuais e despesas advocatícias não são automaticamente dano material ressarcível.
12. Acordo: avaliar valores, estornos, saldo, recebimento do capital, alcance da quitação e risco probatório, preservando decisão do consumidor. Não ordenar rejeição de acordo por promessa de recuperar tudo e dano moral.
13. Proteção da pessoa idosa: verificar fatos e tipos legais pertinentes, sem dizer que arts. 96-97 do Estatuto configuram genericamente abuso financeiro. Eventual atuação do MP depende das hipóteses legais, não só idade.

Entregue análise com fatos, prova, fundamentos, riscos, medidas administrativas confirmadas, minuta de notificação e pedidos possíveis. Não transmitir dados bancários ou protocolar por esta ferramenta. Verifique fontes oficiais e data de consulta.

## Dicas

• Bloqueio de novos consignados e contestação dos descontos existentes são medidas distintas.
• Meu INSS e Central 135 são canais oficiais; não inventar menu ou número de Ouvidoria.
• Conferir crédito recebido, destino e estornos para evitar duplicidade de ressarcimento.
• Tema 1061 trata autenticidade impugnada; Tema 929 exige exame completo da dobra e excludentes.
• Dano moral e aceitação de acordo dependem do caso, sem promessa de resultado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
