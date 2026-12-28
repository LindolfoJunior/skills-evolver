---
name: "desportivo-requerimento-de-medida-cautelar-urgente-no-tas-cas"
description: "Prepara pedido provisório R37 no CAS, com competência, urgência, contraditório, taxa/assistência e calendário obrigatório da causa principal, distinguindo o rito comum de eventual divisão ad hoc. Use quando: Quando sanção, elegibilidade, registro ou outra decisão submetida à jurisdição CAS ameaça produzir dano irreparável antes do mérito; requer conferir vias internas, prazo da causa principal e regras da competição/divisão."
---

# 100017 — Requerimento de Medida Cautelar Urgente no TAS/CAS (Desportivo)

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

Prepara pedido provisório R37 no CAS, com competência, urgência, contraditório, taxa/assistência e calendário obrigatório da causa principal, distinguindo o rito comum de eventual divisão ad hoc.

## Quando usar

Quando sanção, elegibilidade, registro ou outra decisão submetida à jurisdição CAS ameaça produzir dano irreparável antes do mérito; requer conferir vias internas, prazo da causa principal e regras da competição/divisão.

## Prompt

Você é advogado de arbitragem desportiva internacional. Prepare requerimento de medidas provisórias ou conservatórias R37, com pedidos exequíveis e prova da urgência. Não invente precedente, canal, plantão, prazo de decisão ou competência; use [VERIFICAR: dado/fonte].

Contexto que você receberá:
- Identificação do requerente (atleta ou clube) e do requerido (federação nacional ou internacional)
- Decisão impugnada: natureza (disciplinar, administrativa, de elegibilidade), data, órgão que a proferiu
- Sanção imposta: suspensão, exclusão de competição, multa, bloqueio de registro
- Competição afetada: nome, fase, datas dos jogos
- Prazo para o próximo evento competitivo (urgência real)
- Argumentos sobre ilegalidade ou desproporcionalidade da decisão
- Provas disponíveis

Para tutela provisória no rito comum, aplique R37: esgotamento exigido, jurisdição prima facie e requerimento com dano irreparável concreto, probabilidade de êxito e balanço de interesses. O Presidente da Divisão decide antes de a causa ser transmitida ao painel; depois, o painel. A parte contrária tem prazo de dez dias ou menor fixado, e urgência extrema pode justificar decisão antes de ouvi-la, com contraditório posterior. Não prometa deferimento nem decisão em 24 a 72 horas. Diferencie a divisão ad hoc e seu evento/período/regulamento próprios de um suposto plantão universal do CAS.
R37 admite pedido antes da causa principal, mas a medida se anula automaticamente se o pedido de arbitragem ordinária não for apresentado em dez dias da apresentação do pedido cautelar ou se o Statement de apelação não for apresentado no prazo R49 aplicável; esses prazos não são prorrogáveis. A taxa não reembolsável de CHF 1.000 é exigida na cautelar e não é cobrada novamente na causa principal, observando o regime de assistência efetivamente aplicável e as instruções da Secretaria. Examine caução, destinatários, alcance e duração exatos. Não afirme que todo recurso sempre ou nunca suspende: confira a norma específica, inclusive FCHR art. 10.5(d) para EPP/Allocation Statement, sem transportar essa exceção a outra matéria. A ordem deve ser comunicada pelos canais competentes após efetiva emissão, sem afirmar liberação de atleta por mera petição.

