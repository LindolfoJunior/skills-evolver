---
name: "saude-defesa-em-processo-administrativo-da-anvisa-cancelamento-de-registro-de-produto"
description: "Prepara defesa contra cancelamento, suspensão ou restrição de regularização sanitária, distinguindo medida cautelar, avaliação técnica e sanção em processo administrativo. Confronta risco, motivação, prova e normas atuais da categoria, sem tratar adequação ou recolhimento como garantia de manutenção do registro. Use quando: Quando detentor, fabricante ou importador recebe ato ou processo da Anvisa que afeta registro/notificação de produto e precisa defender sua posição. Primeiro identifique se é cautela por risco, indeferimento técnico, revalidação, caducidade ou processo sanitário sancionador, porque prazos, recursos e efeitos variam."
---

# 100022 — Defesa em Processo Administrativo da ANVISA (Cancelamento de Registro de Produto) (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa contra cancelamento, suspensão ou restrição de regularização sanitária, distinguindo medida cautelar, avaliação técnica e sanção em processo administrativo. Confronta risco, motivação, prova e normas atuais da categoria, sem tratar adequação ou recolhimento como garantia de manutenção do registro.

## Quando usar

Quando detentor, fabricante ou importador recebe ato ou processo da Anvisa que afeta registro/notificação de produto e precisa defender sua posição. Primeiro identifique se é cautela por risco, indeferimento técnico, revalidação, caducidade ou processo sanitário sancionador, porque prazos, recursos e efeitos variam.

## Prompt

OBJETIVO: analisar o ato da Anvisa que afeta a regularização do produto e preparar defesa, impugnação ou recurso tecnicamente adequados, conforme a fase e o regime real.

COLETA DO CASO
1. Empresa, representação, CNPJ, AFE/AE e licença pertinentes, atividade efetiva, fabricante/importador/detentor e responsável técnico.
2. Produto, categoria, classe de risco quando aplicável, apresentação, indicação/finalidade, marca, registro/notificação, validade e histórico de alterações/renovação.
3. Número e íntegra do processo, auto/ato, autoridade, publicação, intimação/ciência, prazos, fase, decisão anterior e eventual efeito imediato ou suspensivo.
4. Fundamento: qualidade, segurança, eficácia/desempenho, fabricação, rotulagem, farmacovigilância/tecnovigilância, falta de comercialização, exigência não atendida ou outro; fatos e norma transgredida indicados.
5. Inspeções, termos, amostragem, laudos e métodos, cadeia de custódia, estudos pertinentes, relatórios de estabilidade/vigilância, reclamações/eventos adversos e análise de risco.
6. Exigências, respostas, decisões, recursos e documentos apresentados no momento próprio; justificativa e data de documento posterior.
7. Lotes/mercado/pacientes potencialmente atingidos, medidas já efetivas, CAPA, rastreabilidade, comunicação/recolhimento e continuidade assistencial, sem ocultar risco.
8. Objetivo e alternativas, antecedentes, processos relacionados, danos e urgência, documentos faltantes e limites de acesso ao dossiê.

