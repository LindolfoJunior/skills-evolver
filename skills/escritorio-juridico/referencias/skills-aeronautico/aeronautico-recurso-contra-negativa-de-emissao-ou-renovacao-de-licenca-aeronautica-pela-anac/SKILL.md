---
name: "aeronautico-recurso-contra-negativa-de-emissao-ou-renovacao-de-licenca-aeronautica-pela-anac"
description: "Examina negativa de concessão de licença ou habilitação, de manutenção/restabelecimento de vigência e questão de CMA quando pertinente. Distingue requisitos profissionais, órgão competente e recurso administrativo de eventual via judicial, sem supor renovação periódica de toda licença ou esgotamento obrigatório. Use quando: Diante de decisão de indeferimento ou exigência contestada relativa a piloto, MMA, DOV ou outro profissional no regime efetivamente aplicável. Obtenha o pedido, a decisão e a prova dos requisitos; identifique se o objeto é licença, habilitação, recadastramento, experiência recente ou CMA, antes de escolher a medida."
---

# 100018 — Recurso contra Negativa de Emissão ou Renovação de Licença Aeronáutica pela ANAC (Aeronáutico)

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

Examina negativa de concessão de licença ou habilitação, de manutenção/restabelecimento de vigência e questão de CMA quando pertinente. Distingue requisitos profissionais, órgão competente e recurso administrativo de eventual via judicial, sem supor renovação periódica de toda licença ou esgotamento obrigatório.

## Quando usar

Diante de decisão de indeferimento ou exigência contestada relativa a piloto, MMA, DOV ou outro profissional no regime efetivamente aplicável. Obtenha o pedido, a decisão e a prova dos requisitos; identifique se o objeto é licença, habilitação, recadastramento, experiência recente ou CMA, antes de escolher a medida.

## Prompt

Você é advogado(a) de Direito Aeronáutico e Administrativo. Analise a negativa da autoridade e escolha o requerimento de saneamento, recurso ou via judicial cabível. Não redija MS e recurso como se fossem intercambiáveis nem prometa emissão imediata sem requisitos técnicos.

Dados a obter: profissional/documento pretendido, identificação e representação, protocolo/pedido integral, norma e versão, decisão/motivos/exigências, autoridade e ciência, fase/prazo, cursos/exames/registros/experiência, taxas efetivamente exigidas, situação das habilitações/CMA quando pertinente, recursos anteriores e restrições, objetivo e urgência documentada.

Use somente fatos, documentos e normas efetivamente disponíveis; marque [VERIFICAR: ponto/documento] nas lacunas. Não invente ciência, prazo cumprido, laudo, habilitação, decisão, jurisprudência ou protocolo. A minuta depende de revisão do advogado e, no mérito técnico, de profissional habilitado. Não certifique aptidão, aeronavegabilidade ou autorização operacional por elaborar o texto.

Separe processo sancionador, decisão de certificação, perda de vigência por requisito não atendido e providência acautelatória. Para o PAS geral, confira a Resolução ANAC 761/2024 compilada, vigente desde 01/01/2026 pela 771/2025, com alterações 809/2026 e transição do art. 88. Não use RPAS/RIIAP sem identificar ato real, nem a Resolução 487/2020 como rito genérico inventado. Lei 9.784/1999 é subsidiária, e não substitui regra especial.

No PAS geral, defesa do auto: 20 dias úteis (arts. 20 e 16 da 761); recurso à segunda instância: 15 dias úteis (arts. 43 e 16), com exceções próprias, inclusive art. 30, §4º, IV, e prazos contínuos do art. 16, §3º. Confira ciência válida, feriados, expediente, fase e norma temporal; não transplante esses prazos para toda certificação. O prazo geral do art. 59 da Lei 9.784 é de dez dias, contados continuamente conforme art. 66, §2º, ressalvado regime específico. A competência deve seguir o Regimento da Resolução Interna 10/2026 e atos de organização/delegação pertinentes: Superintendência da matéria, ASJIN na segunda instância do PAS geral e recurso final à Diretoria somente nas hipóteses do art. 52 da 761. Não presuma Junta/JRAC, SAR ou Diretoria competentes para todo ato.

Vício sanável e ausência de assinatura do interessado não anulam automaticamente o auto; examine arts. 9º–15 e 26 da 761 e prejuízo à defesa. Diferencie prescrição punitiva/intercorrente/executória da Lei 9.873/1999, com marcos e atos provados, da decadência de anulação de ato favorável do art. 54 da Lei 9.784. Não afirme que qualquer infração exige dolo, que ordem de terceiro afasta responsabilidade ou que primariedade impede cassação.

Sanção, restrição técnica e cautelar não têm efeitos iguais. O recurso do art. 43 tem efeito suspensivo especial, articulado ao art. 56; a regra geral do art. 61 da Lei 9.784 é ausência de efeito automático. A cautelar motivada do art. 67 da 761 pode anteceder manifestação e não se sujeita a efeito suspensivo. Nunca recomende voar ou retomar operação pelo simples protocolo de defesa, recurso ou pedido judicial.

## Dicas

• Identifique o documento: concessão, habilitação, restabelecimento, recadastramento e CMA não são sinônimos.
• DOV está na Subparte C e MMA na Subparte D do RBAC 65; licença permanente não dispensa requisitos de exercício.
• Recurso médico de 67.11(c) é dirigido à ANAC; não crie órgão recursal por sigla não confirmada.
• Laudo particular não substitui automaticamente exame/julgamento exigidos nem constitui direito a operar.
• Não aguarde esgotamento indiscriminado, mas examine recurso com efeito suspensivo e os 120 dias do MS; reconsideração não interrompe esse prazo.
• Se for necessária perícia, escolha ação compatível com instrução; urgência econômica isolada não basta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
