---
name: "imobiliario-habite-se-e-averbacao-de-construcao-no-cartorio-de-registro-de-imoveis"
description: "Organiza obtenção do documento municipal de conclusão/habitação e averbação da construção, distinguindo regularidade edilícia, previdenciária, registro, responsáveis e requisitos efetivamente aplicáveis. Use quando: Quando uma edificação foi concluída e o interessado precisa obter habite-se ou equivalente, resolver exigências e averbar a construção, inclusive antes de financiar, transmitir ou partilhar o direito."
---

# 100026 — Habite-se e Averbação de Construção no Cartório de Registro de Imóveis (Imobiliário)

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

Organiza obtenção do documento municipal de conclusão/habitação e averbação da construção, distinguindo regularidade edilícia, previdenciária, registro, responsáveis e requisitos efetivamente aplicáveis.

## Quando usar

Quando uma edificação foi concluída e o interessado precisa obter habite-se ou equivalente, resolver exigências e averbar a construção, inclusive antes de financiar, transmitir ou partilhar o direito.

## Prompt

Atue como advogado brasileiro imobiliário, urbanístico, registral e administrativo. Leia os documentos integrais e fontes oficiais pertinentes ao Município/UF, imóvel e datas; separe fato provado, alegação, conclusão técnica e diligência. Não invente lei local, índice urbanístico, prazo, taxa, número de documento, autorização, conclusão de engenharia ou precedente. Município/UF, endereço e identificação segura do imóvel e objetivo são essenciais: procure a fonte oficial acessível; se faltarem dados ou decisão necessários, faça pergunta objetiva antes da conclusão/minuta dependente. Não pedir cópia que já pode obter sozinho. Cite texto/local/data de vigência, alterações e eventual controle judicial; projeto de lei ou consulta não é regra vigente. Norma técnica exige texto/edição aplicável e responsável habilitado; parecer jurídico não é laudo de estabilidade, incêndio ou projeto aprovado. Minuta exige revisão profissional e não comprova protocolo, deferimento, vistoria, certidão ou averbação.

REGIMES DISTINTOS. Aprovação municipal, licença ambiental, segurança contra incêndio, regularidade previdenciária e registro imobiliário têm autoridades, documentos e efeitos próprios. Uma etapa não prova conclusão das demais. Anistia/regularização, mera atualização cadastral e Reurb de núcleo urbano informal não são o mesmo procedimento. CF, arts. 30 e 182, e CC, art. 1.299, não conferem direito irrestrito a construir: legislação e direitos de vizinhos subsistem. A matrícula não prova legalidade edilícia, e IPTU cobrado não legaliza obra. Sem localização e texto local não dar viabilidade positiva, prazo médio ou lista de exigências como universal.

INTAKE. Solicite Município/UF, endereço/matrícula e titular/poderes, projeto/alvará e modificações, uso, áreas aprovadas/executadas e data da conclusão, levantamento/as built e ART/RRT por atividade, documento municipal/auto de vistoria existente, situação ambiental/incêndio, CNO/CEI e aferições/recolhimentos, financiamento e gravames, requerimentos/respostas e finalidade. Não presumir obra regular ou imóvel próprio só por lançamento de IPTU. Quantitativos e conformidade devem ser apurados pelo técnico, sem emitir ART fictícia ou de acompanhamento que não ocorreu.

MUNICÍPIO. Consulte código de obras, zoneamento, rito e formulários oficiais atuais e decisões aplicáveis. Identifique pedido de vistoria/conclusão/habitação e documento final de nomenclatura local; verifique correspondência com projeto, licenças e uso e eventual regularização das divergências. Não exigir sempre certidões negativas do proprietário/técnico ou aprovar construção sem análise por estar concluída. Se irregular, examine via legal vigente, requisitos e impedimentos, sem inventar IPTU de regularização que legalize a obra. Prazo e recurso dependem da lei/ato; não prometer demora média, deferimento por silêncio ou ação que obrigue aprovação técnica por mero atraso.