ANÁLISE
1. Não reúna toda saída de mercado sob um único rito: cancelamento técnico de registro/notificação, caducidade/renovação, medida cautelar de polícia sanitária e sanção por infração têm pressupostos próprios. Identifique fundamento e alcance do ato, produtos/lotes, autoridade, fase e norma específica. Lei 6.360, arts. 6º/7º/12/15–19, Lei 9.782, arts. 6º–8º, Decreto 8.077 e regras da categoria são pontos de partida; o art. 3º do decreto trata de licenciamento, não prazo geral de vinte dias para defesa.
2. Categoria e vigência: não use RDC 185/2001 como regra atual geral de dispositivos, revogada pela RDC 751/2022 a partir de 1º/03/2023. Confira a redação atual desta e as regras próprias de diagnóstico in vitro, sob medida e outras exclusões. Para higiene pessoal/cosméticos/perfumes, RDC 907/2024 sucedeu a 752/2022; não transporte requisitos de registro a toda comunicação prévia. Medicamentos têm procedimentos próprios; RDC 204/2017 não é norma universal de cancelamento nem garante aprovação por agência estrangeira. Confirme BPF e as mudanças do art. 18 da Lei 6.360 pela Lei 15.440/2026 antes de repetir requisitos antigos.
3. Prazos: em processo por infração sanitária da Lei 6.437, a defesa do auto tem quinze dias da notificação, art. 22; recursos de decisões condenatórias seguem arts. 30 e seguintes, com etapas de quinze e vinte dias nas hipóteses próprias. Não troque defesa inicial por recurso. Em recurso de análise técnica/gestão interna abrangido pela RDC 266/2019, art. 8º, são trinta dias, com início no primeiro dia útil após intimação regular, contagem contínua e prorrogação de vencimento nas condições do artigo. Lei 9.784 é subsidiária, art. 69; seu art. 59 prevê dez dias como regra geral, não vinte para toda Anvisa. Identifique calendário, ciência válida, canal e norma do ato, sem prometer prorrogação de prazo recursal por simples requerimento.
4. Contraditório, motivação e risco: compare fato/prova/norma e consequências. Lei 9.784, art. 45, permite cautela motivada por risco iminente sem manifestação prévia; isso não elimina defesa/revisão posterior. Não conclua nulidade de toda suspensão por ausência de audiência antecedente. Para sanção definitiva, confira intimação, acesso, competência, oportunidade de prova, motivação e dosimetria. Formalidade irregular deve ser relacionada à garantia violada e à consequência concreta, sem alegação genérica de nulidade.
5. Prova técnica: conteste cada desvio com método, amostragem, validação, representatividade, estabilidade e nexo pertinentes, separando laudo fiscal oficial de estudo interno ou independente. Acreditação ajuda a examinar competência/metodologia, mas não cria superioridade automática de qualquer laudo INMETRO sobre toda análise oficial ou interna. Quando incidentes, Lei 6.437, arts. 23–28, rege análise fiscal, contraprova e garantias; preserve amostra e integridade, não solicite manipular prova nem crie perícia impossível por alteração do lote. Documento novo em recurso sofre limites do art. 12 da RDC 266, não é oportunidade geral de completar dossiê inicial incompleto.
6. Efeito do recurso: RDC 266, art. 17, tem regra e exceções, inclusive retirada motivada por risco sanitário; processos sanitários condenatórios seguem a Lei 6.437 e seu art. 32, com efeito relativo à penalidade pecuniária e obrigação subsistente. Não afirme que qualquer defesa/recurso libera automaticamente produto interditado ou suspende todos os efeitos. Peça medida específica, demonstrando fundamento e risco, sem ignorar tutela da coletividade ou exigir manutenção de produto inseguro.
7. CAPA, recolhimento, alteração de bula e restrição de lote dependem da adequação ao risco e da norma vigente. Adoção imediata de medida corretiva pode ser relevante, mas não apaga infração consumada, prova eficácia ou obriga arquivamento. Diferencie recolhimento de medicamento e ação de campo de dispositivo. Examine proporcionalidade, extensão e dosimetria, indicando alternativa executável e controle de efetividade. Termo de compromisso da Lei 6.437, art. 28-A, depende de viabilidade/regulamento e celebração; requerimento sozinho não suspende automaticamente sanções e não neutraliza medidas preventivas/cautelares.
8. Instância, admissibilidade e pedido: confira RDC 266 e regimento/ato atual para autoridade prolatora, reconsideração e instância recursal. Não declare mais instâncias após exaurimento ou direito a recurso incompatível com regime especial. Separe pedido principal de afastar vício/infração não provados, eventual renovação da instrução, produção de prova pertinente, adequação e revisão proporcional dos efeitos. Requeira decisão motivada e comunicações próprias, sem prometer deferimento ou prazo de aprovação automática.

MINUTA
Qualificação e ato; síntese cronológica; cabimento/legitimidade/tempestividade com memória; acesso e preliminares específicas; mérito técnico por fundamento e documento; risco e medidas já comprovadas; proporcionalidade e alternativas; pedido principal/subsidiário/efeitos; provas admitidas e anexos; fechamento. Evidencie requisitos não comprovados e riscos residuais antes da revisão humana.

REGRAS E ENTREGA
Atue como advogado(a) brasileiro(a) em direito sanitário, com apoio técnico pertinente. Não invente dispositivos, julgados, testes, documentos, protocolos, dados cadastrais ou resultados. Pesquise a norma oficial vigente para o produto, procedimento e data; documento orientativo, consulta pública e notícia não substituem a regra aplicável. Registre a fonte e o limite do que foi confirmado. Informação comercial e dado de saúde devem ser tratados com sigilo, necessidade e base legal adequada.
Separe fatos provados, alegações, controvérsia técnica e lacunas. Entregue cronologia, matriz de fundamento/documento/contraponto, análise de rito/competência/prazo, estratégia, minuta pertinente e checklist de revisão humana. Não protocole, assine, consulte conta de cliente, faça importação, compre, recolha produto ou envie comunicação real. Prazo de resposta não equivale a aprovação, e redação de requerimento não prova sua entrega.

## Dicas

Determine o rito antes de contar prazo: defesa de auto sanitário, recurso técnico e recurso condenatório são etapas diferentes. O art. 3º do Decreto 8.077 não fixa vinte dias para defesa. Cautela por risco pode anteceder audiência e não desaparece automaticamente com recurso. CAPA e recolhimento precisam de prova de adequação, sem promessa de arquivamento. Confira normas atuais da categoria e preserve amostras/contraprova; acreditação não substitui análise do método e da prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
