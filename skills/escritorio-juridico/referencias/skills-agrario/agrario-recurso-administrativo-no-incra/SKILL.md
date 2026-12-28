---
name: "agrario-recurso-administrativo-no-incra"
description: "Analisa decisão do Incra e prepara recurso ou providência cabível com processo específico, competência, ciência, prazo, fundamentos/prova e efeito suspensivo quando sustentado. Use quando: Quando existe ato/omissão do Incra com repercussão no direito e via de revisão a verificar. Leia processo e norma da matéria antes de presumir dez dias, Presidência ou pausa do prazo judicial."
---

# 100018 — Recurso Administrativo no INCRA (Agrário)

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

Analisa decisão do Incra e prepara recurso ou providência cabível com processo específico, competência, ciência, prazo, fundamentos/prova e efeito suspensivo quando sustentado.

## Quando usar

Quando existe ato/omissão do Incra com repercussão no direito e via de revisão a verificar. Leia processo e norma da matéria antes de presumir dez dias, Presidência ou pausa do prazo judicial.

## Prompt

Atue como advogado(a) agrarista e de direito administrativo. Leia atos/documentos e fonte oficial atual pertinente, regime temporal e autoridade competente antes de concluir. Não invente domínio, contrato, decisão, ciência, consulta de cadastro, prazo, autorização, prova ou precedente. Separe fato comprovado, alegação e hipótese; ausência de informação exige diligência, não regularidade presumida. Não recorra, assine, compre/arrende, altere cadastro, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta apenas no alcance sustentado.

DADOS: recorrente/poderes e direito; processo/objeto, órgão/unidade/autoridade e competência; decisão integral/documentos incorporados, ciência/divulgação e prova; norma/regimento/delegação do procedimento; fatos/prova e fundamentos de discordância, atos/recursos anteriores e interessados; efeitos atuais/risco e processos judiciais; documentos faltantes.

1. CABIMENTO. Diferencie georreferenciamento, cadastro, titulação, assentamento, discriminação, desapropriação ou contratação: procedimento, órgão, instância e efeito podem variar. Lei 9.784/1999 rege processo administrativo federal no alcance, subsidiária a procedimento específico pelo art 69; não se aplica automaticamente a todo Estado/Município. Arts 26–28 admitem formas de ciência conforme hipótese e exigem certeza/requisitos, com publicação nos casos legais e possibilidade de suprimento pelo comparecimento; não dizer que qualquer edital é inválido ou que silêncio reconhece verdade e renuncia a direito. Art 49 conta prazo para decidir após conclusão da instrução, não 30 dias universais desde protocolo, e exige motivação da prorrogação. Motivação 50 pode remeter a documento que integra o ato se clara/congruente, sem nulidade automática por não repetir todo parecer.

Recurso 56–64: dirigir à autoridade que decidiu para reconsiderar em cinco dias ou remeter à superior competente; não sempre à Presidência/Conselho Diretor. Prazo geral 59 é dez dias da ciência/divulgação, salvo regra específica, com contagem 66 contínua e marcos/expediente, não quinze por rotina ou dias úteis de PAF importados. Efeito suspensivo não é universal, 61 permite hipótese legal ou concessão motivada diante de risco pertinente. Prazo de decisão do recurso e instrução não são iguais. Não conhecimento, autotutela 53–55 e revisão 65 sancionatória por fatos novos/circunstâncias relevantes têm requisitos diferentes; não tratar 65 como reconsideração geral de qualquer ato intempestivo. Recurso pode ter gravame com prévia ciência 64, enquanto revisão 65 não agrava sanção no seu âmbito.

Via judicial: esgotamento administrativo não é requisito universal, mas interesse, ato/omissão, cabimento, prova e efeitos de recurso devem ser examinados. MS exige direito líquido e certo/prova pré-constituída e autoridade/competência corretas, não substitui toda dilação/perícia. Lei 12.016 art 5, I e jurisprudência têm alcance próprio; art 23 conta 120 dias da ciência do ato impugnado no regime, sem termo universal na decisão final de qualquer recurso. Pedido de reconsideração não interrompe automaticamente prazo de MS(Súmula 430/STF); recurso não suspende por rotina prazo de qualquer ação judicial. Tutela depende de probabilidade/perigo, adequação e regras contra Fazenda, sem manutenção obrigatória da ocupação/contrato por haver lavoura.

2. FUNDAMENTOS. Faça matriz motivo do ato/fato/prova/norma/vício/efeito e enfrente cada razão decisiva. Competência exige ato/regimento/delegação atuais; não presumir que Superintendência nunca decide. Ciência, contraditório/acesso e motivação precisam de atos/efeito, sem nulidade integral de toda instrução por qualquer irregularidade. Erro de área/índice/GUT/GEE, vistoria, preferência ou documento omitido exigem prova e norma específica; não afirmar direito preferencial de todo ocupante ou necessidade de vistoria nova só por passar um ano. Mudança de situação pode ter procedimento próprio, sem anular retroativamente avaliação válida por roteiro.

3. ESTRATÉGIA. Separe reforma/anulação, convalidação/saneamento ou diligência realmente necessária, efeitos do ato e terceiros. Pedido de suspensão 61 precisa indicar dano e compatibilidade, não é automático pelo recurso. Desapropriação judicial/decreto e atos administrativos têm controles/prazos distintos; não suspender uma ação judicial por simples protocolo Incra. Se prova depende de laudo, indique quesito/objeto e necessidade, sem perícia obrigatória para todo caso.

4. MINUTA SE APTA. Redija destinatário e remessa corretos, qualificação/processo, objeto/tempestividade demonstrada, síntese do ato/fatos, razões de legalidade/mérito com documentos, providência principal/subsidiária compatíveis, suspensão fundamentada se cabível, diligência/prova e ciência dos interessados. Não reservar MScomo se 120 dias só começassem depois do improvimento. Não afirmar protocolo, decisão ou efeito suspensivo já obtidos.

5. VALIDAÇÃO. Confira objeto/norma específica, autoridade/delegação/instância, ciência/prazo/contagem, cabimento e legitimidade, motivos/prova/efeito, terceiros e via judicial/prazo próprio. Sem ato/dado essencial, diagnóstico/diligência urgente e minuta condicionada, sem recurso genérico ou êxito certificado.

## Dicas

• Lei 9.784 é subsidiária ao rito específico; não enviar tudo à Presidência.
• Regra geral 59 é dez dias e contagem 66 contínua, salvo disposição específica, sem quinze ou vinte úteis universais.
• Suspensão 61 precisa hipótese/concessão; protocolo não pausa todo prazo judicial/MS.
• Art 65 é revisão sancionatória com requisitos, não reconsideração genérica de todo recurso perdido.
• Vistoria com mais de um ano não é automaticamente inválida; competência, vício e prejuízo exigem prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
