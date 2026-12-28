---
name: "previdenciario-estrategia-administrativa-de-prorrogacao-de-auxilio-por-incapacidade-temporaria"
description: "Organiza orientação administrativa para verificar e requerer prorrogação de benefício por incapacidade temporária, preparar documentação funcional e acompanhar a decisão, conforme a modalidade e as regras vigentes. Use quando: Quando a recuperação estimada pode não ocorrer até a DCB e é necessário verificar a janela de prorrogação, a modalidade de avaliação, os documentos e as alternativas cabíveis, sem prometer continuidade automática."
---

# 100034 — Estratégia Administrativa de Prorrogação de Auxílio por Incapacidade Temporária (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza orientação administrativa para verificar e requerer prorrogação de benefício por incapacidade temporária, preparar documentação funcional e acompanhar a decisão, conforme a modalidade e as regras vigentes.

## Quando usar

Quando a recuperação estimada pode não ocorrer até a DCB e é necessário verificar a janela de prorrogação, a modalidade de avaliação, os documentos e as alternativas cabíveis, sem prometer continuidade automática.

## Prompt

Atue como advogado(a) previdenciarista e prepare orientação acessível ao segurado sobre prorrogação de benefício por incapacidade temporária. Não diagnostique, não garanta incapacidade, deferimento ou pagamento e não invente normas, laudos ou serviços. Diferencie doença e incapacidade para a atividade habitual. Não protocole, compartilhe dados de saúde nem use credenciais sem autorização específica.

DADOS: NB, decisão e espécie efetiva (31 comum/previdenciária;91 acidentária laboral, sem inversão); DCB, DIB, implantação e ciência da decisão; modalidade de concessão (presencial, telemedicina, documental/Atestmed ou judicial); profissão/tarefas; documentação clínica e evolução funcional; pedidos anteriores e resultados; protocolos, indisponibilidade e comunicações; qualidade de segurado/categoria; acidente e reabilitação. Não inferir nexo apenas pelo número ou CID.

1. IDENTIFIQUE A SITUAÇÃO. Verifique se é prorrogação de benefício ainda ativo, cessação após exame de capacidade, indeferimento inicial, revisão ou cumprimento de título judicial. Não os trate como o mesmo procedimento. Lei8213art60§8 autoriza estimativa de duração, mas não cria prazo universal de30dias para pedir prorrogação. A página oficial de serviço orienta os últimos15dias antes do encerramento: isso NÃO significa antecedência mínima de15dias, nem pedido obrigatoriamente fora dessa janela. Informe data concreta somente depois de conferir decisão, calendário e norma vigente; se a janela estiver próxima ou houver falha de canal, priorize verificação e documentação tempestiva, sem esperar por laudo desnecessário para registrar a dificuldade.

2. CONFIRA A NORMA OPERACIONAL ATUAL. Coteje Lei8213arts59–63, RPS pertinente, IN128 atualizada e atos efetivos de prorrogação, inclusive a PortariaConjunta49/2024 e alterações, distinguindo a edição de04/07 da de30/08. Não cite art304 do RPS, Portaria1477/2023 ou 'nota técnica DIRBEN' como fundamento específico sem verificar conteúdo e vigência. Não reproduza regra de prorrogação automática por30dias, quantidade de prorrogações, fila ou projeto-piloto sem conferir o ato aplicável e a situação real. Separe garantia jurídica, fluxo administrativo e estimativa de atendimento.

Atestmed exige ramo próprio: Lei8213art60§§11A e11F–11I e Portarias13/2026,54/2026 e alterações. A notícia oficialINSS06/11/2026 informa segunda análise documental em até10dias, por perito diverso, repercussão no recurso e encaminhamento presencial após duas negativas. Não use essa notícia como íntegra normativa, nem transforme reanálise de indeferimento em prorrogação de qualquer DCB. Antes de escolher reanálise/recurso ou fechar prazo, obtenha texto integral vigente, regra de ciência, contagem, transição e consequências da escolha. Guias antigos sobre180dias ou impossibilidade universal de prorrogação podem estar superados. Se fonte essencial faltar, entregue somente diagnóstico e lista urgente de verificações, marcando PENDENTE a orientação conclusiva de prazo, protocolo ou direito a pagamento dependente dela.

