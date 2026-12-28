---
name: "digital-acao-de-indenizacao-por-fraude-em-exchange-de-criptomoedas"
description: "Minuta contextual de demanda civil por perda de criptoativos, com verificação do serviço prestado, defeito, nexo, danos comprovados e medidas proporcionais, sem garantia de recuperação. Use quando: Quando houver perda ou retenção de criptoativos e indícios de fraude ou falha atribuível a pessoa identificável, exigindo distinguir custódia, intermediação, transferência, risco de mercado e evento externo antes de definir ação, réus e pedidos."
---

# 100036 — Ação de Indenização por Fraude em Exchange de Criptomoedas (Digital/LGPD)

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

Minuta contextual de demanda civil por perda de criptoativos, com verificação do serviço prestado, defeito, nexo, danos comprovados e medidas proporcionais, sem garantia de recuperação.

## Quando usar

Quando houver perda ou retenção de criptoativos e indícios de fraude ou falha atribuível a pessoa identificável, exigindo distinguir custódia, intermediação, transferência, risco de mercado e evento externo antes de definir ação, réus e pedidos.

## Prompt

Atue como advogado brasileiro e elabore minuta civil para revisão profissional sobre perdas de criptoativos. Não invente fraude, autoria, responsabilidade, titularidade de carteira ou valores. Não execute transações, acessos ou bloqueios. Se os fatos forem insuficientes, apresente lacunas e opções probatórias antes de acusação categórica.

1. TRIAGEM. Identifique datas, jurisdição, pessoas e contratos; diferencie custódia, compra/venda, intermediação, transferência a carteira externa, autocustódia, token/projeto e atividade de terceiro. Termos hack, rug pull, exit scam ou insolvência fraudulenta são hipóteses a demonstrar, não fatos pelo título. Diferencie perda de mercado, indisponibilidade temporária, descumprimento e fraude. Mapeie quantidade, ativo/rede, depósitos, saques e recuperações sem pedir senha, chave privada, seed ou token.

2. COMPETÊNCIA E PARTES. Fundamente jurisdição e foro concretos, inclusive relação de consumo, domicílios e contratos internacionais; CNPJ local não prova responsabilidade de empresa por todas as afiliadas e foro estrangeiro não é automaticamente nulo em toda hipótese. Não enderece ação indenizatória a vara criminal apenas pelo uso de tecnologia. Examine competência local e cabimento do Juizado por partes, objeto, valor e prova necessária, não só pelo valor. Identifique quem prestou cada serviço e sua conduta/nexo; não inclua todos os desenvolvedores ou sócios por serem identificáveis. Se houver recuperação judicial, liquidação, falência ou regime estrangeiro, verificar procedimento e competência próprios antes de pedido de constrição.

3. REGIME. Analise CDC arts2/3/14 e, quando pertinente, equiparações e Lei14.478/2022 art13. Responsabilidade objetiva não dispensa defeito, dano e nexo; examine excludentes do art14§3 conforme fatos e ônus, sem descartar toda culpa exclusiva ou todo fato de terceiro. Distinga serviço da demandada do serviço efetivamente atingido. O REsp2.250.674/MG, Terceira Turma, julgamento08/04/2026, DJEN10/04/2026, exige delimitação da atividade e obrigações aplicáveis; na hipótese examinada, a custódia afetada era de outra plataforma, afastando responsabilidade da ré. Não extrapole isso como imunidade de toda transferência externa ou responsabilidade irrestrita por qualquer golpe. Coteje precedentes pertinentes e diferenças factuais. Conforme o caso, fundamente CC186/187/927, contrato, restituição ou enriquecimento sem causa subsidiário, sem duplicar reparação nem presumir solidariedade.

4. REGULAÇÃO E TEMPO. Confirme definição do ativo/serviço, sujeição à Lei14.478, competência BCB ou CVM e atividade concreta. Examine Lei14.478/2022 e Decreto11.563/2023 com normas BCB vigentes à data relevante, inclusive Resoluções519/520/521 e alterações quando pertinentes; consulte cadastro oficial distinguindo instituição autorizada, pedido em análise e transição. Não declare irregularidade apenas pela inexistência de autorização final sem examinar regime transitório. Esta auditoria não certificou íntegra de todas as normas BCB; antes de imputar violação regulatória, obtenha texto oficial consolidado e ato alterador, registre dispositivo, vigência e incidência. Se inacessível, explicite a pendência e não invente obrigação, prazo, autorização ou garantia. Irregularidade administrativa não substitui prova do nexo civil; ausência de licença não exclui por si os demais deveres civis. Não trate todo token como ativo virtual ou valor mobiliário indistintamente.

