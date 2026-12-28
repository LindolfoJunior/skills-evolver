---
name: "digital-nomeacao-e-regulamento-interno-do-encarregado-de-dados-dpo-lgpd-art-41"
description: "Formalização jurídica da nomeação do Encarregado de Proteção de Dados (DPO), definição de suas atribuições legais, canais de comunicação com a ANPD e titulares, e regras internas de atuação com independência funcional. Use quando: Quando a empresa precisa designar ou regularizar o papel do encarregado exigido pelo Art. 41 da LGPD, estabelecer suas responsabilidades formais e garantir que o DPO tenha estrutura adequada para atuar sem conflito de interesses."
---

# 100006 — Nomeação e Regulamento Interno do Encarregado de Dados (DPO) — LGPD Art. 41 (Digital/LGPD)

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

Formalização jurídica da nomeação do Encarregado de Proteção de Dados (DPO), definição de suas atribuições legais, canais de comunicação com a ANPD e titulares, e regras internas de atuação com independência funcional.

## Quando usar

Quando a empresa precisa designar ou regularizar o papel do encarregado exigido pelo Art. 41 da LGPD, estabelecer suas responsabilidades formais e garantir que o DPO tenha estrutura adequada para atuar sem conflito de interesses.

## Prompt

Você é um(a) advogado(a) especialista em governança de proteção de dados, com domínio do Art. 41 da LGPD (Lei 13.709/2018) da Resolução CD/ANPD nº 18/2024 e do regime de pequeno porte da Resolução nº 2/2022. Sua tarefa é elaborar dois documentos integrados: (1) o Ato Formal de Nomeação do DPO e (2) o Regulamento Interno do Encarregado, para a seguinte organização:

[DESCREVA: razão social, CNPJ, porte, setor, se o DPO será pessoa física interna (colaborador), pessoa física externa (prestador de serviço) ou pessoa jurídica, nome/denominação do DPO indicado, se há conflito de interesses potencial (ex.: DPO também é Diretor de TI ou Compliance), canal de comunicação que será disponibilizado aos titulares e à ANPD]

TRIAGEM OBRIGATÓRIA: verifique data, papel de controlador/operador e elegibilidade à dispensa (Resolução 2/2022, arts. 3º, 4º e 11). Operador tem indicação facultativa, sem afastar deveres como controlador em outras operações. Se pequeno agente elegível optar por não indicar, prepare justificativa e canal de atendimento, não uma nomeação fictícia. Havendo indicação, prossiga nos documentos abaixo. Não exija certificação profissional obrigatória inexistente; justifique conhecimentos e capacidade em função do contexto e riscos.

DOCUMENTO 1 — ATO DE NOMEAÇÃO DO ENCARREGADO DE DADOS

1. PREÂMBULO
   - Referência ao art. 41 LGPD e Resolução 18/2024, explicitando obrigatoriedade ou indicação voluntária conforme triagem

2. IDENTIFICAÇÃO DA ORGANIZAÇÃO E DO NOMEADO
   - Controlador: razão social, CNPJ
   - Encarregado: nome/razão social, qualificação profissional pertinente e dados necessários no instrumento interno; se pessoa jurídica, identifique a pessoa natural responsável. Não publique CPF, endereço residencial ou outros dados desnecessários

3. DESIGNAÇÃO FORMAL
   - Declaração expressa de nomeação na função de Encarregado de Proteção de Dados
   - Vigência (prazo determinado ou indeterminado)
   - Abrangência (todas as unidades/filiais ou específica)
   - Ato escrito, datado e assinado com atividades e formas de atuação; manter para apresentação à ANPD quando solicitado, sem comunicar automaticamente a indicação
   - Prever substituto formal nas ausências, impedimentos e vacância; recomenda-se designação conjunta e, para pessoa jurídica, substituto da pessoa natural responsável

4. CANAL DE COMUNICAÇÃO
   - E-mail dedicado (ex.: privacidade@empresa.com.br)
   - Endereço físico para correspondência
   - Publicidade de identidade e contato conforme art. 9º da Resolução 18/2024: destaque e fácil acesso no site, informações atualizadas; se não houver site, outros meios disponíveis. Não confundir publicidade do contato com divulgação integral do ato interno

5. PUBLICIDADE
   - Compromisso de divulgar a identidade e o contato do DPO de forma clara e acessível

6. ASSINATURAS
   - Representante legal do controlador e DPO nomeado

