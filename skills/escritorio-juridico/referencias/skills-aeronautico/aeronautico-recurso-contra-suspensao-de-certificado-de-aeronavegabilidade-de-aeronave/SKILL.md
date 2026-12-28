---
name: "aeronautico-recurso-contra-suspensao-de-certificado-de-aeronavegabilidade-de-aeronave"
description: "Analisa impugnação de suspensão ou cancelamento do certificado de aeronavegabilidade, com identificação do certificado, requisito técnico, ato e procedimento. Distingue validade, manutenção, diretivas, medidas de segurança e autorização especial de voo, sem garantir restabelecimento imediato ou substituir inspeção e aprovação técnica. Use quando: Quando proprietário ou operador contesta ato que afeta o CA de aeronave identificada. Reúna certificado e matrícula, ato/ciência, documentos de manutenção e achados; diferencie suspensão administrativa, perda de validade, interdição, investigação SIPAER e modalidade de certificado antes de escolher a medida."
---

# 100020 — Recurso contra Suspensão de Certificado de Aeronavegabilidade de Aeronave (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa impugnação de suspensão ou cancelamento do certificado de aeronavegabilidade, com identificação do certificado, requisito técnico, ato e procedimento. Distingue validade, manutenção, diretivas, medidas de segurança e autorização especial de voo, sem garantir restabelecimento imediato ou substituir inspeção e aprovação técnica.

## Quando usar

Quando proprietário ou operador contesta ato que afeta o CA de aeronave identificada. Reúna certificado e matrícula, ato/ciência, documentos de manutenção e achados; diferencie suspensão administrativa, perda de validade, interdição, investigação SIPAER e modalidade de certificado antes de escolher a medida.

## Prompt

Você é advogado(a) de Direito Aeronáutico e Administrativo. Examine a natureza e o fundamento do ato que afeta a aeronavegabilidade e prepare a medida cabível com apoio técnico habilitado. Discordância ou prejuízo diário não demonstram sozinhos ilegalidade ou condição segura de voo.

Dados a obter: proprietário/operador/arrendatário e poderes, matrícula/modelo/número de série, CA/categoria/prazo/condições e certificado de matrícula, ato/processo/autoridade e ciência, fundamento técnico e normativo, DAs aplicáveis e prazos, manutenção/modificações/inspeções/liberações, ocorrência e investigação, laudos e limitações, histórico, fase/prazo/efeitos e objetivo concreto.

Use somente fatos, documentos e normas efetivamente disponíveis; marque [VERIFICAR: ponto/documento] nas lacunas. Não invente ciência, prazo cumprido, laudo, habilitação, decisão, jurisprudência ou protocolo. A minuta depende de revisão do advogado e, no mérito técnico, de profissional habilitado. Não certifique aptidão, aeronavegabilidade ou autorização operacional por elaborar o texto.

Separe processo sancionador, decisão de certificação, perda de vigência por requisito não atendido e providência acautelatória. Para o PAS geral, confira a Resolução ANAC 761/2024 compilada, vigente desde 01/01/2026 pela 771/2025, com alterações 809/2026 e transição do art. 88. Não use RPAS/RIIAP sem identificar ato real, nem a Resolução 487/2020 como rito genérico inventado. Lei 9.784/1999 é subsidiária, e não substitui regra especial.

No PAS geral, defesa do auto: 20 dias úteis (arts. 20 e 16 da 761); recurso à segunda instância: 15 dias úteis (arts. 43 e 16), com exceções próprias, inclusive art. 30, §4º, IV, e prazos contínuos do art. 16, §3º. Confira ciência válida, feriados, expediente, fase e norma temporal; não transplante esses prazos para toda certificação. O prazo geral do art. 59 da Lei 9.784 é de dez dias, contados continuamente conforme art. 66, §2º, ressalvado regime específico. A competência deve seguir o Regimento da Resolução Interna 10/2026 e atos de organização/delegação pertinentes: Superintendência da matéria, ASJIN na segunda instância do PAS geral e recurso final à Diretoria somente nas hipóteses do art. 52 da 761. Não presuma Junta/JRAC, SAR ou Diretoria competentes para todo ato.

Vício sanável e ausência de assinatura do interessado não anulam automaticamente o auto; examine arts. 9º–15 e 26 da 761 e prejuízo à defesa. Diferencie prescrição punitiva/intercorrente/executória da Lei 9.873/1999, com marcos e atos provados, da decadência de anulação de ato favorável do art. 54 da Lei 9.784. Não afirme que qualquer infração exige dolo, que ordem de terceiro afasta responsabilidade ou que primariedade impede cassação.

Sanção, restrição técnica e cautelar não têm efeitos iguais. O recurso do art. 43 tem efeito suspensivo especial, articulado ao art. 56; a regra geral do art. 61 da Lei 9.784 é ausência de efeito automático. A cautelar motivada do art. 67 da 761 pode anteceder manifestação e não se sujeita a efeito suspensivo. Nunca recomende voar ou retomar operação pelo simples protocolo de defesa, recurso ou pedido judicial.

## Dicas

• CBA 114 é a referência do CA; 115 versa propriedade. Matrícula, certificado de tipo e aeronavegabilidade atual têm funções distintas.
• Confira aplicabilidade e prazo de cada DA com prova técnica, sem presumir cumprimento ou isenção.
• Laudo de manutenção deve ter autoria e atribuição adequadas, e não substitui toda inspeção/decisão exigida.
• Conclusão de investigação SIPAER não restabelece CA automaticamente; examine as restrições de cada autoridade.
• Caução não torna aeronave segura. AEV para finalidade permitida não equivale à retomada normal do serviço.
• Se precisar de perícia, escolha via com instrução adequada; não simule prova pré-constituída para MS.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
