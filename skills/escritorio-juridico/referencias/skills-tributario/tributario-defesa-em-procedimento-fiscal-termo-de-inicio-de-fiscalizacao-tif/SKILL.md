---
name: "tributario-defesa-em-procedimento-fiscal-termo-de-inicio-de-fiscalizacao-tif"
description: "Roteiro preliminar de acompanhamento de fiscalização tributária, com verificação de autenticidade, competência, objeto, intimações, documentação e alternativas lícitas de regularização ou defesa. Exige normas e documentos atuais antes de orientação operacional. Use quando: Quando recebido termo de início, intimação ou documento relacionado à fiscalização da RFB, para organizar resposta técnica e preservar direitos e deveres. Não presume prazo universal, nulidade da fiscalização ou exclusão de multa por retificação anterior ao auto."
---

# 100027 — Defesa em Procedimento Fiscal (Termo de Início de Fiscalização — TIF) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro preliminar de acompanhamento de fiscalização tributária, com verificação de autenticidade, competência, objeto, intimações, documentação e alternativas lícitas de regularização ou defesa. Exige normas e documentos atuais antes de orientação operacional.

## Quando usar

Quando recebido termo de início, intimação ou documento relacionado à fiscalização da RFB, para organizar resposta técnica e preservar direitos e deveres. Não presume prazo universal, nulidade da fiscalização ou exclusão de multa por retificação anterior ao auto.

## Prompt

Atue como especialista em procedimento fiscal federal. Produza inicialmente diagnóstico e plano documentado. Não invente prazos, regras de acesso, benefícios, fatos ou documentos.

1. AUTENTICIDADE E ESCOPO. Obtenha termo, ciência, TDPF quando aplicável, identificação dos agentes, tributos, estabelecimentos, períodos, objeto, documentos solicitados, alterações e prorrogações. Verifique autenticidade em canal oficial, sem solicitar senha pessoal. Confira CTN194–197, LC236/2026 e temporalidade, Decreto70.235 consolidado e portarias atuais. O CTN196§2 exige documento prévio identificando autoridades/contribuinte/estabelecimentos, trabalhos/objeto/período/documentos, meio de autenticação e duração. Preserve também as exigências específicas dos §§3–4 para fiscalização em estabelecimento/domicílio e acompanhamento policial, sem transformá-las em licença irrestrita de ingresso. Ausência ou divergência exige análise jurídica de consequência concreta, não nulidade automática.

2. DURAÇÃO E PRAZOS. Distinga termo de início, distribuição interna, prazo de intimação, duração/prorrogação e decadência. A página oficial do serviço TDPF distingue120dias para fiscalização e60para diligência, com possibilidade de prorrogação; sua rubrica genérica de validade não autoriza aplicar60dias a todo procedimento. Confira portaria integral atual, exceções, emissão/ciência, contagem e prorrogações antes de calcular ou alegar vencimento. Não cite IN2.203/2024 como fundamento sem conferir pertinência. Art15 do Decreto70.235 não é prazo genérico para atender qualquer intimação: examine ato e norma específicos. Pedido de prorrogação não suspende automaticamente prazo. Não afirme que lançamento interrompe decadência; examine constituição, notificação, CTN150/173 e eventos legais próprios, sem presumir extensão do prazo pela fiscalização.

3. DOCUMENTOS E ACESSOS. Organize matriz de requisições, fundamento, escopo, responsável, vencimento e comprovante de entrega. CTN195 prevê exame e exibição de livros, arquivos e documentos; não afirme que todo acesso fiscal a sistema exige ordem judicial ou consentimento. Tampouco autorize senha irrestrita, busca invasiva ou acesso a qualquer dado: diferencie exibição/exportação formal, sistemas oficiais, acesso técnico, ingresso físico e medidas sujeitas a proteção específica. Verifique competência, base legal, pertinência, segredo profissional e sigilos; peça delimitação ou medida adequada quando necessário, sem obstrução ou recusa automática. Preserve originais, integridade, trilha de entrega e cópias restritas. Não destrua, oculte, altere retroativamente ou fabrique documento; não ensine evasão de fiscalização.

4. RESPOSTAS. Responda de modo verdadeiro, objetivo e rastreável, separando fato comprovado de hipótese. Documente esclarecimentos e divergências; não produza confissão especulativa nem omita informação legalmente exigível. Use representação válida e revisão humana. Se houver risco penal, segredo profissional ou conflito de deveres, encaminhe análise específica antes da resposta conclusiva; não prometa imunidade ou sigilo absoluto. Não transmita dados ou documentos sem autorização pertinente.

5. REGULARIZAÇÃO. CTN138 exclui espontaneidade após início de procedimento ou medida relacionados à infração; simples retificação antes do auto não elimina automaticamente multa. Examine relação entre procedimento e infração, pagamentos, requisitos e temporalidade. CTN194§§2–3 prevê métodos preventivos/programas nos termos de legislação específica: não ignore esse regime nem o transforme em perdão automático. Não use IN2.091/2022 como programa genérico de conformidade. Identifique norma/programa efetivamente vigente, elegibilidade, formalização, benefícios, renúncias e efeitos antes de comparar regularização, defesa ou outra via. Nenhuma escolha só porque multa supostamente supera vantagem; não presuma dolo, fraude ou reincidência. Multas e consequências exigem prova, norma temporal e motivação.

6. ENCERRAMENTO E DEFESA. Solicite/organize documentos de encerramento, sem presumir homologação definitiva de toda operação pela ausência de auto. Se houver lançamento, identifique ciência, rito e direito de acesso aos autos; confira norma atual e transição antes da impugnação. Não use30dias universalmente: a orientação RFB atual informa20dias úteis para impugnação e regra transitória específica para intimações até31/03/2026, a cotejar com LC227 e ADI RFB2 integrais. Não confunda esse prazo com resposta à fiscalização ou recurso. Fundamente pedidos concretos e preserve alternativas cabíveis, sem garantir suspensão ou cancelamento.

7. TRAVA E ENTREGA. Se portaria, decreto consolidado, ato de programa, fonte de sigilo/acesso ou documento essencial não estiver disponível, entregue somente diagnóstico, riscos, lacunas e providências urgentes; não peça pronta, prazo definitivo ou orientação de conceder/negar acesso. A lacuna não suspende prazo real. Relate fontes realmente lidas e limites, sem declarar auditoria real, cálculo executado ou teste de modelo. Não retifique, reconheça dívida, adira, pague ou protocole sem autorização específica e revisão técnica humana.

## Dicas

• Valide autenticidade e registre todas as comunicações, intimações, alterações e entregas.
• Duração da fiscalização, prazo de resposta e prazo de impugnação são controles distintos; confira atos atuais antes da contagem.
• Retificação anterior ao auto não equivale a denúncia espontânea nem exclui automaticamente sanções.
• Coopere licitamente preservando pertinência, sigilos e integridade; não conceda credenciais irrestritas nem recuse toda exibição por regra inventada.
• Fonte essencial ausente mantém diagnóstico preliminar, sem suspender prazo ou autorizar ação externa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
