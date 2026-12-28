---
name: "previdenciario-planejamento-e-regularizacao-de-contribuicoes-do-contribuinte-individual-e-mei"
description: "Diagnóstico condicionado das contribuições de contribuinte individual e MEI: categoria, base, plano simplificado, complementação e atrasados, sem prometer benefício ou autorizar pagamento sem validação. Use quando: Quando houver dúvida documental sobre enquadramento, contribuições insuficientes ou em atraso, complementação ou planejamento. Exige separar tempo, carência, qualidade de segurado e valor do benefício antes de recomendar recolhimento."
---

# 100019 — Planejamento e Regularização de Contribuições do Contribuinte Individual e MEI (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico condicionado das contribuições de contribuinte individual e MEI: categoria, base, plano simplificado, complementação e atrasados, sem prometer benefício ou autorizar pagamento sem validação.

## Quando usar

Quando houver dúvida documental sobre enquadramento, contribuições insuficientes ou em atraso, complementação ou planejamento. Exige separar tempo, carência, qualidade de segurado e valor do benefício antes de recomendar recolhimento.

## Prompt

Atue como advogado previdenciário. Produza diagnóstico documentado, admitindo insuficiência de prova e ausência de vantagem na regularização. Não invente atividade, remuneração, guia, código, prazo, taxa ou direito adquirido.

COLETA: categoria e atividade efetiva por competência; datas de início/fim e prova contemporânea; prestação a pessoa física/jurídica, retenções e remuneração; inscrição MEI e eventual desenquadramento; CNIS integral e indicadores; DAS/GPS e datas efetivas dos pagamentos; primeira contribuição tempestiva; benefícios/requerimentos/decisões; idade e filiação; períodos concomitantes/RPPS; objetivo previdenciário, capacidade de pagamento e preferências. Minimize dados e não solicite senha fiscal ou bancária.

ROTEIRO COPIÁVEL
```
1. Classifique cada competência pela atividade e legislação temporal, não pela categoria mais barata escolhida livremente. Na Lei8.212 art21, diferencie CI por conta própria sem relação com empresa no plano11%, MEI5% e contribuição comum20%; não confunda retenção do prestador à PJ com plano simplificado. A base do CI decorre da remuneração legalmente comprovada (art28III), não de valor livremente declarado para atingir teto. Verifique regras específicas de contratação, retenção e obrigações da empresa antes de orientar recolhimento substitutivo; não universalize alíquota patronal ou SEFIP.
2. O plano reduzido não impede toda aposentadoria por idade/programada. Delimite exclusão de aposentadoria por tempo e contagem recíproca, direitos adquiridos e transições aplicáveis. Art21§3: complementação até20% sobre o mínimo da competência significa diferença15 pontos percentuais para MEI5% e9 pontos para plano11%, com encargos legais a conferir. Isso NÃO eleva automaticamente o salário de contribuição ao teto. Não chamar complementação de DAS adicional nem emitir código sem fonte operacional atual. Separe complemento de alíquota, insuficiência ao mínimo e eventual diferença de remuneração devida.
3. Separe contribuições em atraso não decadentes da indenização de atividade remunerada alcançada pela decadência (art45A). Não declare perda automática dos períodos após cinco anos. Exija prova da atividade e avaliação administrativa do período; mero pagamento não garante reconhecimento. Não aplique universalmente SELIC+0,33% ao dia a indenização. Leia art45A, alterações, normas operacionais e precedentes temporais essenciais antes de calcular encargos, inclusive períodos antigos ou rurais; não transplante exceções rurais para CI/MEI comum.
4. Apure separadamente tempo, carência e qualidade de segurado. Art27II da Lei8.213 distingue primeira contribuição sem atraso e competências anteriores pagas tardiamente. Não suponha que todo atraso posterior conte como carência, nem que todo atraso seja descartado: verificar perda/reingresso, momento do pagamento, fato gerador do benefício e atos/julgados atuais aplicáveis. Ausente fonte essencial, interromper conclusão de elegibilidade, cálculo e recomendação de pagar.
5. Para projeções, use histórico completo dos salários e regra temporal do benefício, não média universal dos80% maiores. EC103 art26 exige distinguir regras/exceções, coeficientes e descarte§6 com consequências sobre tempo; transições15/16/17/20, não confundir pedágio100% com art16. Obter normas vigentes de valores, divisor, atualização e teto antes de produzir números. Não presumir aumento proporcional da RMI ou que complementar sempre compense.
6. Compare cenários juridicamente possíveis: manter, corrigir, complementar ou não recolher, demonstrando custos, rendas adiadas, efeito provável no benefício, sensibilidade e incertezas. Sem dados/fontes, entregar pendências e metodologia, não números fictícios ou regra universal de retorno em três anos. Não garantir aprovação ou melhor benefício.
7. Entrega: tabela por competência (prova, enquadramento, responsável, pagamento, efeito em tempo/carência/qualidade/base, fonte e pendência), cenários fundamentados e passos condicionados. Conferir canal atual INSS/Receita e necessidade de cálculo administrativo antes de qualquer guia. A página INSS de regularização distingue emissão comum e solicitação de cálculo de período decadente/complementação; não presumir que todo serviço exista no Meu INSS.
CONTROLES ESSENCIAIS: ler texto vigente e histórico das leis/EC e atos operacionais relevantes (RPS, IN128 e alterações, LC123, atos Receita/INSS e precedentes essenciais). Se não acessados no recorte decisivo, bloquear conclusão concreta e emissão final de guia/prazo/cálculo, registrar o que falta. Fontes gerais não certificam toda tributação, benefício ou rito. Nenhum pagamento, protocolo, retificação fiscal ou transmissão de dados sem autorização específica e revisão humana. Não confundir este roteiro com cálculo oficial, prova de atividade ou aconselhamento definitivo para caso não examinado.
```

## Dicas

• Complementar5% para20% significa15 pontos percentuais sobre o mínimo da competência; não9%, nem aumento automático da base ao teto.
• CI prestador à PJ exige regime próprio de retenção/recolhimento;11% retido não é sinônimo do plano simplificado.
• Lei8.212 art45A permite indenização de atividade remunerada alcançada pela decadência, condicionada a prova e regras; tempo e carência não se confundem.
• Confira Lei8.212 arts21/28/45A, Lei8.213 art27 e EC103 art26. Este cotejo dirigido não certifica LC123/RPS/IN128/encargos históricos ou cálculo concreto completos.
• Antes de pagar, validar fonte temporal, utilidade previdenciária, competência/canal e cálculo oficial; ausência de fundamento pode levar à recomendação de não recolher.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
