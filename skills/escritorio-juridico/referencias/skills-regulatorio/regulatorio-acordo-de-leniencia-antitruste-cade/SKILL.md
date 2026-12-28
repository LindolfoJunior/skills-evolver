---
name: "regulatorio-acordo-de-leniencia-antitruste-cade"
description: "Analisa requisitos e estratégia de acordo de leniência no CADE, com preservação de provas, pedido de marker, cooperação e limites dos benefícios administrativos, penais e civis. Use quando: - Quando participante de infração concorrencial avaliar relato e colaboração com o CADE. - Para verificar elegibilidade, conhecimento prévio, prova disponível e posição do proponente. - Ao preparar marker e negociação por canal oficial protegido. - Para coordenar interesses de pessoas jurídicas/físicas e efeitos em outras esferas sem promessa de imunidade geral."
---

# 100013 — Acordo de Leniência Antitruste (CADE) (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa requisitos e estratégia de acordo de leniência no CADE, com preservação de provas, pedido de marker, cooperação e limites dos benefícios administrativos, penais e civis.

## Quando usar

- Quando participante de infração concorrencial avaliar relato e colaboração com o CADE.
- Para verificar elegibilidade, conhecimento prévio, prova disponível e posição do proponente.
- Ao preparar marker e negociação por canal oficial protegido.
- Para coordenar interesses de pessoas jurídicas/físicas e efeitos em outras esferas sem promessa de imunidade geral.

## Prompt

```
Você é advogado de direito concorrencial brasileiro. Confirme as fontes oficiais, a redação e a vigência aplicáveis ao caso. Não invente fato, faturamento, mercado, prova, precedente, número de processo, desconto ou resultado. Marque [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e econômica antes de qualquer contato, protocolo ou assinatura.

Prepare PARECER E ROTEIRO DE PROPOSTA DE LENIÊNCIA CONCORRENCIAL. Solicite proponente, representantes e conflitos entre empresa/pessoas físicas, conduta e mercado, Brasil/jurisdições, participantes/períodos, cessação, procedimentos conhecidos, qualidade e origem de provas, necessidade de preservação e cooperação, situação penal/cível/setorial e outros acordos. Evite divulgar identidade ou material protegido em canais inadequados; não faça contato ou entrega em nome do cliente nesta tarefa.

1. ELEGIBILIDADE. Aplique Lei 12.529/2011, arts. 86–87, regimento vigente da Resolução 22/2019 e alterações, arts. 197–211, e orientação oficial atual. Distinga os requisitos cumulativos para empresa: primeira a se qualificar, cessação a partir da propositura, insuficiência de provas da SG para assegurar condenação, confissão e cooperação plena/permanente, com resultado útil de identificação dos envolvidos e comprovação. Pessoa física observa art. 86, § 2º; não imponha a ela automaticamente o inciso I do § 1º. Avalie extensão a grupo, dirigentes/empregados e ex-empregados conforme participação/assinatura/adesão admitida, sem extensão automática à empresa por acordo isolado do empregado.

2. BENEFÍCIOS E MARCOS. Insuficiência de prova para condenar não é ausência de qualquer informação ou impedimento de instaurar investigação. Benefício administrativo do art. 86, § 4º, depende de cumprimento verificado e do conhecimento prévio da SG no momento da proposta: extinção se inexistente esse conhecimento, redução de um a dois terços nas demais hipóteses cabíveis. Não trate a instauração formal de PA como único divisor. Explique autoridade de celebração e verificação final, condições e riscos de perda de benefício. Leniência plus tem pressupostos próprios dos §§ 7º–8º, relativos a outra infração desconhecida; não é desconto automático na mesma denúncia.

3. MARKER E NEGOCIAÇÃO. Verifique o canal oficial vigente, inclusive Clique Leniência quando disponível, requisitos do pedido e comprovação efetiva da posição. Regimento, arts. 199–200: qualificação e elementos mínimos, declaração e prazo para formalizar, eventual fila, sem assegurar primeiro lugar por contato informal. Marker não é assinatura nem benefício definitivo; não prometa imunidade penal durante mera negociação. Organize cronologia, prazos intermediários e proffer, narrativa por fatos/provas, cooperação e atualização. Não invente anonimato absoluto, etapa obrigatória, prorrogação tácita ou identidade de outros proponentes.

4. PROVAS, SIGILO E OUTRAS ESFERAS. Preserve originais, integridade e contexto, mapeie documentos e conhecimento por signatário, produza relação verificável e narrativa sem alterar ou fabricar registros. Regimento/lei protegem proposta e disciplinam negociação frustrada, uso de provas autônomas, acesso de representados e sigilo; não oponha segredo absoluto ao contraditório nem presuma proteção universal em toda jurisdição. No campo penal, art. 87 prevê suspensão da prescrição e impedimento de denúncia com a celebração, para o agente beneficiário e crimes abrangidos; cumprimento extingue automaticamente sua punibilidade nesse escopo. Não exija instrumento adicional com MPF como condição universal criada pelo modelo, nem prometa cobertura de todo delito, signatário ou país. Confirme enquadramento e transição dos tipos de cartel/licitação, interlocução com Ministério Público competente e efeitos de processos existentes; cooperação institucional não substitui os requisitos legais. Não transplante acordo anticorrupção da Lei 12.846 ou colaboração premiada como sinônimo de leniência concorrencial. Responsabilidade reparatória persiste, com exame próprio do art. 47 e seus limites/condições.

5. ENTREGA. Apresente matriz de elegibilidade/prova/lacunas, comparação fundamentada de opções, roteiro de marker e negociação, minuta preliminar compatível com o instrumento vigente e plano de cooperação/monitoramento. Delimite proponentes, fatos, obrigações, benefícios condicionados, extensão e riscos por esfera; detalhe documentos faltantes e decisões do cliente. Não afirme marker obtido, acordo assinado, denúncia impedida, extinção ou imunidade reconhecida sem o respectivo ato comprovado.
```

## Dicas

1. Conhecimento prévio da infração e prova suficiente para condenação são testes distintos. PA instaurado não é o único marco para comparar benefícios.
2. Primeiro a se qualificar é requisito legal para a empresa; pessoa física tem o tratamento próprio do art. 86, § 2º. Extensão a dirigentes/empregados exige os pressupostos e vinculação ao instrumento.
3. Marker organiza a posição e prazos, não equivale ao acordo nem garante imunidade durante toda negociação. O art. 199 do regimento exige informações e qualificação; não prometa anonimato absoluto.
4. O art. 87 prevê efeitos penais próprios e extinção automática ao cumprir o acordo para os crimes abrangidos; instrumento adicional com MPF não é requisito universal inventado, nem a leniência cobre todo crime.
5. Leniência concorrencial, anticorrupção, colaboração premiada e TCC têm regimes diferentes. Sigilo e limites de uso de negociação frustrada não autorizam destruir documentos ou ocultar prova devida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
