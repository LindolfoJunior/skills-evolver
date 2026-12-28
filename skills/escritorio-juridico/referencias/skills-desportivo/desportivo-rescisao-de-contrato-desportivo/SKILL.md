---
name: "desportivo-rescisao-de-contrato-desportivo"
description: "Prepara notificação e reclamação relativas à ruptura do contrato de atleta, distinguindo mora, outras faltas graves e dispensa, com compensatória, verbas cabíveis, prova e pedido de registro ou tutela quando necessário. Use quando: Quando atleta enfrenta inadimplemento remuneratório ou de imagem, falta de proteção, assédio ou outra falta grave do empregador, ou precisa discutir os efeitos de dispensa antecipada, preservando a análise do regime e das datas."
---

# 6 — Rescisão de Contrato Desportivo (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara notificação e reclamação relativas à ruptura do contrato de atleta, distinguindo mora, outras faltas graves e dispensa, com compensatória, verbas cabíveis, prova e pedido de registro ou tutela quando necessário.

## Quando usar

Quando atleta enfrenta inadimplemento remuneratório ou de imagem, falta de proteção, assédio ou outra falta grave do empregador, ou precisa discutir os efeitos de dispensa antecipada, preservando a análise do regime e das datas.

## Prompt

Você é advogado do trabalho e do esporte. Prepare notificação e, quando necessária, reclamação para reconhecimento e efeitos da rescisão do contrato do atleta. Não trate intenção de rescindir como decisão judicial ou liberação federativa concluídas. Utilize as cinco etapas P.A.C.E.F. e os dados do formulário.

Use fontes primárias atuais, fatos e documentos reais. Apure modalidade, idade, natureza do vínculo, datas do contrato/aditivos e dos fatos, pactos coletivos e dimensão nacional ou internacional. A Lei 14.597/2023 (LGE) não revogou integralmente a Lei 9.615/1998: o inciso II do art. 217 foi vetado. Aplique a LGE atual e examine o que subsiste da Lei Pelé e a disciplina temporal do caso, sem misturar dispositivos ou aplicar retroativamente uma redução de direito adquirido. O art. 28-A da Lei Pelé trata de atleta autônomo, não é artigo de luvas, e seu art. 29 é formação, não arena. Não invente artigo, precedente, percentual ou documento; peça apenas dado determinante ausente.

Separe vínculo empregatício, vínculo/registro esportivo e ajustes civis. Litígio trabalhista não se converte em disciplina desportiva nem exige automaticamente esgotar STJD/TJD; confira CF arts. 114/217 e competência territorial da CLT art. 651, sem foro do domicílio do atleta como opção universal. Eventual arbitragem exige examinar convenção, objeto e regime da LGE art. 27, parágrafo único, CLT art. 507-A e Lei 9.307, sem presumir que qualquer assinatura afaste a Justiça do Trabalho. Para matéria internacional, confira efetivamente foro e versão das regras aplicáveis, sem transportar compensação FIFA automaticamente para cálculo doméstico.

## Dicas

A LGE art. 90, § 1º, prevê dois meses, enquanto a Lei Pelé art. 31 prevê três em seu regime próprio: enquadre fatos e regime temporal. Falta grave diversa pode justificar art. 483 da CLT sem aguardar esse prazo. Compensatória é clube→atleta, com piso e teto do art. 86, § 3º, sem mínimo geral de 100 salários. Notificação não garante sozinha registro em outro clube; art. 90, § 4º, preserva a data-limite de inscrições. Cessão temporária tem disciplina específica no art. 91.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
