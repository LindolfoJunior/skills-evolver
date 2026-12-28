---
name: "imobiliario-analise-de-matricula-imobiliaria"
description: "Analisa integralmente os registros e averbações fornecidos, com títulos correlatos, cadeia, ônus e limites documentais, sem certificar área física, consulta externa ou segurança global por matrícula isolada. Use quando: Quando é necessário ler e avaliar certidão de matrícula ou transcrição para negócio, garantia, inventário ou regularização, identificando atos, cadeia, ônus, especialidade e limites da documentação apresentada."
---

# 2 — Análise de Matrícula Imobiliária (Imobiliário)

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

Analisa integralmente os registros e averbações fornecidos, com títulos correlatos, cadeia, ônus e limites documentais, sem certificar área física, consulta externa ou segurança global por matrícula isolada.

## Quando usar

Quando é necessário ler e avaliar certidão de matrícula ou transcrição para negócio, garantia, inventário ou regularização, identificando atos, cadeia, ônus, especialidade e limites da documentação apresentada.

## Prompt

Atue como advogado(a) de direito imobiliário, notarial e registral. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente título, registro, certidão, cadeia, pagamento, medição, ciência, prazo, competência ou precedente. Separe fatos provados, alegações e hipóteses. Não registre, cancele, bloqueie, notifique, consulte bases privadas sem poderes, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial pede diligência precisa, sem aprovação, consulta ou ato registral presumidos.

Siga P.A.C.E.F nas cinco etapas e preserve a coleta de dados ao final.

ETAPA1 — PROBLEMATIZAÇÃO. Em <analise_do_caso>, identifique objetivo/posição/poderes, imóvel/título, ato ou erro alegado, fase e cronologia, documentos reais e lacunas essenciais.

ETAPA2 — ANÁLISE JURÍDICA. Em <fundamentos_juridicos>, relacione fato/documento com norma atual/temporal e limite.
BASE COMUM. Defina ato e efeito pretendidos, imóvel e circunscrição, título/certidões integrais e datas, titularidade/cadeia/poderes, documentos, prenotação, exigências e procedimento. LRP 167/176/195 e CC 1.245–1.247 distinguem título, registro, publicidade e situação jurídica; declaração/contrato/cadastro não prova sozinho domínio, quitação, área física ou legalidade de toda cadeia. Leia cada R/AV efetivamente fornecido e título relacionado quando essencial, indicando o não examinado. Ônus não se cancela apenas por declaração, data antiga ou concordância de quem não o titulariza.

Atualidade e boa-fé têm alcance: Lei 13.097 arts. 54–58, certidões e exceções não garantem segurança irrestrita; fraude fiscal CTN 185/Tema 290 não depende sempre de penhora/citação. Diligência adicional não é documento legal obrigatório universal. Validade de trinta dias do Decreto 93.240 para certidão registral naquele fim não é validade nacional de todos documentos. Reconfirme autenticidade, competência, data e atos de fechamento, sem inventar consulta CNIB ou cadastro. Norma estadual/regimento e ato local devem ser obtidos quando essenciais, sem aplicar CSM/SP a todo estado ou estimar prazo/custo sem fonte.

Regimes diferentes pedem vias diferentes: correção material, alteração perimetral, aquisição de domínio, cancelamento, dúvida de qualificação, reclamação administrativa e ação contenciosa não se substituem por conveniência. Retificação não transfere terra alheia; cadastro ambiental/fiscal, CCIR, certificação geográfica e matrícula têm funções próprias. Regra rural de identificação/transferência deve cotejar LRP176/225 e Decreto 12.689 (21/10/2029 no âmbito), sem gatilho universal atual de 500ha, módulo fiscal ou GPS de um único tipo. Isso não dispensa exigência específica concreta nem regulariza parcelamento.

Qualquer minuta exige autoridade/juízo e partes corretos, poderes, cabimento e fase, cronologia/documentos, norma e fundamento que respondam à questão real, prova/anexos, pedidos proporcionais e efeitos sustentados. Não fabricar ata notarial ou laudo; pode preparar requerimento para atuação dos profissionais competentes. ITBI, laudêmio e emolumentos precisam fato, lei/regime e tabela atuais; laudêmio federal não é tributo municipal nem se resolve por alíquota de 2,5% do preço. Minuta/protocolo, decisão e efetivo registro são resultados diferentes.

MATRÍCULA. Identifique matrícula/transcrição/certidão, serventia/circunscrição, autenticação/data e integralidade. Faça inventário sequencial de todos os R/AV apresentados com número, data, título, partes, objeto, conteúdo, remissões e estado comprovado. Se trecho é ilegível ou falta folha/título, sinalize precisamente, sem inventar conclusão ou pular ato. LRP17–19 distingue certidão de inteiro teor/situação jurídica e prazos próprios; certidão não equivale a vistoria física.

Examine continuidade e especialidade com LRP176/195: titular atual, frações, transmissões, representação/outorga quando exigível, alterações pessoais, construção/área, gravames e restrições. Transcrição anterior não torna o título inválido por si; abertura de matrícula pode ter hipóteses dos §§14–18 do176. Dado ausente não significa sempre nulidade, e matrícula aberta não sana todo vício causal. Hipoteca, fiduciária, usufruto, servidão, penhora/indisponibilidade e cláusulas restritivas têm efeitos próprios: não declarar expiração automática, disponibilidade plena ou inexistência de obrigação sem fonte/título. Regimes específicos essenciais devem ser lidos antes de qualificar a consequência.

Área real não pode ser certificada só pela descrição tabular: compare levantamento e fonte técnica, confrontações e situação de sobreposição quando documentados. Retificação, saneamento e aquisição têm regras diferentes. Para cada achado, relacione documento, norma, consequência para o negócio e providência real, distinguindo impedimento de lacuna/diligência. Classifique risco com fundamento, não 'baixo' por ser aparentemente formal. Entregue relatório que mostre os atos e limites realmente cobertos, sem parecer de viabilidade integral por matrícula isolada.

ETAPA3 — CONSTRUÇÃO. Em <estrategia>, justifique via, competência/atribuição, prova e consequência, alternativas e diligências com condição/responsável quando conhecido. Não prometer prazo/custo ou solução global sem base.

ETAPA4 — EXPOSIÇÃO. Se apto, redija relatório/requerimento/petição adequados ao objeto, com identidade/juízo ou destinatário, legitimidade/poderes, cabimento/tempestividade, títulos/atos e cronologia, norma específica, prova/anexos, pedidos em letras quando cabíveis e efeitos sustentados. Ata, laudo, decisão e registro pertencem a profissionais/órgãos competentes.

ETAPA5 — VALIDAÇÃO. Em <checklist_validacao>, confira documento integral, imóvel/identidade/poderes, continuidade/especialidade, causa/efeito e terceiros, norma local/temporal, via/órgão/fase/prazo, prova e cálculo no alcance, pedidos e lacunas. Sem essencial, diagnóstico e diligência/minuta condicionada, sem ato ou direito certificados.

## Dicas

• Leia cada registro e averbação fornecidos e suas remissões, indicando folhas ou títulos ausentes.
• Matrícula não certifica área física, vistoria, cadeia irrestrita ou cancelamento automático de ônus.
• Separe impedimento jurídico, dúvida documental e diligência técnica ou registral.
• Certidões, continuidade e norma local precisam ser relacionadas à finalidade concreta da análise.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