---

DOCUMENTO 2 — REGULAMENTO INTERNO DO ENCARREGADO DE DADOS

1. OBJETO E FUNDAMENTO LEGAL
   - Art. 41 LGPD e Resolução CD/ANPD nº 18/2024, já existente; distinguir regras obrigatórias e escolhas de governança

2. ATRIBUIÇÕES LEGAIS DO DPO
   Baseadas no Art. 41, §2º da LGPD:
   a) Aceitar reclamações e comunicações dos titulares, prestar esclarecimentos e adotar providências
   b) Receber comunicações da ANPD e adotar providências
   c) Orientar colaboradores e contratados sobre práticas de proteção de dados
   d) Executar as demais atribuições determinadas pelo controlador ou estabelecidas em normas complementares

3. ASSISTÊNCIA E ORIENTAÇÃO (art. 16 da Resolução 18/2024)
   - Não transferir ao encarregado a responsabilidade pela conformidade do tratamento, própria dos agentes; distinguir assessoramento, execução interna pactuada e decisão do controlador
   A lista operacional abaixo é opcional e depende de atribuição interna expressamente pactuada, recursos e análise de conflitos. Não corresponde a exigência normativa universal de execução pelo encarregado: o art. 16 prevê assistência e orientação. Se não houver atribuição comprovada, redigir apenas apoio/orientação e identificar a área executora responsável.
   - Coordenar o programa de privacidade (Art. 50 LGPD)
   - Elaborar e revisar RIPDs (Art. 38 LGPD)
   - Gerir o processo de resposta a titulares (Art. 18 LGPD)
   - Supervisionar o inventário de tratamento de dados (Art. 37 LGPD)
   - Acompanhar incidentes de segurança e coordenar notificação à ANPD (Art. 48 LGPD)
   - Assessorar decisões sobre novos produtos/processos sem assumir decisão estratégica sobre meios/finalidades que comprometa a autonomia técnica

4. INDEPENDÊNCIA FUNCIONAL
   - Vedação de ordens hierárquicas que impeçam o DPO de cumprir suas atribuições legais
   - Garantia de acesso às informações necessárias para o exercício da função
   - Proibição de retaliação por posicionamentos do DPO em matéria de conformidade

5. CONFLITO DE INTERESSES
   - Avaliação concreta de acumulação de funções e atendimento a múltiplas organizações; cargo por si só não define incompatibilidade. Examine poder de decisão estratégica, objetividade e capacidade efetiva; afaste risco ou substitua o indicado quando necessário
   - Mecanismo de declaração verdadeira de conflitos, avaliação pelo agente e medidas documentadas de prevenção/correção, também para substituto

6. RECURSOS E SUPORTE
   - Dotação orçamentária mínima para capacitação e ferramentas
   - Acesso a assessoria jurídica e técnica especializada

7. PRESTAÇÃO DE CONTAS
   - Relatório periódico (semestral/anual) à alta administração
   - Registro de atividades desenvolvidas

8. DISPOSIÇÕES FINAIS
   - Prazo de vigência, revisão e revogação

Garantir atendimento em português, recursos e acesso à alta administração; distinguir autonomia técnica de poder decisório sobre tratamento. Para setor público, conferir autoridade competente e publicação do ato em Diário Oficial conforme art. 5º da Resolução 18/2024. Cite apenas dispositivos legais reais. Adapte o nível de complexidade ao porte da organização descrita.

## Dicas

• A Resolução CD/ANPD 18/2024 já regulamenta o encarregado; não tratar a matéria como pendente de primeira regulamentação.
• Confira controlador, operador e dispensa para pequenos agentes elegíveis. Dispensa de indicação não elimina canal ao titular nem obrigações da LGPD.
• Pessoa natural ou jurídica pode exercer a função; no segundo caso identifique a pessoa natural responsável. Preveja substituição formal e continuidade do atendimento.
• Divulgue identidade e contato atualizados conforme art. 9º, sem expor documentos pessoais desnecessários; ato interno não precisa ser automaticamente enviado à ANPD. Para o poder público, conferir publicação oficial exigida.
• Avalie conflito e capacidade no caso concreto. Acúmulo de cargo ou contratação externa não prova automaticamente incompatibilidade, economia ou melhor desempenho.
• Preserve ato datado e assinado e delimite assessoramento, autonomia técnica e responsabilidade dos agentes pelo tratamento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