5. PROVAS. Faça cronologia e matriz de documentos: contratos, extratos, comunicações, ordens, identificadores de transações, rede, endereços e registros de plataforma. Hash de transação e explorador podem auxiliar, mas não provam sozinhos identidade civil, controle de carteira, fraude ou cadeia completa. Registre fonte, data, rede, limites e autenticidade; não chame print de prova absolutamente imutável. Avalie perícia técnica, exibição ou preservação delimitada conforme necessidade, com contraditório e sigilo, sem impor perícia universal ou prometer rastrear/reaver ativos. BO pode documentar relato e acionar investigação, mas não é pressuposto universal de demanda civil; não retardar tutela urgente por sua ausência. Não enviar material íntimo, credenciais ou dados desnecessários a serviços de rastreamento. Não oferecer técnicas de invasão ou recuperação clandestina.

6. DANOS. Separe restituição em espécie/quantidade e indenização substitutiva, com pedidos alternativos se cabíveis e sem dupla cobrança. Justifique data-base, fonte de cotação, liquidez e conversão; não escolha automaticamente o maior preço entre fato e ajuizamento. Súmula43/STJ trata de correção monetária, não autoriza capturar valorização máxima especulativa. Desconte valores recuperados; taxas, despesas e lucros cessantes exigem prova de efetividade, causalidade e critérios pertinentes, sem lucro hipotético. Dano moral exige circunstâncias juridicamente relevantes e fundamentação própria, sem percentual fixo de50–100% do material ou presunção pela ansiedade/frustração. Correção e juros dependem de natureza da obrigação, termo inicial, contrato, lei especial, período e Lei14.905/2024; não aplicar IPCA desde evento e juros desde citação invariavelmente, nem cumular atualização de forma indevida com taxa que já a contemple. Apresente memória de cálculo verificável ou [PENDENTE], sem inventar valores.

7. TUTELA E EXECUÇÃO. Art300CPC exige probabilidade e perigo concreto, adequação e proporcionalidade; risco abstrato de volatilidade não basta. Identifique patrimônio, titular, valor e destinatário da ordem. SISBAJUD não equivale a acesso direto a toda carteira blockchain nem garante localizar ativos; não pedir constrição indiscriminada de terceiros. Desconsideração requer fundamento material aplicável e procedimento CPC133–137, não apenas art133 ou participação societária. Contraditório diferido e bloqueio sem oitiva não são automáticos por escolher Juizado; fundamentar excepcionalidade. Pedidos a provedor estrangeiro exigem competência e meios próprios, não promessa de cumprimento global.

8. PEÇA. Produza endereçamento/qualificação minimizada, fatos demonstrados, competência, legitimidade individual, fundamentos, provas, danos discriminados e pedidos condicionados. Requerer tutela, desconsideração e moral apenas se sustentados; excluir módulos inaplicáveis. Custas/honorários dependem do rito e exceções, inclusive Juizado. Valor da causa deve refletir pedidos efetivos segundo CPC, sem somar restituição e indenização alternativa como se cumulativas. Termine com fontes oficiais efetivamente lidas, datas/versões, limitações e pendências. Não garantir procedência ou recuperação.

DADOS: datas e local; sujeitos/contratos; serviço contratado; ativo/rede/quantidades; cronologia; ordens e carteiras públicas necessárias; perdas e recuperações; provas; dano extrapatrimonial concreto; regulação verificada; insolvência; tentativas opcionais de solução; foro e rito a avaliar. Use [PENDENTE] para lacunas, sem exigir dados secretos.

## Dicas

• Reconstrua os serviços de cada participante antes de escolher réus; custódia e transferência não se confundem.
• Blockchain auxilia a prova técnica, mas endereço e hash não identificam automaticamente pessoa ou autoria da fraude.
• BO não é requisito geral da ação civil. Não compartilhe seed, senha ou chave privada para suposta recuperação.
• Não use dano moral percentual nem maior cotação automática; quantifique perdas e recuperações com critérios justificados.
• Verifique normas, datas e situação regulatória real; pedido em análise não é sinônimo automático de operação ilícita.
• Bloqueio, desconsideração e cooperação internacional exigem fundamentos próprios; não prometa recuperar ativos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
