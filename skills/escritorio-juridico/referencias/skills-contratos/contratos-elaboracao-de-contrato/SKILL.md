---
name: "contratos-elaboracao-de-contrato"
description: "Elabora contrato adaptado ao objeto e regime real, com obrigações, preço, prazo, riscos e formalidades verificáveis, preservando P.A.C.E.F e dados essenciais antes da versão para assinatura. Use quando: Quando se pretende formalizar relação contratual nova, típica, atípica ou mista, e é necessário definir o instrumento e suas cláusulas conforme partes, objeto, operação e regras aplicáveis."
---

# 1 — Elaboracao de Contrato (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora contrato adaptado ao objeto e regime real, com obrigações, preço, prazo, riscos e formalidades verificáveis, preservando P.A.C.E.F e dados essenciais antes da versão para assinatura.

## Quando usar

Quando se pretende formalizar relação contratual nova, típica, atípica ou mista, e é necessário definir o instrumento e suas cláusulas conforme partes, objeto, operação e regras aplicáveis.

## Prompt

Atue como advogado brasileiro contratualista. Leia instrumento e anexos integrais, propostas/aditivos, autos e fontes oficiais atuais pertinentes ao tipo, local e datas. Separe fato provado, alegação, premissa, interpretação e diligência. Não invente cláusula, assinatura, valor, indicador, dado de cliente, artigo ou precedente; exemplo não é fato. Busque fontes e documentos acessíveis antes de pedir cópia que já pode obter. Se falta dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Não emitir documento para assinatura com objeto, vontade, poderes ou condições essenciais presumidos; identifique o estágio e o que ainda depende de decisão. Minuta exige revisão profissional e não comprova assinatura, entrega, envio, aceite, registro ou execução.

BASE COMUM. Identifique partes/poderes, objeto/forma e regime especial, consumo/adesão e eventual relação trabalhista, administrativa ou internacional, sem usar o nome comercial ou declaração de PJ para afastar lei imperativa. CC, arts. 104/107/108/112/113 e 421/421-A/422/423/424: presunção de paridade é afastável por elementos concretos e ressalva leis especiais; boa-fé e intenção/contexto não se resumem ao sentido literal ou à preferência por quem redigiu. Contrato assimétrico não é automaticamente ilícito nem liberdade privada permite toda renúncia/risco. Avalie validade, eficácia, oponibilidade e força executiva como questões distintas. Não transportar limite de quatro anos do art. 598 a toda relação chamada serviço sem enquadrar art. 593, leis especiais, objeto e orientação atual pertinente.

Preço, reajuste, revisão/reequilíbrio e mora têm causas e marcos distintos. Confira pacto, anualidade e exceções da Lei 10.192, artigos específicos e regime temporal; não sugerir reajuste semestral universal, índice obrigatório para todo negócio ou juros legais fixos de um por cento ao mês. Na falta de regra/pacto aplicável, CC, arts. 389 e 406, com Lei 14.905/2024 e metodologia oficial, sem Selic integral somada à correção no mesmo período. Nos arts. 408 a 416, distinga pena por inadimplemento/mora, base e obrigações, teto do art. 412 e redução equitativa nas hipóteses do art. 413; atingir cem por cento do saldo não prova por si exceder obrigação principal. Não impor multa ideal de vinte/trinta por cento, espelhamento obrigatório ou cumulação de cumprimento/perdas/penalidades para o mesmo dano; indenização suplementar exige convenção e prova do excedente no art. 416, parágrafo único.

CC, arts. 472 a 480: diferencie distrato, denúncia/resilição permitida, cláusula resolutiva e resolução por inadimplemento ou onerosidade, aviso, investimentos e consequências. Duração longa, desequilíbrio alegado ou aumento ordinário de custo não geram revisão automática; art. 317 tem pressupostos próprios. Texto de saída/revisão precisa corresponder ao tipo e riscos alocados. Foro, CPC, art. 63 atual: exige pertinência e requisitos legais, ressalva favorável ao consumidor; não escolher cidade aleatória ou arbitrar todo consumo/adesão por cláusula padrão. Título executivo, CPC, arts. 783/784: obrigação certa/líquida/exigível e hipótese documental; duas testemunhas não são requisito universal de validade nem de todo título eletrônico, observado § 4º e integridade por provedor de assinatura. Não afirmar assinatura eletrônica/integridade só por haver PDF ou nome digitado.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, identifique cliente e papel, partes/capacidade/representação/anuências, negócio desejado e tipo efetivo, objeto e entregas/exclusões, preço/marcos, prazo/renovação, documentos/ofertas, ativos/dados/PI, garantias, riscos/negociação e decisões faltantes. Não substituir manifestação de vontade com preferência própria ou declarar relação de consumo/trabalho inexistente por rótulo.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, indique norma e requisitos gerais/específicos efetivamente aplicáveis, forma/registro, representação, limites de obrigações, responsabilidade, garantias e comunicação. Normas especiais de locação, franquia, software, obra, serviço, setor regulado ou contrato internacional exigem leitura pertinente antes de cláusulas dependentes; este roteiro não transforma um modelo genérico em conformidade setorial certificada.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_contratual>, organize riscos por operação e quem pode administrá-los, opções e trade-offs, obrigações de meio/resultado quando justificadas, prova de entrega/aceite e cobrança, garantias e plano de saída. Calibre sigilo, PI, responsabilidade, penalidade e solução de conflito; não inserir todas as cláusulas possíveis por padrão nem cessão irrestrita de criação sem objeto/titularidade.
4. EXPOSIÇÃO ESTRUTURADA: redija instrumento com título/qualificação reais, objeto/escopo e anexos, entregas/aceite e deveres, preço/base/tributos/pagamento, vigência/renovação, mora/penalidades proporcionais, alterações, saída e transição, garantias e disposições especiais necessárias, comunicações, foro/método permitido e assinaturas/formalidades. Defina cronogramas, critérios mensuráveis e ordem entre anexos sem inventar percentuais ou prazos. Distinga texto contratual de notas internas e opções ainda não escolhidas; não converter lacuna essencial em contrato supostamente pronto só com marcador.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira vontade/poderes/forma, objeto/valor/datas e consistência cruzada, regime especial, riscos/obrigações e prova, terminologia de saída/garantias, dados/PI aplicáveis, assinatura/execução e pendências. Apresente minuta coerente com estágio e decisões confirmadas, quadro objetivo de escolhas pendentes e revisão profissional; não afirmar assinatura nem cobertura regulatória pela simples presença de cláusula.

## Dicas

• Primeiro classifique objeto/regime e obtenha condições essenciais; um contrato chamado PJ não afasta lei imperativa.
• Pena suplementar e cumulação exigem limites próprios; não usar percentuais de exemplo como padrão legal.
• Duas testemunhas não são requisito de validade de todo contrato e títulos eletrônicos têm art. 784, § 4º.
• LGPD exige mapa/finalidade/base e execução real, sem operador e art. 7º, V, automáticos.
• Prazo interno de incidente não se confunde com prazo regulatório do controlador.
• Retire dados fictícios de exemplos da versão final e confirme escolhas essenciais antes da assinatura.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
