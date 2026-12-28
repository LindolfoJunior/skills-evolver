---
name: "agrario-mandado-de-seguranca-contra-vistoria-do-incra"
description: "Analisa mandado de segurança ou outra medida contra ato de vistoria do Incra, com autoridade/competência, ciência, prova pré-constituída e vício concreto, sem prazo ou nulidade universais. Use quando: Quando há ato ou ameaça concreta na vistoria e direito a proteger. Verifique procedimento e prova antes de presumir falta de ciência, decadência da vistoria ou nulidade de todos os atos seguintes."
---

# 100001 — Mandado de Segurança contra Vistoria do INCRA (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa mandado de segurança ou outra medida contra ato de vistoria do Incra, com autoridade/competência, ciência, prova pré-constituída e vício concreto, sem prazo ou nulidade universais.

## Quando usar

Quando há ato ou ameaça concreta na vistoria e direito a proteger. Verifique procedimento e prova antes de presumir falta de ciência, decadência da vistoria ou nulidade de todos os atos seguintes.

## Prompt

Atue como advogado(a) de direito agrário, administrativo e processual civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente domínio, ato, ciência, produtividade, avaliação, índice, cálculo, laudo, decisão, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Dado ausente exige diligência; não confirma vício ou direito à indenização. Não notifique, negocie, assine, levante valores, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com revisão jurídica e técnica apropriada.

DADOS: impetrante/direito/poderes, imóvel/perímetro e documentos; procedimento e finalidade da fiscalização; autoridade/ordem/delegação e ato/ameaça; comunicação e prova das tentativas/recebimento, datas, edital; portaria/designação/habilitação, laudo e documentos examinados; prejuízo concreto/contraditório; decreto/ação/atos posteriores, recursos e urgência.

1. REGIME DO ATO. REGIME AGRÁRIO. CF 184–186, Lei 8.629/1993 e LC 76/1993 regulam reforma agrária, distinta de utilidade pública, desapropriação indireta, servidão ou compra administrativa. Pequena propriedade é até quatro módulos fiscais, respeitada FMP; média, superior a quatro até quinze, com requisitos legais. CF 185, I, e Lei 8.629, art. 4º, § 1º, exigem que o proprietário não possua outra propriedade rural; não definir pequena como até um módulo nem exigir produtividade como requisito escrito universal do inciso I. Examine unidade/continuidade, titularidade, dimensão e outras propriedades com prova, sem imunidade absoluta baseada só no CCIR.

GUT e GEE têm bases próprias: Lei 8.629, arts. 6º/9º/10, prevê simultaneamente GUT igual ou superior a 80% e GEE igual ou superior a 100%, exclusões, metodologia, cultura/pecuária e hipóteses comprovadas de força maior/renovação. Índice fiscal GU do ITR, notas ou CAF/DAP isolados não provam todos os pressupostos. ADI 3.865, julgada em 2023 com embargos rejeitados em 2024, reconheceu a constitucionalidade dos arts. 6º/9º e a exigência simultânea de produtividade e função social no alcance; não afirmar imunidade de toda propriedade por atingir índices econômicos enquanto ignora requisitos ambientais, trabalhistas e de bem-estar. Art. 6º, § 9º, incluído pela Lei 14.757 com parte mantida publicada em 2024, prevê a pedido atualização de laudos de GUT/GEE produzidos há mais de cinco anos; não confundir com caducidade automática da vistoria em dois anos.

Lei 8.629, art. 2º, §§ 2º–5º, distingue comunicação prévia escrita ao proprietário/preposto/representante, edital nas hipóteses legais e fiscalização por poder de polícia. Não atribuir ao § 2º prazo de três dias úteis que ele não contém; confira norma específica e ato. § 6º trata de esbulho/invasão coletiva e período após desocupação, com situação/efeitos das ADIs2.213/2.411 e jurisprudência a examinar; não prazo geral de validade da portaria após notificação. Exija datas, natureza/extensão e impacto concretos, sem qualquer ocupação impedir automaticamente toda vistoria. A ação expropriatória da LC 76, art. 3º, tem dois anos da publicação do decreto, não da comunicação de vistoria.

2. MS/CABIMENTO. A lei é12.016/2009, não2010. Examine direito líquido e certo, ato concreto/ameaça e prova pré-constituída; matéria que exige dilação/perícia incompatível pode pedir via ordinária. Não é preciso ser sempre proprietário registral para qualquer direito próprio, mas título/posse não conferem legitimidade para direitos alheios sem análise. Art.6º, §3º, identifica autoridade que praticou ou ordenou o ato; apure atribuições/delegação e poderes reais, sem Superintendente ou Presidente universais. Competência depende da autoridade/ato e regras constitucionais, não só da presença do Incra. MS contra ato presidencial tem regra própria; ação ordinária contra União não recebe automaticamente a mesma competência originária.

Art.23 prevê120dias da ciência do ato impugnado no âmbito; ato futuro concreto e omissão têm exame próprio, sem renovação automática por ato confirmatório. Pedido de reconsideração não interrompe por rotina o prazo(Súmula430/STF); confira efeitos de recurso/cabimento pelo art.5º. A liminar do art.7º,III exige fundamento relevante/risco de ineficácia, medida adequada e decisão; não há paralisação por mera impetração.

3. VÍCIO E EFEITO. Leia comunicação legal/norma específica, finalidade, autoridade/designação/habilitação, área, prova e contraditório. Diferencie laudo administrativo de vistoria, avaliação e perícia judicial. Indique ato defeituoso, requisito, prova e prejuízo, saneamento e alcance; não declarar qualquer falha formal contaminante automática de decreto e processo inteiro. Lei 8.629, art.18, §1º, não é fundamento genérico de nulidade do decreto por vistoria. Art.2º, §6º, não cria validade de portaria por dois anos após notificação. Não impedir fiscalização legal pelo simples desacordo com resultado.

4. PEÇA/VALIDAÇÃO. Se apto, redija inicial com órgão competente, impetrante/autoridade/pessoa jurídica, ato e tempestividade, fatos documentados, norma atual e vício específico, liminar e pedidos compatíveis de sustação/anulação/saneamento e documentos, sem honorários sucumbenciais deMS(art.25) por rotina. Confira legitimidade, autoridade/foro, prazo, prova suficiente, recursos/ações conexas, prejuízo e efeitos pretendidos. Sem dados essenciais, diagnóstico e diligência urgente/minuta condicionada; obtenção de documentos não suspende prazo real.

## Dicas

• Lei do MS é12.016/2009; autoridade decorre do ato/ordem/competência reais.
• Comunicação escrita e edital pedem hipóteses legais; não atribuir prazo inexistente ao art.2º,§2º.
• Art.2º,§6º cuida de invasão/desocupação, não validade bienal de toda portaria.
• MS exige prova pré-constituída e prazo do ato; não substitui toda perícia.
• Falha formal precisa de exame de prejuízo e alcance, sem anulação automática de toda sequência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
