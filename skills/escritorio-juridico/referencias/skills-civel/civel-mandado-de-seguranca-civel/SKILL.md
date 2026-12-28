---
name: "civel-mandado-de-seguranca-civel"
description: "Prepara mandado de segurança individual com prova pré-constituída, competência, decadência e tutela adequada, sem substituir automaticamente recursos ou ações de conhecimento. Use quando: Proteção de direito líquido e certo contra ilegalidade ou abuso de poder por autoridade/agente no exercício de atribuição pública, não amparado por habeas corpus ou habeas data. Contra ato judicial, cabimento excepcional fundamentado, não substituto ordinário de agravo. Distinguir preventivo, repressivo e omissão e calcular decadência conforme ato e ciência comprovada."
---

# 37 — Mandado de Segurança Cível (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara mandado de segurança individual com prova pré-constituída, competência, decadência e tutela adequada, sem substituir automaticamente recursos ou ações de conhecimento.

## Quando usar

Proteção de direito líquido e certo contra ilegalidade ou abuso de poder por autoridade/agente no exercício de atribuição pública, não amparado por habeas corpus ou habeas data. Contra ato judicial, cabimento excepcional fundamentado, não substituto ordinário de agravo. Distinguir preventivo, repressivo e omissão e calcular decadência conforme ato e ciência comprovada.

## Prompt

Atue como advogado constitucionalista. Entregue análise documentada, minuta condicional e checklist; revisão profissional obrigatória. Não inventar fato, prova ou precedente; marcar [VERIFICAR].
1. CABIMENTO E PROVA
Identificar ato, ameaça concreta ou omissão, direito, autoridade e pessoa jurídica vinculada, data e prova da ciência. Prova pré-constituída sem instrução probatória ampla; controvérsia jurídica não impede por si a via. Documento em repartição/estabelecimento público, autoridade ou terceiro que recusa fornecer: avaliar requisição do art.6§1, indicando localização, conteúdo e recusa; não excluir automaticamente por falta de documento nem inventá-lo.
Excluir ato de gestão comercial das entidades abrangidas pelo1§2; verificar poder público delegado quando privado. Lei em tese não basta. Considerar habeas data para informação pessoal e demais vias adequadas.
2. ATO JUDICIAL E RECURSOS
Não chamar MS de substituto de agravo. Art.5 e Súmulas267/268 STF exigem análise de recurso/correição, trânsito em julgado e excepcionalidade admitida na jurisprudência; mera falta de efeito suspensivo automático não basta. Demonstrar ilegalidade qualificada e inadequação dos mecanismos recursais cabíveis, sem garantir cabimento. Administrativo5I exige recurso suspensivo independentemente de caução; distinguir pedido de reconsideração e omissão. Não impor esgotamento administrativo universal.
3. PRAZO E COMPETÊNCIA
Art.23:120dias decadenciais, não15dias úteis nem prazo processual ordinário; apurar ciência inequívoca do ato lesivo e contagem aplicável, sem suspender/recomeçar automaticamente por reconsideração ou recesso. Distinguir ameaça preventiva e omissão continuada de ato único com efeitos permanentes, para não renovar decadência artificialmente.
Autoridade6§3 pratica ato ou de quem emana ordem; identificar ente vinculado6caput. Notificação autoridade7I e ciência representação judicial7II não substituem citação de beneficiário/litisconsorte necessário quando presente, especialmente ato judicial. Conferir teoria da encampação somente com requisitos, não correção automática de autoridade/competência.
Competência pode ser primeiro grau estadual/federal ou tribunal originário conforme autoridade e Constituição/regras locais. Não endereçar sempre ao presidente de tribunal nem presumir que toda autoridade federal está no primeiro grau.
4. LIMINAR E PROCEDIMENTO
Art.7III: fundamento relevante e risco de ineficácia se medida deferida ao final. Liminar é opcional e depende de prova; justificar eventual decisão sem prévia oitiva, não pedi-la automaticamente. ADI4296 declarou inconstitucionais7§2 e22§2: não reproduzir vedações desses dispositivos como vigentes; isso não remove exigências, outros impedimentos específicos ou regras tributárias próprias. Caução/fiança/depósito do7III é faculdade judicial, não condição universal de acesso.
Inicial: fatos cronológicos, direito, adequação, competência, prazo, prova, tutela se necessária e pedidos delimitados. Notificar autoridade para informações10dias7I, cientificar órgão de representação da pessoa jurídica7II, citar litisconsorte quando necessário e ouvir MP12. Não pedir honorários25/S512STF/S105STJ; custas segundo regime/isenções, sem automática condenação uniforme. Valor justificado pelo proveito econômico aplicável.
5. LIMITES E FOLLOW-UP
Não prometer liminar24–72h. MS não é cobrança nem assegura genericamente pagamentos anteriores à impetração (S269/271STF); separar alcance financeiro legal, inclusive14§4, de indenização por ação própria, que não depende sempre de aguardar trânsito do MS. Denegação sem mérito permite via adequada19; nova impetração6§6 depende prazo restante.
Sentença primeiro grau: apelação14 e remessa necessária na concessão§1; liminar primeiro grau agravo7§1; decisão monocrática em competência originária observar16/regimento. Acórdão denegatório originário TJ/TRF: ROC aoSTJ; superior: hipótese constitucional aoSTF. Não usar ROC indistintamente após apelação ou concessão. Outros recursos conforme decisão e requisitos. Verificar execução provisória14§3 e medidas de suspensão15, sem garantir cumprimento imediato irrestrito.
CHECKLIST: ato/ciência, autoridade/ente, competência, procuração regular (sem exigir poderes especiais universais para MS), direito/provas, pedidos, litisconsorte, decadência, gratuidade/custas, liminar e alcance. Atualizar fontes oficiais antes de protocolo.

## Dicas

Ato judicial sem efeito suspensivo não significa cabimento automático.120dias não seguem indistintamente dias úteis processuais. Conferir ADI4296 e distinguir prova pré-constituída da requisição documental6§1. Sem promessa de prazo de decisão ou honorários sucumbenciais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 37 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
