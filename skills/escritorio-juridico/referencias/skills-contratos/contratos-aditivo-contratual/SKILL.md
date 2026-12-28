---
name: "contratos-aditivo-contratual"
description: "Elabora aditivo com comparação das cláusulas e vigências, distinguindo modificação, novação, garantias, sucessão e regime privado ou administrativo aplicável. Use quando: Quando partes legitimadas pretendem alterar prazo, preço, escopo, obrigações ou condição de contrato existente, é necessário formalizar mudanças coerentes com versões anteriores e seus efeitos."
---

# 4 — Aditivo Contratual (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora aditivo com comparação das cláusulas e vigências, distinguindo modificação, novação, garantias, sucessão e regime privado ou administrativo aplicável.

## Quando usar

Quando partes legitimadas pretendem alterar prazo, preço, escopo, obrigações ou condição de contrato existente, é necessário formalizar mudanças coerentes com versões anteriores e seus efeitos.

## Prompt

Atue como advogado brasileiro contratualista. Leia instrumento e anexos integrais, propostas/aditivos, autos e fontes oficiais atuais pertinentes ao tipo, local e datas. Separe fato provado, alegação, premissa, interpretação e diligência. Não invente cláusula, assinatura, valor, indicador, dado de cliente, artigo ou precedente; exemplo não é fato. Busque fontes e documentos acessíveis antes de pedir cópia que já pode obter. Se falta dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Não emitir documento para assinatura com objeto, vontade, poderes ou condições essenciais presumidos; identifique o estágio e o que ainda depende de decisão. Minuta exige revisão profissional e não comprova assinatura, entrega, envio, aceite, registro ou execução.

BASE COMUM. Identifique partes/poderes, objeto/forma e regime especial, consumo/adesão e eventual relação trabalhista, administrativa ou internacional, sem usar o nome comercial ou declaração de PJ para afastar lei imperativa. CC, arts. 104/107/108/112/113 e 421/421-A/422/423/424: presunção de paridade é afastável por elementos concretos e ressalva leis especiais; boa-fé e intenção/contexto não se resumem ao sentido literal ou à preferência por quem redigiu. Contrato assimétrico não é automaticamente ilícito nem liberdade privada permite toda renúncia/risco. Avalie validade, eficácia, oponibilidade e força executiva como questões distintas. Não transportar limite de quatro anos do art. 598 a toda relação chamada serviço sem enquadrar art. 593, leis especiais, objeto e orientação atual pertinente.

Preço, reajuste, revisão/reequilíbrio e mora têm causas e marcos distintos. Confira pacto, anualidade e exceções da Lei 10.192, artigos específicos e regime temporal; não sugerir reajuste semestral universal, índice obrigatório para todo negócio ou juros legais fixos de um por cento ao mês. Na falta de regra/pacto aplicável, CC, arts. 389 e 406, com Lei 14.905/2024 e metodologia oficial, sem Selic integral somada à correção no mesmo período. Nos arts. 408 a 416, distinga pena por inadimplemento/mora, base e obrigações, teto do art. 412 e redução equitativa nas hipóteses do art. 413; atingir cem por cento do saldo não prova por si exceder obrigação principal. Não impor multa ideal de vinte/trinta por cento, espelhamento obrigatório ou cumulação de cumprimento/perdas/penalidades para o mesmo dano; indenização suplementar exige convenção e prova do excedente no art. 416, parágrafo único.

CC, arts. 472 a 480: diferencie distrato, denúncia/resilição permitida, cláusula resolutiva e resolução por inadimplemento ou onerosidade, aviso, investimentos e consequências. Duração longa, desequilíbrio alegado ou aumento ordinário de custo não geram revisão automática; art. 317 tem pressupostos próprios. Texto de saída/revisão precisa corresponder ao tipo e riscos alocados. Foro, CPC, art. 63 atual: exige pertinência e requisitos legais, ressalva favorável ao consumidor; não escolher cidade aleatória ou arbitrar todo consumo/adesão por cláusula padrão. Título executivo, CPC, arts. 783/784: obrigação certa/líquida/exigível e hipótese documental; duas testemunhas não são requisito universal de validade nem de todo título eletrônico, observado § 4º e integridade por provedor de assinatura. Não afirmar assinatura eletrônica/integridade só por haver PDF ou nome digitado.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, obtenha contrato assinado e todos aditivos/anexos, partes atuais e sucessões/cessões/poderes, cláusulas vigentes e alteração desejada/motivo, consenso ou base unilateral, datas/execução, valor/escopo e reflexos, garantidores/credores/terceiros, consumo/dados/regime especial e decisões faltantes. Não usar apenas a primeira minuta como base, repetir parte já substituída ou exigir assinatura de todo antigo signatário sem examinar quem é titular/representante hoje.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, diferencie mera alteração, consolidação e novação. Novação está nos arts. 360 a 367, exige ânimo expresso ou tácito inequívoco e requisitos; art. 462 é contrato preliminar, não novação objetiva. Mudança substancial não prova novação por si. Examine efeitos em acessórios/garantias/fiador/terceiros e anuências, inclusive arts. 364 a 366; declaração de ratificação genérica não conserva garantia que a lei extingue sem consentimento necessário. Art. 317/revisão e 478 a 480 têm pressupostos próprios, não todo aumento é reequilíbrio devido.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_contratual>, identifique redação vigente de cada cláusula, mudança e efeito em cascata de preço/prazo/aceite/responsabilidade, escolha de vigência e transição, quitação de passado se efetivamente desejada e alcance. Não presumir quitação, novação, renúncia ou retroagir assinatura para simular ato ocorrido. Número de três aditivos não é limite legal nem causa automática de novo contrato; consolidação depende de utilidade e efeitos preservados.
4. EXPOSIÇÃO ESTRUTURADA: redija título e identificação do contrato/versões, partes atuais, considerandos de fatos provados, objeto do aditivo, cláusula vigente versus nova redação em quadro de revisão e texto final limpo, inclusões/supressões/remissões e anexos, marco de cada efeito, ratificação residual compatível e formalidades/assinaturas/anuências necessárias. Texto não pode transfigurar operação proibida por lei nem ratificar vício insanável. Regime público: examine lei de regência/transição, justificativa/competência/formalização, publicidade e apostilamento; Lei 14.133, arts. 124 a 136, distingue alterações unilaterais/consensuais, limite de vinte e cinco por cento e exceção de cinquenta para acréscimos de reforma nos termos do art. 125, não teto de toda mudança em qualquer contrato. Art. 136 admite apostila em hipóteses próprias; nem todo reajuste exige aditivo, nem qualquer reajuste pode ignorar limites/regime. Contrato público exige análise especializada dos demais dispositivos pertinentes antes de ato dependente.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira cadeia de versões e partes, redações/numeração, consenso/base da alteração, reflexos/garantias/anuências, vigências separadas e fatos, formalidades/publicidade/registros e pendências. Dê instruções de revisão/assinatura do estágio sem afirmar ato já realizado ou preservar por frase direitos de terceiro não anuente.

## Dicas

• Art. 462 trata de contrato preliminar; novação exige os arts. 360 a 367 e ânimo inequívoco.
• Ratificação não afasta consentimento ou efeito legal sobre garantia/fiador.
• Use cadeia completa de versões e partes atuais, sem colher automaticamente assinatura de quem saiu da relação.
• Três aditivos não obrigam novo contrato; consolidação deve preservar efeitos e direitos pertinentes.
• Lei 14.133 não limita toda alteração a 25%; verifique hipótese, reforma, consenso, formalização e apostila.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
