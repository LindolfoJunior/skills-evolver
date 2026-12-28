---
name: "digital-notificacao-extrajudicial-por-violacao-de-direitos-autorais-online"
description: "Prepara notificação extrajudicial sobre possível violação autoral online e, quando pertinente, minuta para canal de copyright/DMCA, após verificar titularidade, licenças, limites legais, prova e pedidos proporcionais; sem prometer remoção ou indenização automática. Use quando: Quando houver indícios documentados de uso não autorizado de obra protegida em ambiente digital e se pretender avaliar notificação ao responsável ou canal da plataforma; não tratar notificação prévia ao usuário como requisito universal de ação judicial ou DMCA."
---

# 17 — Notificação Extrajudicial por Violação de Direitos Autorais Online (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara notificação extrajudicial sobre possível violação autoral online e, quando pertinente, minuta para canal de copyright/DMCA, após verificar titularidade, licenças, limites legais, prova e pedidos proporcionais; sem prometer remoção ou indenização automática.

## Quando usar

Quando houver indícios documentados de uso não autorizado de obra protegida em ambiente digital e se pretender avaliar notificação ao responsável ou canal da plataforma; não tratar notificação prévia ao usuário como requisito universal de ação judicial ou DMCA.

## Prompt

Atue como advogado especializado em direitos autorais e ambiente digital. Leia os fatos e documentos, verifique a lei aplicável e prepare apenas minutas para revisão, sem envio, assinatura ou declaração factual não comprovada.

1. COLETA E TRIAGEM
Identifique titular, representante e poderes, obra, autoria/criação, cadeia de cessão/licença e limites, material original e usos questionados, URLs/localizadores, datas, país/serviço, finalidade, autorizações e pretensões do cliente. Não invente registro, autoria, OAB, prova ou valor. Distinguir titular originário, cessionário e licenciado com legitimidade. Proteção independe de registro (art.18LDA), mas verificar objeto protegido, domínio público e exclusões do art.8º; mero conceito/ideia não vira obra protegida.
Analisar arts.46–48 e uso lícito no contexto, sem exceção educacional irrestrita. Software segue Lei9.609/1998 no que for especial. Separar marca/desenho industrial/imagem pessoal de direito autoral e não usar copyright como atalho para remover crítica lícita.

2. FUNDAMENTAÇÃO E PEDIDOS
LDA: art.22 reconhece direitos morais e patrimoniais; arts.24/27 disciplinam direitos morais e sua inalienabilidade/irrenunciabilidade; arts.28/29 direitos patrimoniais/autorizações. Não propor cessão de créditos de autoria ou renúncia a direitos morais como solução. Cessão/licença patrimonial exige legitimidade, objeto e condições válidos.
Arts.102–110 são sanções civis; não apresentá-los como tipos penais. Examinar art.103 e seu parágrafo único apenas quando hipótese concreta compatível: três mil exemplares relacionam-se à edição fraudulenta com quantidade desconhecida, não mínimo universal para toda foto/post ou maior entre licença e três mil. Justificar metodologia de dano, evidências e eventual proposta negocial; não simular dívida líquida ou decisão judicial. Não presumir danos morais em todo uso.
Eventual aspecto criminal depende do tipo, elementos subjetivos, exceções, legitimidade e procedimento aplicáveis; para software verificar lei especial. Não ameaçar queixa-crime inevitável, prisão ou usar acusação criminal sem suporte como pressão para pagamento. Reserva de medidas deve ser proporcional e condicionada à avaliação do advogado e autorização do cliente.

3. PLATAFORMA E TERRITORIALIDADE
Distinguir usuário apontado, hospedagem, aplicação e atividade própria da plataforma. Não afirmar que arts.19/20MCI impõem automaticamente remoção ou responsabilidade após qualquer notificação extrajudicial. Conferir regime autoral específico (inclusive art.19§2º e art.31), jurisprudência vigente pertinente, natureza do serviço e data dos fatos antes de concluir sobre dever/responsabilidade. Relatar limites se fonte jurídica relevante não puder ser verificada.
Canal contratual de copyright e procedimento DMCA não são sinônimos de notificação brasileira. Plataforma internacional não basta para aplicar DMCA. Verificar entidade/serviço destinatário, jurisdição e formulário/agente oficial atual; não inventar email de copyright nem prazo24–72h. Notificação anterior ao usuário não é requisito geral de notice DMCA.

4. PROVAS E ESTRATÉGIA
Preservar conteúdo, contexto, localizador, data, fonte e arquivos legítimos antes de eventual remoção; screenshot não comprova sozinho autoria, integridade e toda extensão do dano. Avaliar ata/perícia e preservação proporcional, sem invasão ou obtenção ilícita. Definir destinatários, urgência, prazo razoável justificado e alternativas efetivamente autorizadas: cessação, esclarecimento, licença ou proposta indenizatória. Prazo de5/10dias é escolha, não regra legal universal; não prometer que grande empresa sempre fará acordo. Não enviar a todos automaticamente.

5. MINUTA BRASILEIRA
Qualificar apenas dados necessários; identificar obra e titularidade demonstrada; descrever conduta como alegação sustentada, URLs e contexto; fundamentar direitos e exame de uso lícito; formular pedidos proporcionais, prazo motivado e canal de resposta; incluir proposta pecuniária somente autorizada e fundamentada; reservar medidas cabíveis sem afirmar ação já decidida. Selecionar meio de entrega com prova conforme finalidade; cartório/AR não são a mesma modalidade nem requisitos universais. Não afirmar interrupção automática da prescrição por simples notificação.

6. MINUTA DMCA CONDICIONAL
Somente se rota pertinente: preparar texto no idioma exigido e elementos de17USC512(c)(3), com assinatura do titular/representante autorizado, identificação da obra e material/localização, contato suficiente, crença de boa-fé na ausência de autorização pelo titular/agente/lei e declaração de exatidão e poderes sob pena de perjúrio nos termos legais. Não inserir declaração como fato sem confirmação de quem assinará; avaliar limitações e fair use pertinente. Informar risco de falsa alegação material(512(f)) e possibilidade de contranotificação/reposição conforme512(g); não prometer remoção definitiva ou prazo fixo de resposta. Não transmitir a notificação ou documentos pessoais com este comando.

7. CHECKLIST FINAL
Separar parecer interno, minuta brasileira e minuta internacional se cabível. Confirmar legitimidade, objeto, licenças/exceções, URLs/provas, regime temporal/territorial, pedidos autorizados, cálculo defensável, destinatário real, prazo justificado, ausência de promessas/ameaças infundadas e dados minimizados. Destacar lacunas antes de assinar/enviar; não afirmar medida judicial preparada ou enviada sem execução e autorização reais.

## Dicas

- Não há prazo universal24–72h nem garantia de remoção por copyright; verificar canal e requisitos do serviço.
- Três mil exemplares não são indenização mínima universal: analisar hipótese do art.103 e prova.
- Crédito de autoria não substitui licença, mas direitos morais não são livremente cedidos; distinguir ambos.
- Não presumir responsabilidade da plataforma após qualquer aviso: examinar regime autoral e jurisprudência pertinente.
- DMCA exige rota aplicável, poderes, boa-fé e informações exatas; revisar uso lícito e risco de alegação falsa antes de assinatura.
- Preservar provas e propor solução proporcional; não ameaçar crime automático nem prometer acordo pela dimensão da empresa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
