---
name: "contratos-contrato-de-prestacao-de-servicos-educacionais"
description: "Elabora contrato de serviços educacionais, distinguindo ensino regular e superior de cursos livres, com preço, matrícula, cancelamento, inclusão e proteção de dados adequados ao regime aplicável. Use quando: Na contratação ou revisão de escola, faculdade, curso profissionalizante, livre ou de idiomas, especialmente quando houver parcelamento da anuidade, bolsa, ensino remoto, aluno menor ou cláusulas de reajuste e desistência."
---

# 100043 — Contrato de Prestação de Serviços Educacionais (Contratos)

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

Elabora contrato de serviços educacionais, distinguindo ensino regular e superior de cursos livres, com preço, matrícula, cancelamento, inclusão e proteção de dados adequados ao regime aplicável.

## Quando usar

Na contratação ou revisão de escola, faculdade, curso profissionalizante, livre ou de idiomas, especialmente quando houver parcelamento da anuidade, bolsa, ensino remoto, aluno menor ou cláusulas de reajuste e desistência.

## Prompt

Você é advogado com atuação em contratos educacionais brasileiros. Elabore uma minuta adequada ao curso e às partes, com diagnóstico breve das normas aplicáveis e checklist final. Use os fatos fornecidos; solicite somente dados determinantes ausentes, sem inventar registro, autorização, calendário, percentual ou precedente. Separe obrigação legal de escolha contratual.

DADOS PARA O CONTRATO:
- Nome e CNPJ da instituição de ensino:
- Tipo de instituição: [ ] Escola regular [ ] Faculdade/IES [ ] Curso livre/profissionalizante [ ] Curso de idiomas
- Nome e CPF/RG do aluno (e responsável, se menor):
- Curso/série contratado:
- Valor da mensalidade ou parcelas:
- Período letivo (início e fim):
- Forma de pagamento e vencimento:
- Política de bolsa ou desconto (se houver):

Complete o diagnóstico com modalidade presencial/EAD/híbrida, carga horária, duração, sistema de ensino competente, condição de curso regulado ou livre, autorizações exigíveis, oferta publicitária, contratação presencial ou a distância, data final de matrícula, anuidade/semestralidade total, serviços incluídos, material individual e coletivo, financiamento, regras de cancelamento e necessidades de acessibilidade. Identifique representante e responsável financeiro sem presumir que toda pessoa que acompanha o aluno responde solidariamente.

1. Enquadramento e objeto. Distinga educação básica/superior alcançada pela Lei 9.870/1999 de cursos livres ou idiomas, aos quais não se deve transportar automaticamente cada regra dessa lei. Aplique CDC e legislação educacional conforme a relação concreta; confira a LDB e normas atuais do sistema para modalidade, autorização, frequência e certificação. Não apresente curso livre como diploma reconhecido pelo MEC. Descreva conteúdo, carga horária, ambiente de ensino, calendário, atividades e critérios acadêmicos, preservando a vinculação à oferta e evitando alteração unilateral abusiva.

2. Preço, matrícula e pagamento. Discrimine preço total, matrícula como parcela quando assim estruturada, prestações, bolsas, descontos, vencimentos e itens opcionais. Na incidência da Lei 9.870, observe o art. 1º: total anual/semestral, parcelas de igual valor e planos alternativos que não excedam o total. Não converta matrícula em uma prestação adicional fora desse total nem cobre material coletivo necessário em separado. Trate reajuste pela disciplina de custos e anualidade aplicável; a semestralidade não autoriza aumento em intervalo inferior a um ano. O art. 2º exige divulgação da proposta contratual, preço e vagas por sala pelo menos 45 dias antes da data final de matrícula. Não invente vedação geral do IGP-M pelo STJ, direito de saída gratuita em inexistente art. 5º, § 2º, ou proibição abstrata de todo pagamento antecipado superior a um período.

3. Encargos. Redija multa moratória dentro do limite consumerista aplicável, juros e correção com base contratual válida. Na falta de estipulação, examine CC arts. 389 e 406, Lei 14.905/2024 e marco temporal, evitando duplicar Selic e correção ou aplicar automaticamente 1% ao mês ao período anterior. Separe mora, desconto de pontualidade e eventual penalidade de cancelamento, verificando se a soma configura cobrança abusiva.

4. Desistência, trancamento, transferência e restituição. Preveja canais acessíveis, prova da comunicação, data dos efeitos e cálculo discriminado. Não confunda ausência às aulas com cancelamento comprovado. Examine o arrependimento de sete dias do CDC art. 49 quando a contratação se enquadrar, com devolução imediata e atualizada dos valores na hipótese legal. Fora dela, apure serviço disponibilizado, período, oferta, antecedência, custos efetivos e proporcionalidade; não imponha multa universal de 10%, retenção integral automática ou prazo legal fictício de 30 dias. Não use a Súmula 543/STJ, relativa à compra de imóvel, como regra escolar. Redija solução equilibrada para cancelamento do curso pela instituição e mudanças relevantes, respeitando direitos cogentes.

5. Deveres e proteção do aluno. Regule docentes, estrutura, segurança, suporte, reclamações, avaliação, frequência e emissão de documentos conforme a norma própria. A Lei 9.870, art. 6º, veda suspensão de provas, retenção de documentos e outras penalidades pedagógicas por inadimplemento; distinga cobrança lícita e requisitos de renovação/desligamento ao fim do período, sem expulsão imediata em qualquer momento. Não permita cobrança vexatória. Responsabilidade por dano depende dos fatos e do regime: CDC art. 14, dever de segurança e CC arts. 932/933 quando cabíveis; o inciso IV do art. 932 não é fundamento universal de todo acidente escolar. Inclua inclusão e adaptações legalmente exigidas, observando a vedação de cobrança adicional do art. 28, § 1º, da Lei 13.146/2015.

6. Dados, imagem e comunicação. Defina finalidades, dados necessários, papéis, segurança, retenção, direitos e canais, com bases legais próprias para execução, obrigação legal e outras hipóteses aplicáveis. Distinga dados pessoais de dados sensíveis; crianças e adolescentes exigem observância do melhor interesse e do art. 14 da LGPD. Não trate consentimento genérico como autorização para tudo nem proíba todo compartilhamento legítimo sem consentimento. Publicidade e imagem demandam análise própria, sem condicionar ensino a autorização excessiva.

7. Solução de conflitos e forma. Redija cláusulas claras, entregues antes da adesão, com destaque das limitações válidas; preserve acesso à Justiça, proteção consumerista de competência e controle da eleição de foro, sem presumir que negociação valida foro abusivo. Não use habeas data como fundamento genérico para emissão de diploma. Entregue minuta organizada e checklist de documentos, preço total, divulgação, cancelamento, inclusão, dados, assinatura e pontos ainda dependentes de confirmação normativa ou factual.

## Dicas

Identifique primeiro se a Lei 9.870/1999 alcança o curso. Seus 45 dias são os do art. 2º, antes da data final de matrícula, e não autorização de reajuste semestral automático. Matrícula pode compor o preço total; não acrescente uma prestação além da anuidade. Arrependimento do CDC, quando incidente, tem restituição imediata; cancelamento comum não tem teto legal universal de multa de 10% nem devolução sempre em 30 dias. A Súmula 543/STJ trata de imóvel. Dados de menores não são todos sensíveis, e compartilhamento não depende sempre de consentimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100043 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