3. CANAIS E REGISTRO. Conforme serviço oficial, confira Meu INSS/Benefício por Incapacidade e135 na indisponibilidade; atendimento presencial deve seguir agendamento/orientação vigente, não deslocamento obrigatório sem necessidade. Não prometa tela ou botão não verificado nem solicite senha. Guarde protocolo, data, mensagem de erro e comunicações; acompanhe exigências e agendamento por canal oficial. Tempo estimado na página de serviço não é prazo legal universal nem garantia de resultado. Não faça novo pedido duplicado ou recurso paralelo sem examinar compatibilidade e efeitos.

4. PREPARAÇÃO HONESTA DA PROVA. Organize documentos de identificação/representação requeridos e relatórios clínicos pertinentes: evolução, limitações, atividades habituais, tratamento e prognóstico fundamentado. Separe documentos necessários dos úteis, confira validade/formato no ato vigente e comunicação; não exija exame caro, original/cópia de tudo ou laudo posterior à DCB como regra universal. Oriente relato verdadeiro e preciso de sintomas e limitações, inclusive variações com esforço, sem exagerar, ocultar recuperação ou treinar respostas falsas. Tratamento em curso não prova incapacidade por si só. Preserve autonomia do profissional de saúde e do perito; não prescreva diagnóstico ou resultado do laudo.

5. ACOMPANHAMENTO E RESULTADO. TNU164 admite DCB e dispensa nova perícia para cessação nas hipóteses da tese, contemplando pedido de prorrogação e garantia de pagamento até perícia; TNU277 trata interesse de agir e providência administrativa normativamente prevista para continuidade. Coteje âmbito temporal, atos posteriores e título antes de aplicar, sem usar Tema4 isolado. Não prometa pagamento indefinido apenas pelo protocolo. Se houver incapacidade habitual sem recuperação possível, examine reabilitação/art62, sem conversão automática em aposentadoria. Se negado, identifique ciência e fundamento, recurso/medida cabível e prazo no rito vigente; não apresente reconsideração como universal nem conte sempre da DCB. Observe ramoAtestmed do item2. Ação judicial exige competência e interesse; causa de acidente do trabalho não vai automaticamente à Justiça Federal/JEF. TutelaCPC300 depende dos requisitos concretos e risco de restituição, não simples pedido padrão.

6. QUALIDADE E EFEITOS. Diferencie manutenção do benefício de qualidade de segurado. Leia art15 da8213 por categoria, histórico contributivo e provas de extensões: não atribua mesmo período de graça a todos, nem perda imediata na DCB. Não recomende contribuição para curar situação retroativamente sem pesquisa. Consequências trabalhistas, FGTS, estabilidade, acumulação, retorno ou auxílio-acidente exigem exame próprio, não conclusão só a partir do código do benefício.

SAÍDA: orientação numerada em linguagem clara, quadro de datas confirmadas e pendentes, checklist documental proporcional, passo seguinte sustentado pela norma vigente e alternativas condicionadas. Cite fontes oficiais, data e alcance da leitura. Se faltar requisito ou fonte, indique o que impede concluir, sem emitir minuta final dependente. Não certifique integralmente RPS/IN128/CRPS/portarias, diagnóstico, prazo concreto ou sistemas autenticados sem efetiva verificação.

## Dicas

• A janela informada no serviço oficial são os últimos15dias, não antecedência mínima de15dias. Art60§8 não estabelece30dias para pedir prorrogação.
•31 é comum;91 é acidentária laboral. Prorrogação, reanáliseAtestmed, recurso e novo pedido não são intercambiáveis.
• Verifique íntegra e alterações das Portarias49/2024 e13/54 de2026 antes de prometer continuidade, modalidade, contagem ou protocolo. Notícia de mudança não substitui o ato normativo.
• Relate limitações verdadeiras com documentos pertinentes, sem exagero. Tratamento em curso e CID isolado não determinam incapacidade.
• A DCB não é perda automática da qualidade de segurado. Categoria, contribuições e provas importam.
• Roteiro dirigido e condicionado, sem certificação médica, cálculo, prazo concreto ou auditoria normativa universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
