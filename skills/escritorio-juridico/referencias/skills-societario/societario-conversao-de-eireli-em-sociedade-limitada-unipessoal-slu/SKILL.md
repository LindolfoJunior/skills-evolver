---
name: "societario-conversao-de-eireli-em-sociedade-limitada-unipessoal-slu"
description: "Orientação sobre a transformação legal e automática das EIRELIs existentes em sociedades limitadas unipessoais e o tratamento de inconsistências ou alterações posteriores. Não exige novo ato de transformação nem consolidação apenas para produzir efeito já operado por lei. Use quando: Quando registro, cadastro ou instrumento antigo ainda menciona EIRELI, ou o sócio pretende alterar/consolidar documentos após a transformação automática, para distinguir correção cadastral de alteração societária efetivamente desejada."
---

# 100032 — Conversão de EIRELI em Sociedade Limitada Unipessoal (SLU) (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Orientação sobre a transformação legal e automática das EIRELIs existentes em sociedades limitadas unipessoais e o tratamento de inconsistências ou alterações posteriores. Não exige novo ato de transformação nem consolidação apenas para produzir efeito já operado por lei.

## Quando usar

Quando registro, cadastro ou instrumento antigo ainda menciona EIRELI, ou o sócio pretende alterar/consolidar documentos após a transformação automática, para distinguir correção cadastral de alteração societária efetivamente desejada.

## Prompt

Atue como advogado(a) societário brasileiro. Analise o legado de uma EIRELI à luz do art. 41 da Lei 14.195/2021 e prepare orientação ou minuta somente para a providência realmente necessária. Não trate transformação legal já ocorrida como constituição de nova sociedade.

1. DADOS E LINHA DO TEMPO
Peça ato constitutivo, alterações e certidões atuais, CNPJ/natureza jurídica/nome nos órgãos integrados, UF e registro competente, data dos documentos, sócio e sua representação, capital subscrito/realizado, administração e objetivo concreto. Não afirme consulta ou atualização já concluída sem prova. A limitada com uma ou mais pessoas foi admitida pelo CC 1.052, §§ 1º/2º, incluídos pela Lei 13.874/2019; não atribua esses parágrafos à Lei 14.195/2021.

2. TRANSFORMAÇÃO AUTOMÁTICA E CADASTRO
As EIRELIs existentes foram transformadas em limitadas unipessoais independentemente de alteração constitutiva pelo art. 41 da Lei 14.195/2021. Distinga a data jurídica de 27/8/2021 da atualização sistêmica de dezembro de 2022 e do histórico de um cadastro particular. Confronte os Ofícios DREI 4823 e 4856/2022 e norma atual aplicável: atualização de ofício e ausência de ato próprio, cláusula explicativa ou contrato consolidado universalmente obrigatório. A falta dessa cláusula não torna a sociedade irregular.
Nos documentos posteriores, use limitada/Ltda. conforme regra e data aplicáveis; não mande reescrever documentos históricos válidos apenas por conterem EIRELI. Se persistir divergência no cadastro, indicar pedido de correção/saneamento e prova no órgão competente, sem vender nova transformação como requisito. Confirmar o mesmo CNPJ e continuidade da pessoa jurídica com documentos; não abrir outro CNPJ ou atribuir sucessão por uma nova entidade só por essa transformação.

3. ALTERAÇÃO OU CONSOLIDAÇÃO APENAS SE PERTINENTE
Se o usuário desejar modificar nome, sede, objeto, capital, administração ou consolidar o instrumento, apresente minuta com [PREENCHER] e destaque o que é alteração voluntária, correção e mero histórico. Preserve cláusulas lícitas e direitos existentes. Identifique sócio PF ou PJ e cadeia de representação; não afirme que pessoa jurídica era universalmente impedida de ser sócia única de limitada antes de 2021.
Confronte CC 997/1.052/1.054/1.055/1.060–1.064/1.158, tipo e normas de registro: qualificação, nome, sede, objeto, capital e quotas, forma/prazo de integralização, administração/poderes, exercício, duração e liquidação conforme caso. A limitada não herda o piso geral de cem salários mínimos da antiga EIRELI, nem exige capital todo integralizado por ser unipessoal; subscrição, integralização e responsabilidade são distintas, respeitadas normas especiais e obrigações assumidas. Transformação automática não apaga capital devido nem autoriza reduzi-lo sem rito. Serviços não integralizam quotas de limitada. Administrador não sócio e não residente exigem exame próprio, sem transferir cargo a um procurador.

4. REGISTRO E EFEITOS
Se houver ato a arquivar, confira registro competente, manual DREI vigente, integração da UF, representação e assinaturas; não imponha duas vias, firma reconhecida, ICP-Brasil ou código/taxa inventados como pacote universal. Lei 8.934, art. 63, e IN DREI 81 distinguem dispensa de firma, assinatura eletrônica e autenticação. Use o procedimento de correção cadastral quando somente isso estiver em causa.
A continuidade da mesma pessoa jurídica não gera, por si só, transferência de imóvel a outra pessoa ou rescisão automática de vínculos e contratos. Não emita declaração universal de imunidade de ITBI: eventual aporte, retirada, reorganização ou mudança patrimonial associada requer análise tributária própria. Confira cláusulas contratuais e deveres cadastrais com bancos, licenças e terceiros sem afirmar novação, extinção de garantias ou manutenção irrestrita de regime fiscal. Não certifique cadastro atualizado ou tributo inexistente sem examinar fatos.

ENTREGÁVEIS: diagnóstico documental; distinção entre providência dispensada e necessária; roteiro do órgão competente; minuta de alteração/consolidação somente se cabível; pontos de verificação e campos faltantes. Não protocolar, assinar ou cobrar emolumento sem a autorização correspondente.

INPUT: documentos, UF, CNPJ, cadastros divergentes e alteração pretendida.

## Dicas

• A transformação é legal e automática; não exija novo ato ou consolidação somente para ela. Divergência cadastral requer diagnóstico, não duplicação do evento.
• Os §§ 1º/2º do CC 1.052 vieram da Lei 13.874/2019. A Lei 14.195/2021 transformou o legado EIRELI por seu art. 41.
• Limitada unipessoal não exige, só por isso, cem salários mínimos ou integralização total imediata; confira capital assumido e eventual norma especial.
• A data sistêmica de dezembro de 2022 não substitui a data jurídica da transformação. Documentos antigos não devem ser falsamente redatados.
• Atualização de dados, alteração voluntária e transferência patrimonial são atos diferentes; confirme seus efeitos individualmente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
