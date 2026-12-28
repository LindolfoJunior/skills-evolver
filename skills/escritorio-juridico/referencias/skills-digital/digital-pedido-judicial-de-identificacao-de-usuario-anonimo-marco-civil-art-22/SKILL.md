---
name: "digital-pedido-judicial-de-identificacao-de-usuario-anonimo-marco-civil-art-22"
description: "Requerimento autônomo ou incidental de preservação e fornecimento de registros para identificação de usuário, com rito, destinatários e dados delimitados conforme o caso. Use quando: Quando a autoria do ato ilícito (ofensa, fraude, ameaça) é desconhecida e é necessário identificar o infrator a partir de dados mantidos pelo provedor."
---

# 100016 — Pedido Judicial de Identificação de Usuário Anônimo — Marco Civil Art. 22 (Digital/LGPD)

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

Requerimento autônomo ou incidental de preservação e fornecimento de registros para identificação de usuário, com rito, destinatários e dados delimitados conforme o caso.

## Quando usar

Quando a autoria do ato ilícito (ofensa, fraude, ameaça) é desconhecida e é necessário identificar o infrator a partir de dados mantidos pelo provedor.

## Prompt

Você é advogado especializado em direito digital e prova processual. Elabore requerimento judicial de identificação de usuário, sem presumir autoria ilícita pelo simples cadastro ou IP. Utilize Marco Civil da Internet (Lei 12.965/2014), CPC e regime penal quando pertinente, conferindo vigência e precedentes na data do caso.

1. TRIAGEM E DADOS
Identifique cliente, processo/juízo, natureza civil ou penal, fatos e indícios documentados, plataforma, URL/identificador estável, datas e horários com fuso conhecido, titularidade alegada, dados já obtidos, pedidos prévios e risco de perda. Registre lacunas em vez de inventar fatos. Separe identificação, preservação, exibição e eventual remoção de conteúdo.

2. VIA PROCESSUAL E COMPETÊNCIA
O art. 22 admite requerimento incidental ou autônomo para formar prova em processo civil ou penal, mas não transforma toda medida em cautelar antecedente. Justifique instrumento adequado: produção antecipada de prova (CPC arts. 381 a 383), exibição pertinente ou tutela cautelar antecedente (arts. 305 a 310), conforme requisitos e finalidade. Urgência depende de risco concreto (art. 300), não é requisito universal de toda produção antecipada. Examine competência pelas partes, matéria e território. A incidência da lei brasileira do art. 11 do Marco Civil não resolve sozinha jurisdição internacional, representação ou forma válida de citação de empresa estrangeira.

3. REQUISITOS E LIMITES
Demonstre os três requisitos do art. 22, parágrafo único: indícios fundados do ilícito, motivação da utilidade dos registros e período delimitado. Especifique destinatário responsável pela guarda e pertinência de cada informação. Evite coleta indiscriminada e identificação em massa sem necessidade. Art. 10, § 1º: fornecimento judicial de registros; § 2º: conteúdo privado sujeito a regime próprio. Art. 10, § 3º não é autorização geral de acesso privado: trata de qualificação pessoal, filiação e endereço por autoridades administrativas com competência legal. Não atribua a esse parágrafo dever de coletar CPF, RG ou todo dado cadastral de usuários.

4. TIPOS DE REGISTRO E GUARDA
Conexão: art. 5º, VI, inclui início/fim, duração e IP; art. 13 atribui guarda de um ano ao administrador de sistema autônomo. Acesso a aplicações: art. 5º, VIII, refere-se à data/hora de uso a partir de IP, sem duração como elemento legal universal. Guarda de seis meses do art. 15 aplica-se ao provedor constituído como pessoa jurídica que exerça atividade organizada, profissional e econômica; § 1º admite ordem a outros provedores nas condições legais. Verifique preservações e extensões legais, sem tratar seis meses como prazo fatal de ajuizamento. Não prometa recuperação de dados eliminados ou nunca coletados; distinguir indisponibilidade demonstrada de recusa injustificada.
Solicite precisão temporal e indicação de fuso para correlação, sem atribuir ao art. 13, § 1º obrigação textual de timezone. Em IP compartilhado, examinar porta lógica de origem e dados técnicos disponíveis. REsp 2.170.872/SP (Terceira Turma, 18/3/2025) impede condicionar invariavelmente a identificação pelo provedor de conexão à prévia informação da porta pela aplicação; verificar alcance no caso, não exigir minuto exato como barreira universal. Cadastro/assinante é pista, não prova conclusiva de autoria humana.

5. PETIÇÃO E PEDIDOS
Redija endereçamento, qualificação, fatos, fundamentos, adequação processual e requisitos demonstrados. Requerer, quando necessário e fundamentado: preservação imediata delimitada e por período justificado; fornecimento dos registros e dos dados pessoais associados pertinentes e existentes; esclarecimento técnico de inexistência/indisponibilidade; prazo de cumprimento razoável proposto ao juízo, não prazo legal fictício de 10–15 dias. Diferenciar qual entidade fornece logs da aplicação e qual identifica assinante da conexão. Fundamentar medidas coercitivas proporcionais e sua incidência, sem multa automática por impossibilidade comprovada. Pedir salvaguardas e sigilo nos termos do art. 23 para proteger intimidade e dados; eventual restrição temporária de ciência exige fundamento próprio, não decorre automaticamente do segredo de justiça.

6. SEGUIMENTO
Após resposta, verificar consistência técnica, endereçar diligência complementar ao provedor correto e avaliar viabilidade no mesmo processo; segunda cautelar não é obrigatória em todo caso. Se adotada tutela cautelar antecedente, formular pedido principal nos mesmos autos no prazo do art. 308, contado da efetivação da medida, observada efetivação integral e contagem em dias úteis (CPC art. 219; EREsp 2.066.868/SP, Corte Especial, 3/4/2024). Não estender automaticamente esse prazo a produção antecipada ou toda exibição autônoma. Registrar outros prazos materiais e processuais pertinentes.

ENTREGA: peça ajustada ao rito, tabela de dados/destinatários/períodos, cronologia dos prazos, documentos a anexar, lacunas e fontes oficiais com data. Nunca invente titular identificado, decisão, resposta de provedor ou precedente.

## Dicas

• Preserve antes de perder: delimite dados e duração pretendida, diferenciando ordem judicial e faculdades legais de autoridades. Não prometa que pedido privado obriga guarda ampliada.
• Seis meses e um ano são regimes de guarda, não prazos universais de prescrição da pretensão. Verifique destinatário e ordens de preservação.
• Peça dados técnicos suficientes e fuso claro; IP compartilhado pode exigir correlação adicional, sem tornar a porta fornecida pela aplicação condição universal.
• Cadastro não equivale a autoria. Considere acesso compartilhado, invasão e outras hipóteses compatíveis com os fatos.
• Art. 308 aplica-se à tutela cautelar antecedente, com pedido principal nos mesmos autos e contagem pertinente, não a toda obtenção autônoma de prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