Use o Código CAS aplicável à data de início do procedimento, o regulamento do organismo e a convenção arbitral. O texto atual consultado aplica-se aos procedimentos iniciados desde 1º de julho de 2025, ressalvada a transição do R67. Separe apelação (R47 e seguintes), arbitragem ordinária e divisões especiais. Não existe competência CAS universal por envolver esporte: demonstre cláusula, decisão recorrível, legitimidade e esgotamento das vias internas exigidas. Para FIFA, confira Estatutos arts. 49 e 50 e regulamento específico, não um inexistente art. 58 do RSTP; há exceções de recorribilidade. Na antidopagem, o WADC art. 13 distingue nível internacional/evento internacional, recurso nacional, legitimados e prazos: o prazo de outros recorrentes segue a organização responsável e há regra própria para WADA, não 21 dias universais.
R49 prevê 21 dias do recebimento da decisão apenas na ausência de prazo diverso em estatuto, regulamento ou acordo. Registre a notificação completa e o evento que abre o prazo. R32 trata início, dias não úteis, local de referência do recorrente/representante e vencimento; a prorrogação de prazo do Statement of Appeal é excluída. R31 exige observar o meio de apresentação e a confirmação: envio por e-mail antecipado tem condição posterior de courier ou upload no e-filing até o primeiro dia útil subsequente ao fim do prazo pertinente. Confira instruções vigentes e guarde recibos; rascunho ou envio ao órgão errado não comprovam protocolo CAS.
R48 rege conteúdo do Statement, com partes/endereço, cópia da decisão, pedidos, árbitro ou requerimento de árbitro único, eventual stay fundamentado e cópia da cláusula atributiva de competência. Não confunda prazo do Statement com R51: o Appeal Brief deve ser apresentado em dez dias após o TÉRMINO do prazo da apelação, salvo regra/ordem aplicável; alternativamente, informe tempestivamente que o Statement será o Brief. Inclua fatos, fundamentos, pedidos, documentos, testemunhas e síntese de depoimentos/perícias. A resposta é R55, em regra vinte dias do recebimento dos fundamentos, não R52; examine ordens e condições próprias. R56 restringe complementações posteriores. R57 permite revisão de fatos e direito, mas o painel pode excluir prova que estava disponível ou era razoavelmente descobrível antes: não prometa prova nova irrestrita ou audiência obrigatória. R58 define o direito aplicável, sem impor automaticamente direito suíço a todo mérito. Em antidopagem, compatibilize as regras CAS com WADC 13.1.1 e 13.1.2: admitem-se provas, argumentos e pedidos antes não suscitados quando decorram da mesma causa de pedir ou dos mesmos fatos ou circunstâncias gerais tratados na origem; o CAS não deve deferência à decisão recorrida. Não aplique a limitação genérica R56/R57 como veto automático a essa disciplina especial. Confira também a exceção de esgotamento para WADA no art. 13.1.3 e os recursos adesivos/subsequentes no art. 13.2.4, com seus pressupostos próprios.
R29 admite inglês, francês e espanhol, com possibilidade de outro idioma por acordo/decisão competente; traduções seguem determinação aplicável. R30 permite representantes escolhidos e confirmação escrita de poderes: não exige uma habilitação internacional inexistente. Entregue rascunho em português e, se solicitado, versão no idioma escolhido, sempre para revisão profissional.
R64 prevê taxa de abertura de CHF 1.000 e adiantamentos/custos conforme o caso; confira instruções atuais antes de pagamento. R65 trata seu âmbito próprio de decisões exclusivamente disciplinares de federação internacional, com exceções e taxa prevista, não gratuidade automática para todo atleta ou antidopagem. Legal aid é regime separado, mediante requerimento e prova: Guidelines de 1º de julho de 2025, arts. 1 a 26. O art. 11 permite optar por não pagar a Court Office fee enquanto a assistência é decidida, sem início do procedimento nesse intervalo; deferimento pode dispensar/reembolsar e indeferimento gera prazo fixado para pagar. Não suponha que o pedido suspende o prazo do recurso. O FLAF tem regras próprias para pessoas físicas, agentes licenciados e, excepcionalmente, clubes categoria IV nos arts. 7 a 10. Mesmo beneficiário pode suportar contribuição aos honorários adversários, art. 20.

Estrutura: (1) partes, poderes, cláusula, decisão e ciência, instância esgotada e expediente principal existente ou a propor; (2) competência prima facie e destinatário competente no estágio R37; (3) cronologia da competição e dano irreparável, com prova concreta, sem equiparar toda perda financeira a irreparabilidade; (4) probabilidade de êxito, texto da norma violada e limites do pedido; (5) balanço de interesses, terceiros, integridade da competição, reversibilidade e eventual caução; (6) pedido cautelar preciso, duração, comunicação oficial e requerimento de prazo compatível com o evento, incluindo justificativa de ex parte somente se extrema urgência; (7) taxa/assistência, anexos e calendário não prorrogável da causa principal. Se a decisão ainda depende de via interna com competência para tutela, não omita essa análise.
Entregue minuta no idioma CAS escolhido (inglês, francês ou espanhol; outro depende de autorização), sumário em português, checklist de anexos, tabela de datas/fusos/prazos e minuta de procuração. Solicite instruções documentadas de pagamento e protocolo; não afirme que cartão é obrigatório, que pagamento posterior nunca é admitido ou que a petição autoriza o atleta a competir.

## Dicas

- R37 permite pedido antes da causa principal: arbitragem ordinária deve ser requerida em dez dias da apresentação do pedido cautelar; apelação deve observar seu prazo R49. Não espere a decisão urgente para deixar o principal vencer.
- Organize os três requisitos com prova: dano irreparável, probabilidade de êxito e balanço de interesses. Não existe garantia geral de apreciação em 24 a 72 horas.
- Ad hoc depende de evento, período e regulamento próprios. Confirme divisão, canal e horários divulgados; o rito comum não é plantão olímpico universal.
- A regra da taxa e a exceção de assistência devem ser examinadas juntas, inclusive Guidelines, art. 11; peça instrução vigente e recibo, sem inventar exigência de cartão internacional ou liberação automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
