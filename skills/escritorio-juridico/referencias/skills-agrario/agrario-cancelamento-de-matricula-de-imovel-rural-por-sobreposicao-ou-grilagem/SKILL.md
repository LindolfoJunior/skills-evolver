---
name: "agrario-cancelamento-de-matricula-de-imovel-rural-por-sobreposicao-ou-grilagem"
description: "Analisa possível nulidade de título ou registro rural e sobreposição, com prova técnica/dominial, direitos atingidos, contraditório e medida registral adequada, sem presumir grilagem ou cancelamento de toda cadeia. Use quando: Quando há indício documentado de duplicidade, falsidade, indisponibilidade ou conflito de área/título. Determine vício, prova e pretensão; alerta cadastral isolado não autoriza afirmar crime ou cancelamento."
---

# 100013 — Cancelamento de Matrícula de Imóvel Rural por Sobreposição ou Grilagem (Agrário)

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

Analisa possível nulidade de título ou registro rural e sobreposição, com prova técnica/dominial, direitos atingidos, contraditório e medida registral adequada, sem presumir grilagem ou cancelamento de toda cadeia.

## Quando usar

Quando há indício documentado de duplicidade, falsidade, indisponibilidade ou conflito de área/título. Determine vício, prova e pretensão; alerta cadastral isolado não autoriza afirmar crime ou cancelamento.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: requerente/poderes e direito; imóvel/matrículas/transcrições e títulos/cadeia disponíveis; área/perímetro e alegação de vício, laudo/levantamento e bases com datas; titulares, possuidores, adquirentes e garantias/direitos atingidos; atos públicos e fases se houver; processos/decisões e ciência; medida pretendida e urgência; documentos faltantes.

1. DIAGNÓSTICO. Diferencie duplicidade material, erro descritivo, disputa de divisa/domínio, nulidade do registro, invalidade do título e suspeita de fraude. Reconstitua títulos e identidade de cada área, origem e destaque público quando pertinente; registro mais antigo não prevalece sempre por simples data. Falta de matrícula/origem comprovada não torna automaticamente a área devoluta; ônus de prova segue hipótese e jurisprudência. Compare indícios de falsidade com acervo/autenticidade e perícia necessária, sem diagnosticar grilagem/crime pela aparência ou cartografia.

2. PROVA. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova. Área indígena, quilombola ou UC exige fonte/ato/perímetro, categoria/fase, direitos e regime atuais. Nem toda UC é de domínio público, certificaçãoPalmares não equivale à titulação e RTID não é decreto presidencial universal. CF231/Tema1031/Lei14.701 e decisões atuais devem ser examinados no ponto aplicável, sem presumir que estudo demarcatório invalida por si qualquer matrícula. ADCT68/Decreto4.887 não impedem por si toda tutela individual; legitimidade/objeto/interessados dependem do caso.

3. VIA E EFEITO. LRP212–216 e Código Nacional de Normas/CNJ distinguem saneamento, retificação, nulidade do registro e ação contenciosa sobre título/domínio. Art.214 exige prova e oitiva dos atingidos, disciplina bloqueio e protege na hipótese do§5º terceiro de boa-fé já com requisitos de usucapião; não afirmar contaminação automática de toda transmissão ou dispensa de contraditório. Art.216 permite efeito de sentença contenciosa adequada. Leia atos e pedidos para escolher procedimento e alcance; retificação não serve a adquirir terra alheia. Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo.

4. MINUTA SE APTA. Faça matriz vício/prova/norma/efeito/atingidos e, então, peça com juízo/partes corretos, objeto e cadeia relevantes, alegações provadas e técnicas, fundamento da via, contraditório e pedidos principal/subsidiário compatíveis. Identifique exatamente registro/averbação/área a retificar, cancelar, bloquear ou publicizar e efeitos em direitos derivados, sem cancelar matrículas de terceiros não examinadas. Cartório não entra como réu necessário pelo simples cumprimento de ordem; IBAMA não é parte universal por existir UC, e inclusão de adquirentes depende de direitos atingidos. Não usar LRP167,I,21 ou213,§9º como fundamento genérico para impedir toda venda. Representação ao MP/órgão competente depende de indícios e finalidade legítima, sem 'pressão dupla' como estratégia ou envio autônomo. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação.

5. VALIDAÇÃO. Confira natureza do vício, prova técnica/dominial e autenticidade, norma/efeito temporal, terceiros e publicidade, competência/rito, tutela e alcance preciso do pedido. Sem prova essencial, indique diligência/perícia e proteção cabível, não cancelamento ou crime certificados.

## Dicas

• Sobreposição cadastral não prova por si grilagem ou invalidade do registro.
• LRP214 exige prova e oitiva dos atingidos; boa-fé/usucapião e direitos derivados precisam análise.
• Publicidade registral, bloqueio e cancelamento não são equivalentes nem impedem toda venda por rotina.
• Identifique partes e direitos efetivamente atingidos; cartório/IBAMA/toda cadeia não são réus automáticos.
• Terra indígena, quilombola e UC têm regimes/fases próprios; não substituir exame por mapa nem usar denúncia como pressão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
