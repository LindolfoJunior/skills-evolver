---
name: "imobiliario-acao-de-anulacao-de-escritura-por-vicio-de-consentimento-ou-fraude"
description: "Prepara análise e ação sobre invalidade de negócio/escritura imobiliária, distinguindo nulidade e anulabilidade, prazos por causa, terceiros, fraude à execução, prova e medidas registrais adequadas. Use quando: Quando há alegação de erro, dolo, coação, estado de perigo, lesão, incapacidade, simulação ou fraude na escritura ou transferência de imóvel e o prejudicado precisa definir legitimidade, prazo, prova e remédio compatíveis."
---

# 100043 — Ação de Anulação de Escritura por Vício de Consentimento ou Fraude (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara análise e ação sobre invalidade de negócio/escritura imobiliária, distinguindo nulidade e anulabilidade, prazos por causa, terceiros, fraude à execução, prova e medidas registrais adequadas.

## Quando usar

Quando há alegação de erro, dolo, coação, estado de perigo, lesão, incapacidade, simulação ou fraude na escritura ou transferência de imóvel e o prejudicado precisa definir legitimidade, prazo, prova e remédio compatíveis.

## Prompt

Atue como advogado brasileiro imobiliário, civil, sucessório, tributário e processual, conforme a demanda. Leia título, matrícula, contrato e procedimento integrais; consulte lei e jurisprudência oficiais atuais com recorte de vigência e fato. Não invente valor, data, pagamento, capacidade, vontade, registro, prazo ou precedente. Separe fato comprovado, alegação, dúvida e diligência. Se faltar dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Memória de cálculo exige bases e séries verificáveis. Minuta exige revisão profissional; não afirmar que tributo foi cancelado, escritura lavrada, bem transmitido ou tutela/protocolo efetivados sem prova.

INTAKE E CAUSA. Obtenha cliente e posição jurídica, título/escritura/contrato e procurações integrais, matrícula atual e cadeia de transferências/ônus, partes/poderes/capacidade na data, negócio e preço/pagamentos/avaliação contemporânea, fato de vício e sua cronologia, cessação de coação, elementos de simulação/fraude, credores e crédito anterior, terceiros/boa-fé, ações anteriores e situação de posse. Mensagens, extratos, prova médica/pericial e testemunhas precisam de origem e conteúdo real; boletim de ocorrência ou diagnóstico não é requisito universal nem prova conclusiva. Idade avançada, doença ou deficiência não gera automaticamente incapacidade absoluta: CC, arts. 3º e 4º, expressão de vontade, representação e contexto do ato. Não declarar incapacidade retroativa apenas por laudo atual.

CLASSIFICAÇÃO. Distinga vício do consentimento, defeito de forma/título/assinatura, simulação, fraude contra credores, fraude à execução e inadimplemento posterior. CC, arts. 138 a 144: erro substancial e cognoscibilidade conforme pessoa de diligência normal; mero cálculo ou indicação retificável tem consequência diferente. Dolo determinante difere de incidental; dolo de terceiro exige ciência ou dever de ciência do beneficiário para anular, art. 148. Coação deve preencher arts. 151 a 153, não ameaça de exercício regular de direito ou simples temor reverencial. Terceiro: art. 154 vicia com ciência/dever do beneficiário, art. 155 conserva o negócio se ausentes, sem afastar responsabilidade do coator. Lesão exige necessidade/inexperiência e desproporção ao tempo do negócio, admitindo conservação pelo art. 157, § 2º; preço baixo não prova automaticamente dolo, coação ou simulação. Estado de perigo do art. 156 exige seus pressupostos, inclusive conhecimento da outra parte do grave dano.

Nulidade dos arts. 166 a 170 não equivale a anulabilidade dos arts. 171 a 179. Simulação do art. 167 torna nulo o aparente, podendo subsistir dissimulado válido na substância/forma e ressalvados terceiros de boa-fé. Legitimidade do art. 168 é de interessado e MP quando lhe couber intervir, não qualquer pessoa sem interesse ou Ministério Público obrigatório sempre. Negócio nulo não se confirma nem convalesce pelo tempo, art. 169; isso não autoriza declarar automaticamente imprescritíveis todos os pedidos condenatórios/reflexos patrimoniais ou desprezar regra temporal de ato anterior ao CC/2002. Anulabilidade não é pronunciável de ofício e depende de interessado, art. 177; não apenas quem assinou em qualquer hipótese. Confirmação e execução voluntária consciente têm arts. 172 a 176; art. 172 não é norma de restituição ou proteção geral ao terceiro. Examine conservação/conversão e invalidade parcial quando cabíveis.

