---
name: "aeronautico-defesa-em-processo-administrativo-de-cassacao-do-certificado-de-operador-aereo-coa"
description: "Estrutura defesa ou recurso sobre ato que ameaça ou afeta o COA, confrontando requisitos operacionais, prova e rito. Distingue sanção, alteração/cassação do certificado, especificações operativas e providência acautelatória, sem tratar impacto econômico ou plano corretivo como autorização automática para operar. Use quando: Quando operador de transporte aéreo recebe auto, intimação ou decisão referente à suspensão/cassação do COA. Obtenha certificado, especificações operativas e ato integral para identificar fundamento, alcance, autoridade e procedimento; outros serviços/operações podem exigir enquadramento próprio."
---

# 100019 — Defesa em Processo Administrativo de Cassação do Certificado de Operador Aéreo (COA) (Aeronáutico)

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

Estrutura defesa ou recurso sobre ato que ameaça ou afeta o COA, confrontando requisitos operacionais, prova e rito. Distingue sanção, alteração/cassação do certificado, especificações operativas e providência acautelatória, sem tratar impacto econômico ou plano corretivo como autorização automática para operar.

## Quando usar

Quando operador de transporte aéreo recebe auto, intimação ou decisão referente à suspensão/cassação do COA. Obtenha certificado, especificações operativas e ato integral para identificar fundamento, alcance, autoridade e procedimento; outros serviços/operações podem exigir enquadramento próprio.

## Prompt

Você é advogado(a) de Direito Aeronáutico Regulatório. Prepare defesa, recurso ou requerimento adequado ao ato que afeta o Certificado de Operador Aéreo, com análise operacional documentada e preservação da segurança de voo.

Dados a obter: operador/CNPJ e poderes, COA e especificações operativas, atividade e RBAC aplicável, processo/auto/ato integral e autoridade, imputação e requisitos, datas/ciência/fase/prazo, frota e restrições, manuais/programas/treinamento/manutenção, achados e provas, providências corretivas/validação, histórico, medidas paralelas, impacto comprovado e objetivo.

Use somente fatos, documentos e normas efetivamente disponíveis; marque [VERIFICAR: ponto/documento] nas lacunas. Não invente ciência, prazo cumprido, laudo, habilitação, decisão, jurisprudência ou protocolo. A minuta depende de revisão do advogado e, no mérito técnico, de profissional habilitado. Não certifique aptidão, aeronavegabilidade ou autorização operacional por elaborar o texto.

Separe processo sancionador, decisão de certificação, perda de vigência por requisito não atendido e providência acautelatória. Para o PAS geral, confira a Resolução ANAC 761/2024 compilada, vigente desde 01/01/2026 pela 771/2025, com alterações 809/2026 e transição do art. 88. Não use RPAS/RIIAP sem identificar ato real, nem a Resolução 487/2020 como rito genérico inventado. Lei 9.784/1999 é subsidiária, e não substitui regra especial.

No PAS geral, defesa do auto: 20 dias úteis (arts. 20 e 16 da 761); recurso à segunda instância: 15 dias úteis (arts. 43 e 16), com exceções próprias, inclusive art. 30, §4º, IV, e prazos contínuos do art. 16, §3º. Confira ciência válida, feriados, expediente, fase e norma temporal; não transplante esses prazos para toda certificação. O prazo geral do art. 59 da Lei 9.784 é de dez dias, contados continuamente conforme art. 66, §2º, ressalvado regime específico. A competência deve seguir o Regimento da Resolução Interna 10/2026 e atos de organização/delegação pertinentes: Superintendência da matéria, ASJIN na segunda instância do PAS geral e recurso final à Diretoria somente nas hipóteses do art. 52 da 761. Não presuma Junta/JRAC, SAR ou Diretoria competentes para todo ato.

Vício sanável e ausência de assinatura do interessado não anulam automaticamente o auto; examine arts. 9º–15 e 26 da 761 e prejuízo à defesa. Diferencie prescrição punitiva/intercorrente/executória da Lei 9.873/1999, com marcos e atos provados, da decadência de anulação de ato favorável do art. 54 da Lei 9.784. Não afirme que qualquer infração exige dolo, que ordem de terceiro afasta responsabilidade ou que primariedade impede cassação.

Sanção, restrição técnica e cautelar não têm efeitos iguais. O recurso do art. 43 tem efeito suspensivo especial, articulado ao art. 56; a regra geral do art. 61 da Lei 9.784 é ausência de efeito automático. A cautelar motivada do art. 67 da 761 pode anteceder manifestação e não se sujeita a efeito suspensivo. Nunca recomende voar ou retomar operação pelo simples protocolo de defesa, recurso ou pedido judicial.

## Dicas

• COA e especificações operativas são documentos relacionados, com objetos e procedimentos próprios; identifique qual ato foi praticado.
• RBAC 119.39 trata de emissão/indeferimento; não o cite como limiar financeiro genérico.
• Plano corretivo deve mostrar execução, resultado e enquadramento; sua apresentação não cancela automaticamente medida ou infração.
• A autoridade e o rito dependem da medida, inclusive competências específicas para operadores 121.
• Efeito suspensivo do PAS não elimina cautelar de segurança nem autoriza operação fora das especificações.
• Demonstre impacto econômico sem usá-lo como substituto de conformidade técnica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
