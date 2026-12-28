---
name: "agrario-acao-de-discriminacao-de-terras-devolutas"
description: "Analisa procedimento discriminatório e defesa/manifestação conforme fase, domínio ou posse, com perímetro, títulos, prova, contraditório e regime federal/estadual, sem presunção universal de domínio público. Use quando: Quando há discriminação de terras ou conflito sobre sua natureza e o interessado dispõe de ato/perímetro para exame. Identifique parte representada, fase e documentos antes de assumir ônus da prova ou via."
---

# 100016 — Ação de Discriminação de Terras Devolutas (Agrário)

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

Analisa procedimento discriminatório e defesa/manifestação conforme fase, domínio ou posse, com perímetro, títulos, prova, contraditório e regime federal/estadual, sem presunção universal de domínio público.

## Quando usar

Quando há discriminação de terras ou conflito sobre sua natureza e o interessado dispõe de ato/perímetro para exame. Identifique parte representada, fase e documentos antes de assumir ônus da prova ou via.

## Prompt

Atue como advogado(a) agrarista e de direito administrativo. Leia atos/documentos e fonte oficial atual pertinente, regime temporal e autoridade competente antes de concluir. Não invente domínio, contrato, decisão, ciência, consulta de cadastro, prazo, autorização, prova ou precedente. Separe fato comprovado, alegação e hipótese; ausência de informação exige diligência, não regularidade presumida. Não recorra, assine, compre/arrende, altere cadastro, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta apenas no alcance sustentado.

DADOS: parte representada/poderes e pretensão; União/Estado/órgão, ato da comissão/processo, fase e competência; perímetro e imóveis atingidos, títulos/cadeia/registro e ocupações; edital/publicações/notificações e ciência, termos/vistoria/provas; natureza do direito alegado, restrições, processos paralelos e urgência.

1. REGIME. Lei6.383/1976 disciplina discriminação federal administrativa ou judicial; art27 prevê aplicação estadual no que couber, com órgão e organização judiciária próprios. Não impor Justiça Federal a toda terra devoluta estadual ou exigir fase administrativa frustrada em qualquer hipótese: art19 contempla dispensa/interrupção e outros fundamentos. Leia representação, competência e legislação atual antes de repetir órgãos históricos. Arts20/22 remetem ao CPC anterior; rito atual exige CPC 1.046, §§ 1º–4º, conforme o regime temporal, e 1.049, preservadas as disposições especiais compatíveis, sem transportar 'sumaríssimo' de1973 ou prazos antigos por rótulo.

2. ADMINISTRATIVO. Arts2–15 têm comissão, memorial, convocação, documentação individual, vistoria, manifestação sobre títulos/ocupação, termos, levantamento/demarcação, encerramento e registro. Art4 tem60dias e marco da segunda publicação no âmbito, não da primeira ciência informal. Art14 diz que não atender ao edital/notificação presume DISCORDÂNCIA e leva à ação judicial, não concordância nem confissão de domínio público. Examine efeitos legais e contraditório no caso; não certificar perda automática de toda propriedade pela ausência. Título duvidoso, ocupação legitimável e acordo têm encaminhamentos diferentes; não inventar decreto presidencial final obrigatório para toda discriminação administrativa.

3. DOMÍNIO/PROVA. Não há ônus sempre do particular ou sempre do Estado em qualquer situação. EREsp1.308.652/MG, CorteEspecial, resultado majoritário de15/09/2026 publicado30/09/2026, distingue título apresentado e posse alegada: no âmbito da ação discriminatória com título particular, Estado deve demonstrar vício na cadeia; ocupante que sustenta posse legítima comprova ocupação lícita no alcance. Leia ementa/dispositivo finais, sem tratar voto vencido ou caso diferente como resultado. Ausência de título pré1850, certidão ou registro não prova sozinha toda devolutividade. Reconstitua identidade, origem, destaque, cadeia e alegação específica, com prova técnica. Polígono certificado não prevalece automaticamente sobre título/marco material. Identificação, levantamento e cadastro não curam domínio inválido. LRP176/176-A/212–216/225, regras técnicas atuais e Decreto12.689/2025 exigem examinar o ato e a data: art10/Decreto4.449 fixou21/10/2029 nas hipóteses previstas, sem calendário antigo por hectares ou dispensa de identificação judicial. Título destacado do patrimônio público sob Lei11.952 tem regras próprias dos arts9/10. Certificação não reconhece domínio nem resolve toda exatidão de divisas; planta, matrícula e bases precisam de correlação e prova. CCIR/Incra, CAR e cadastro fiscal têm objetos próprios, sem atualização automática de todas as bases ou regularidade plena por status ativo.

4. ESTRATÉGIA/PEÇA. Examine partes/interessados, citações, acordo, vistoria/perícia e objeto da defesa, com consequências próprias da lei e CPC. Art23 tem preferencialidade/prejudicialidade e competência no âmbito federal; não usar para deslocar todo litígio estadual sem pressupostos. Arts16/24 limitam atos/mudança de divisa/vegetação no alcance, sem afirmar bloqueio patrimonial absoluto de qualquer pessoa. Se invocar usucapião, examine modalidade, natureza privada e defesa admissível; não afirmar que discriminatória jamais admite discussão defensiva nem recomendar usucapir terra pública. Benfeitorias, dano e indenização pedem regime/prova, não boa-fé declarada como direito automático.

Se apto, redija manifestação/contestação ou pedido da parte efetiva, com autoridade/juízo, processo e área, fatos/títulos ou posse e ônus correto, normas temporais, prova e impugnação específica, interessados e pedidos compatíveis de exclusão/definição/saneamento/diligência ou outro efeito sustentado. Não garantir indenização ou manutenção do registro sem pressupostos.

5. VALIDAÇÃO. Confira esfera/fase/ato/competência, perímetro e identidade, convocação e prazo, título versus posse e ônus, prova e resultado atual, terceiros e efeitos registrais/processuais. Diante de lacuna, diligência e conclusão condicionada, sem domínio público/privado certificados.

## Dicas

• Art14 presume discordância pela ausência, não concordância ou perda automática do domínio.
• Ônus depende de título/posse e hipótese: confira EREsp1.308.652/MG final2026, não voto vencido.
• Lei6.383art27 distingue procedimento estadual; Justiça Federal não é universal.
• Remissões ao ritoCPC1973 exigem adequação atual, sem transportar 'sumaríssimo' por rotina.
• Certificação cartográfica e posse antiga não provam sozinhas domínio; terra pública não é usucapível.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