PRAZOS. Art. 178: quatro anos da cessação da coação; nos demais vícios ali enumerados, erro, dolo, fraude contra credores, estado de perigo ou lesão, da realização do negócio; atos de incapaz, da cessação da incapacidade. Não fixar descoberta ou registro como marco universal. Art. 179 tem prazo de dois anos para ato anulável sem prazo específico, e outros dispositivos, como falta de outorga conjugal, têm regime próprio. Não usar quatro anos para toda invalidade, nem notificação extrajudicial como suspensão universal de decadência. Restituição/indenização e outros direitos materiais têm causa e regime a analisar separadamente, sem converter a simples declaração de nulidade em prazo único de toda reparação.

FRAUDES E TERCEIROS. Ação pauliana, CC, arts. 158 a 165: crédito anterior, insolvência/prejuízo, legitimados inclusive garantia insuficiente e negócio gratuito/oneroso têm requisitos distintos; no oneroso, insolvência notória ou motivo para ser conhecida importa. Identifique devedor, contratante e terceiro adquirente de má-fé do art. 161 e efeito no acervo, não restituição sempre exclusiva ao credor. Fraude à execução tem CPC, art. 792, ineficácia perante exequente e contraditório do terceiro, não declaração de nulidade automática por pauliana. Regime tributário especial, se houver, exige análise própria; não aplicar presunção civil indistintamente.

Terceiro de boa-fé demanda título, cadeia, registro, conhecimento e hipóteses legais: CC, arts. 167, § 2º, 1.245 a 1.247, LRP, arts. 214 e 252 a 259, e Lei 13.097, art. 54, têm objetos, limites e exceções. Não afirmar que preço justo e matrícula garantem sempre propriedade irreversível ou, no extremo oposto, que qualquer nulidade elimina todos os direitos do terceiro. Art. 252 mantém efeitos do registro enquanto não cancelado, não cria presunção absoluta de boa-fé. Art. 214, § 5º, protege no seu âmbito quem já preenche usucapião; título falso/inválido, aquisição derivada e concentração registral devem ser analisados com jurisprudência específica antes de prometer reivindicação ou só perdas e danos. Não redirecionar automaticamente toda demanda à indenização só porque houve revenda.

PEÇA E REGISTRO. Defina ação, interessados e litisconsórcio conforme objeto; natureza pessoal de invalidade não se torna sempre direito real sujeito ao foro do imóvel só por haver escritura. Confira CPC, art. 47, e pedidos/competência efetivos, sem remessa automática à Vara de Registros Públicos para decidir toda nulidade contratual. Separe invalidade do negócio, instrumento e registro e a repercussão pretendida na cadeia, com contraditório dos atingidos. Art. 182 disciplina retorno ao estado anterior ou equivalente se impossível; perdas e danos e nexo requerem fundamento e prova próprios. Cancelamento judicial deve indicar título/atos e requisitos da LRP, art. 250, I, e art. 259, não invocar art. 250, III, como cancelamento definitivo automático antes de trânsito.

Se urgência, demonstre CPC, art. 300, risco, probabilidade e adequação; compare publicidade registral cabível, bloqueio nas condições do art. 214, §§ 3º e 4º, ou outra providência proporcional. Citação de ação real/reipersecutória tem registro no art. 167, I, 21; decisões e efeitos possuem averbação própria, não tratar toda notícia da ação como art. 167, II, 12 ou toda propositura como fundamento suficiente de tutela. Minuta: fatos e cronologia provados, causa específica e tempestividade, partes/competência, direito e prova, pedidos compatíveis de invalidade/restituição/cancelamento ou efeitos/indenização, tutela quando cabível e valor da causa pelo ato ou parte controvertida/CPC, art. 292, sem mercado integral obrigatório. Feche checklist das diligências e atos ainda não realizados.

## Dicas

• Art. 178: coação conta da cessação; erro/dolo/fraude contra credores/estado de perigo/lesão, do negócio; não descoberta universal do vício.
• Coação de terceiro sem ciência ou dever de ciência do beneficiário pode conservar o negócio, art. 155; não inverter arts. 154 e 155.
• Simulação é nulidade, com ressalva a terceiros de boa-fé e negócio dissimulado válido; não equipare todo preço baixo a simulação.
• Art. 252 da LRP trata efeitos do registro enquanto não cancelado, não presunção irrestrita de boa-fé do adquirente.
• Publicidade, bloqueio, cancelamento e indenização são medidas distintas: a simples existência da ação não dá tutela automática nem torna cancelamento definitivo imediatamente possível.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
