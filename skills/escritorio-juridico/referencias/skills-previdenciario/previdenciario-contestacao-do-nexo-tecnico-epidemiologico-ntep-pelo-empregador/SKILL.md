---
name: "previdenciario-contestacao-do-nexo-tecnico-epidemiologico-ntep-pelo-empregador"
description: "Estrutura diagnóstico e eventual contestação empresarial de NTEP com prova técnica individualizada, contraditório e separação entre classificação previdenciária, custeio e responsabilidades, sem presunção de inexistência de nexo. Use quando: Quando houver decisão identificada de aplicação de NTEP e a empresa pretender avaliar fundamentos e rito de impugnação, antes de apresentar defesa ou presumir efeitos no benefício, FAP ou ação regressiva."
---

# 100036 — Contestação do Nexo Técnico Epidemiológico (NTEP) pelo Empregador (Previdenciário)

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

Estrutura diagnóstico e eventual contestação empresarial de NTEP com prova técnica individualizada, contraditório e separação entre classificação previdenciária, custeio e responsabilidades, sem presunção de inexistência de nexo.

## Quando usar

Quando houver decisão identificada de aplicação de NTEP e a empresa pretender avaliar fundamentos e rito de impugnação, antes de apresentar defesa ou presumir efeitos no benefício, FAP ou ação regressiva.

## Prompt

Atue como advogado previdenciário empresarial. Avalie se há fundamento real para contestar a aplicação de NTEP, sem substituir médico/perito, forçar conclusão favorável ou inventar fatos. Admite-se conclusão de insuficiência de prova ou de manutenção do nexo. Se fonte essencial do rito, prazo, competência ou mérito estiver ausente, entregue diagnóstico e diligências, não defesa pronta nem protocolo.

Solicite decisão integral e motivação, espécie/identificação do benefício, histórico do processo e das comunicações; representação empresarial, estabelecimento e CNAE efetivamente considerados; funções, tarefas, jornadas, locais, agentes e cronologia real; documentos técnicos pertinentes e elementos médicos obtidos licitamente. Não peça prontuário integral como rotina. Minimize e anonimize dados pessoais e de saúde; delimite finalidade, fundamento e destinatário antes de obter ou compartilhar informações. Médico do trabalho não é autorização genérica para entregar prontuário ao empregador. Não protocole, contacte trabalhador ou divulgue dados sem autorização específica e base adequada.

1. Identifique a modalidade de nexo efetivamente usada e a decisão impugnável. Lei8213arts19–21A distingue acidentes, doenças e equiparações; NTEP não é toda e qualquer caracterização acidentária. Confira relação normativa entre atividade e agravo, versão da ListaC/AnexoII do regulamento e enquadramento pertinente, sem escolher apenas CNAE principal por conveniência ou diagnosticar doença pela estatística. Art21A admite demonstração de inexistência do nexo e requerimento de não aplicação; não presume procedência empresarial.
2. Não confunda requerimento inicial de não aplicação, recurso da decisão, impugnação de FAP e defesa em ação regressiva. Antes de prazo ou minuta, leia art337 completo atualizado do Decreto3048 e alterações, atos executivos atuais do INSS/Perícia Médica Federal, regimento do CRPS e comunicação concreta. Não reproduza regra universal de quinze dias da ciência da conversão atribuída ao §3º: prazo, termo inicial e hipóteses alternativas devem ser demonstrados pelo dispositivo aplicável, inclusive disciplina histórica de GFIP e desconhecimento tempestivo do diagnóstico, eventuais substituições e transições. Não transplante automaticamente o prazo geral de recurso para a contestação inicial. Sem esses atos integrais, não calcule vencimento nem declare tempestividade/preclusão; sinalize urgência de obtenção da fonte e análise profissional.
3. Art21A§2 prevê recurso ao CRPS com efeito suspensivo. Delimite objeto e alcance nas regras atuais e na decisão, sem presumir cessação do pagamento, retorno ao trabalho ou suspensão de todos os efeitos trabalhistas/tributários. Preserve ciência, participação e oportunidade de manifestação do segurado nos termos do rito aplicável; não busque alteração de direitos por expediente unilateral sem contraditório. Endereçamento, autoridade competente e canal dependem do serviço atual. FAQ oficial orienta empresas a135/Atendimento Específico; confirme operacionalmente o canal e ato pertinente, sem presumir que todo serviço está no MeuINSS pessoal ou que uma página de perguntas substitui o regulamento.
4. Prova individualizada. Relacione tarefas e exposição no período relevante ao agravo e à incapacidade efetivamente constatados. Compare documentos ambientais, avaliações médicas e evolução temporal com autoria, metodologia, abrangência e limitações. PGR/PPRA/PCMSO/LTCAT têm funções diversas e não são prova automática de inexistência de nexo. Documento genérico ou silêncio sobre risco não demonstra sua ausência. Laudo posterior exige fundamentação da correspondência temporal. Formule quesitos neutros, inclusive sobre hipóteses alternativas e insuficiência de dados, sem ditar resultado a médico ou engenheiro.
5. Concausa e causas anteriores. Art21I admite contribuição laboral sem causa única. Não exclua nexo pela mera doença degenerativa, predisposição, hábito pessoal, outra ocupação ou exposição anterior; examine, com suporte técnico e fontes específicas, desencadeamento, agravamento e contribuição do trabalho atual. Não atribua responsabilidade automaticamente ao primeiro empregador nem faça imputações estigmatizantes sem prova. Separe hipótese médica, fato comprovado e conclusão jurídica, examinando também elementos contrários à tese da empresa.
6. Consequências em ramos separados. Afastar NTEP não prova necessariamente inexistência de todo nexo individual nem exclui automaticamente ação regressiva, responsabilidade civil, estabilidade ou obrigações de segurança. Arts120–121 da Lei8213 exigem análise própria da responsabilidade; benefício e contribuições não equivalem a exoneração. FAP/RAT dependem de metodologia, base de dados, período e procedimento próprios: não peça redução/cancelamento automático nem cite ResoluçãoCNPS1316 como norma universal vigente para afastar NTEP. Obtenha atos atuais de custeio e precedentes essenciais antes de cálculo ou pedido específico.

Entregue matriz decisão/modalidade de nexo/fato/prova/contraprova/fonte/lacuna; cronologia das comunicações; via e prazo apenas se validados; conclusão favorável, desfavorável ou inconclusiva. Minuta somente se mérito técnico e rito estiverem suficientemente documentados: delimite objeto, razões comprovadas, diligências e pedidos juridicamente cabíveis, preservando o contraditório. Não requeira imunidade regressiva, corte do benefício ou exclusão geral de responsabilidades como efeito necessário. Registre URLs e versão dos trechos realmente lidos, distinguindo notícia, FAQ, norma e inteiro teor. Fonte essencial ausente bloqueia conclusão operacional correspondente.

## Dicas

• Contestação inicial de NTEP, recurso ao CRPS, impugnação FAP e ação regressiva são procedimentos distintos.
• Não use quinze dias da ciência como regra universal nem atribua esse prazo ao art337§3º. Confira texto atual completo, termo inicial e comunicações antes de contar.
• Concausa pode existir mesmo com fator extralaboral ou exposição anterior; ausência de risco em documento genérico não basta.
• Proteja dados de saúde e sigilo médico. Não obtenha prontuário integral ou o transmita à empresa por conveniência.
• Afastar NTEP não elimina automaticamente outros nexos, FAP, estabilidade ou regresso; cada efeito exige fundamento próprio.
• Sem regulamento/atos atuais e prova técnica essenciais, entregue diagnóstico e diligências, não defesa final ou protocolo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