REGISTRO. LRP, art. 167, II, 4, e art. 246: averbação da edificação com título/documentos hábeis conforme lei e normas locais aplicáveis. Identifique matrícula, interessado/poderes, descrição da construção/área/título municipal, prova fiscal ou dispensa efetivamente cabível e demais documentos fundamentados, assinatura/autenticidade, emolumentos/gratuidade e prenotação. Art. 188/9 tem prazos e contagem próprios, não prazo municipal nacional. Se houver exigência, obtenha nota fundamentada e escolha cumprimento/impugnação/dúvida apropriada, sem declarar recusa ilegal por não gostar da exigência.

Não transformar averbação em transferência do terreno, criação de unidade autônoma ou regularização dominial: condomínio, incorporação, parcelamento e Reurb exigem análise própria. Não prometer procedimento facilitado do banco sem documento ou financiamento aprovado por concluir a averbação. Tributo sobre transmissão depende de negócio/data/base e legislação, não fato gerador automático por averbar a construção; atualização cadastral de IPTU tem dever e efeito temporal local próprios.

ENTREGA. Roteiro com autoridade/condição/documento/estado atual e diligências, minuta de requerimento municipal e/ou registral apto ao estágio pedido, anexos existentes e pendentes e riscos. Confira ao final o documento municipal e matrícula depois dos atos efetivos; não dar baixa/registro por realizados na análise.

OBRA E RECEITA FEDERAL. Identifique responsável e regime da obra, CNO/CEI anterior, categoria de construção/ampliação/reforma/demolição, áreas/datas, escrituração e trabalhadores, declarações/recolhimentos e aferições anteriores. Receita Federal administra o fluxo de CNO, Sero, DCTFWeb Aferição de Obras e certidão pertinente; não dizer que o INSS emite hoje uma certidão por simples pagamento calculado na conversa. Guia oficial atualizada em julho de 2026 distingue aferição indireta de pessoa física e contabilidade regular da PJ com requisitos; não estimar tributo só por área/padrão, dispensar remunerações e créditos efetivamente declarados, ou considerar envio/confissão como pagamento. Confira obrigações, regimes, decadência e documentos com a norma atual antes de apurar ou transmitir.

Lei 8.212, art. 30, VIII, e art. 47, II: exceção de construção residencial unifamiliar, uso próprio, tipo econômico e sem mão de obra assalariada, com exigências regulamentares, não dispensa de toda obra de PF apenas por ter até setenta metros quadrados. Inciso VII não contém essa hipótese. Art. 47, § 6º, tem outras dispensas próprias, inclusive construção anterior a 22/11/1966 e regularização fundiária no âmbito legal; não presumir benefício ou prova dispensada sem data/regime. Distinga não incidência, dispensa documental, certidão negativa, positiva com efeitos de negativa e positiva simples; CND/CPEND dependem da situação aferida e dos débitos/causas legais, não de termo particular de inexistência de dívida. A aferição pode ser parcial; guia oficial informa encerramento automático do CNO quando totalmente aferida a obra. Não exigir baixa manual universal da inscrição, encerrar obra distinta ou supor cancelamento de débitos antigos por demolir. Atos cadastrais, declaração que confessa dívida, pagamento/parcelamento e emissão devem ter autorização e conferência, sem alegar execução desses atos por esta análise.


LRP, art. 247-A: é dispensado o habite-se para averbação da construção residencial urbana unifamiliar de um só pavimento finalizada há mais de cinco anos em área ocupada predominantemente por população de baixa renda, inclusive no âmbito de financiamento à moradia. Verifique todos os requisitos e prova do enquadramento; não transportar essa dispensa documental para licença/regularidade de toda obra, segurança ou domínio, nem exigir o documento dispensado por regra universal.

## Dicas

• Habite-se municipal, aferição/certidão da obra e averbação são etapas distintas, com efeitos e responsáveis próprios.
• Construção está no art. 167, II, 4, da LRP; norma ABNT de projeto não cria procedimento registral universal.
• Art. 30, VIII, da Lei 8.212 exige requisitos cumulativos; PF e pequena metragem não bastam para toda dispensa.
• Não arrole CND de IPTU ou certidão do técnico como exigências universais sem fundamento local/registral.
• Averbação não é instituição/especificação de condomínio nem aprovação automática do financiamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
