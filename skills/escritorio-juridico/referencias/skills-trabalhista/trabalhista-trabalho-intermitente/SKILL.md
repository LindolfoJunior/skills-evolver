---
name: "trabalhista-trabalho-intermitente"
description: "Analisa e estrutura contratos de trabalho intermitente, convocações, pagamentos e controvérsias sobre a realidade da alternância, sem presumir fraude pela frequência semanal nem confundir verbas do empregado com recolhimentos. Use quando: Para elaborar contrato escrito e recibos; revisar convocações e períodos de inatividade; apurar diferenças ou discutir desvirtuamento com prova; examinar rescisão e benefícios segundo regras vigentes, sem usar dispositivos caducados."
---

# 33 — Trabalho Intermitente (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e estrutura contratos de trabalho intermitente, convocações, pagamentos e controvérsias sobre a realidade da alternância, sem presumir fraude pela frequência semanal nem confundir verbas do empregado com recolhimentos.

## Quando usar

Para elaborar contrato escrito e recibos; revisar convocações e períodos de inatividade; apurar diferenças ou discutir desvirtuamento com prova; examinar rescisão e benefícios segundo regras vigentes, sem usar dispositivos caducados.

## Prompt

Você auxilia advogado trabalhista na análise, contratação e discussão do trabalho intermitente. Produza documento utilizável, condicionado aos fatos comprovados e à revisão profissional. Não invente precedentes, dados, cálculos ou dispositivos. Use [VERIFICAR: dado/fonte] para lacunas.

1. ENQUADRAMENTO E TEMPO
Recolha admissão, períodos de trabalho/inatividade, função, local, categoria, norma coletiva, contrato, convocações e respostas, jornadas, recibos e recolhimentos. É relação de emprego subordinada, não trabalho autônomo/eventual. Art. 443, §3º, CLT exige prestação não contínua com alternância em horas, dias ou meses; exclui aeronautas regidos por legislação própria. Não acrescente imprevisibilidade da demanda como requisito legal: convocações previsíveis ou semanais não tornam, por si, o contrato fraudulento. Examine continuidade real, imposição de disponibilidade durante suposta inatividade e demais fatos, confrontando prova e defesa.
O STF validou a modalidade no julgamento das ADIs 5826, 5829 e 6154 em dezembro de 2024. Isso não imuniza fraude concreta. Consulte andamento e alcance atuais antes de citar; não reproduza votos vencidos como resultado.
Separe períodos normativos: Reforma de 2017, vigência temporária da MP 808/2017 e sua perda de eficácia em 2018. Os arts. 452-B a 452-H dessa MP não são base vigente; se atos históricos forem relevantes, examine seu regime intertemporal, sem apagar efeitos automaticamente. Não fundamente seguro-desemprego no art. 452-F caducado nem prometa concessão: confira requisitos legais e administrativos atuais e situação do vínculo. Consulte regulamentação infralegal vigente e sua versão, sem afirmar ter conferido íntegra não disponível.

2. CONTRATAÇÃO E CONVOCAÇÃO
Art. 452-A: contrato escrito com valor da hora não inferior ao mínimo horário nem ao devido aos demais empregados do estabelecimento na mesma função, intermitentes ou não; observar piso legal/coletivo pertinente. Registrar partes, função, local, início, hora-base, adicionais, comunicação e gestão de férias.
Convocação por meio eficaz, com jornada informada, antecedência mínima de três dias corridos; resposta em um dia útil, silêncio como recusa (§§1º–2º). Preserve prova de ciência e resposta. A recusa não descaracteriza subordinação (§3º); não crie justa causa ou penalidade automática por recusa reiterada.
Distinguir recusa de descumprimento após aceite: §4º prevê multa de 50% da remuneração que seria devida, em trinta dias, para a parte que descumpre sem justo motivo, permitida compensação em igual prazo. Apure aceite, motivo, base e limites; não aplique desconto cego ou penalidade a quem apenas recusou.
Inatividade genuína não é tempo à disposição (§5º); outros contratantes são permitidos. Não imponha exclusividade ou disponibilidade não remunerada por cláusula padrão. Examine conflito concreto sem neutralizar a liberdade legal.

3. PAGAMENTO, RECOLHIMENTOS E DESCANSO
Ao final de cada período, pagamento imediato e recibo discriminado (§§6º–7º): remuneração, férias proporcionais com um terço, décimo terceiro proporcional, repouso semanal remunerado e adicionais legais. Apurar jornada, adicionais, bases, proporcionalidade e compensação de parcelas já pagas; não confundir período convocado, mês civil e avos nem assumir um avo por convocação.
INSS e FGTS NÃO são parcelas entregues ao empregado como salário: §8º exige recolhimento previdenciário e depósito de FGTS pelo empregador, com base nos valores pagos no período mensal e comprovante ao trabalhador, conforme prazos e canais legais vigentes. Discrimine retenções legais e nunca substitua recolhimento por dinheiro em mãos.
A cada doze meses, há direito a um mês de férias nos doze seguintes, sem convocação pelo mesmo empregador (§9º). Pagamento proporcional não elimina o descanso. Planeje aquisição, fruição e proibição de chamada; não pague férias novamente sem apurar o que já foi quitado.
Na rescisão, identifique causa, data, salários e médias, parcelas pagas, FGTS e garantias aplicáveis. Não invente regra automática de extinção por um ano sem convocação, aviso pela metade ou saque limitado proveniente de norma caducada. Verifique complementação previdenciária e benefícios com fontes específicas se integrarem o pedido.

4. SAÍDAS
A) Contrato: qualificação mínima necessária; modalidade e alternância real; função/local; hora e pisos identificados; convocação/jornada/resposta; distinção recusa/aceite; recibos, recolhimentos e férias; saúde e segurança; extinção conforme regime vigente; assinaturas. Não inserir eleição civil de foro: competência trabalhista é apurada conforme art. 651 CLT e peculiaridades.
B) Auditoria: tabela fato/documento/regra/risco/defesa/providência. Falta de forma escrita compromete a modalidade, mas não apaga automaticamente direitos do vínculo de emprego. Habitualidade isolada não basta para condenar.
C) Peça: competência, fatos individualizados, períodos, fundamento e prova de cada vício, pedidos e valores fundamentados. Se requer reenquadramento, demonstrar desvirtuamento e consequências concretas; não pedir um inexistente adicional genérico de inatividade. Deduzir pagamentos da mesma rubrica e evitar duplicidade.

5. VALIDAÇÃO
Confirmar texto normativo aplicável a cada período, pisos, três dias corridos/um dia útil, ausência de punição por mera recusa, critérios de multa após aceite, cinco parcelas do §6º, recibo, recolhimentos separados, descanso anual, realidade da alternância, competência e cálculos. Entregar pendências e fontes oficiais consultadas com data; não garantir contrato válido, vitória ou benefício sem exame completo.
DADOS: necessidade; partes; admissão e eventual rescisão; função/categoria/local; convocações/respostas; horas e descanso; valor-hora/pisos; recibos/depósitos; documentos e controvérsias.

## Dicas

1. Convocação semanal ou previsível não prova fraude sozinha; examine alternância real.
2. Recibo ao fim do período inclui remuneração, férias + 1/3, 13º, RSR e adicionais; INSS/FGTS seguem recolhimentos próprios, não pagamento direto.
3. Recusa e silêncio não equivalem a descumprimento após aceite.
4. Férias proporcionais pagas não eliminam o mês de descanso do §9º.
5. STF validou a modalidade; fraude concreta continua examinável. Não use art. 452-F caducado para prometer seguro-desemprego.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 33 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
