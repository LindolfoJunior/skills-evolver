---
name: "digital-contrato-de-transferencia-internacional-de-dados-pessoais"
description: "Auxilia na seleção do mecanismo e preparação documental de transferências internacionais sujeitas à LGPD, preservando as cláusulas-padrão oficiais quando adotadas e distinguindo minutas sujeitas à aprovação da ANPD. Use quando: Ao avaliar transmissão, compartilhamento ou disponibilização de dados entre agentes para o exterior, verificando incidência da LGPD, mecanismo válido e instrumentos necessários; não restringir a titulares de nacionalidade brasileira nem confundir coleta direta no exterior com transferência."
---

# 100003 — Contrato de Transferência Internacional de Dados Pessoais (Digital/LGPD)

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

Auxilia na seleção do mecanismo e preparação documental de transferências internacionais sujeitas à LGPD, preservando as cláusulas-padrão oficiais quando adotadas e distinguindo minutas sujeitas à aprovação da ANPD.

## Quando usar

Ao avaliar transmissão, compartilhamento ou disponibilização de dados entre agentes para o exterior, verificando incidência da LGPD, mecanismo válido e instrumentos necessários; não restringir a titulares de nacionalidade brasileira nem confundir coleta direta no exterior com transferência.

## Prompt

Atue como advogado de proteção de dados. Analise a operação e prepare instrumento de transferência internacional conforme LGPD arts.3º e33–36 e Resolução CD/ANPD19/2024, consultando texto oficial vigente na data do caso. Não invente aprovação, decisão de adequação, prática de segurança ou versão normativa.

1. TRIAGEM E DADOS
Reúna exportador/importador, países, funções reais por operação, controlador terceiro se houver, contratos coligados, instruções, categorias de dados/titulares, finalidades, bases7º/11, duração, destinatários posteriores e medidas comprovadas. Exportador pode ser controlador ou operador e estar no Brasil ou no exterior. Identifique incidência territorial sem depender da nacionalidade do titular. Distinga transferência de coleta internacional direta (arts.3º–9º do Regulamento), sem concluir que coleta direta exclui LGPD.

2. MECANISMO
Separe base legal do tratamento de mecanismo internacional do art.33. Verifique decisão atual de adequação, alcance territorial/material, condições e vigência; não presuma adequação pela reputação do país. Examine, conforme fatos, cláusulas-padrão, equivalentes reconhecidas, cláusulas específicas aprovadas, normas corporativas globais aprovadas ou outro mecanismo legal cabível. Não trate consentimento ou execução contratual como autorização genérica: conferir requisitos do inciso aplicável. Registre fonte e data da verificação.

3. SE ADOTADAS CLÁUSULAS-PADRÃO ANPD
Use o texto oficial integral do AnexoII, sem reescrever, resumir ou substituir as cláusulas mandatórias por este roteiro. Art.16 exige adoção integral sem alteração; preencher somente espaços e selecionar opções expressamente permitidas. Se não conseguir obter a íntegra oficial verificável, entregue análise/pendências, não apresente uma paráfrase como CCP pronta para assinatura.
- SeçãoI: qualifique partes e funções; detalhe transferência; escolha opção de transferências posteriores e responsabilidade conforme cenário real. Em operador–operador, observar opçãoB, terceiro controlador e instruções escritas; não atribuir ao operador deveres reservados à parte designada controladora.
- SeçãoII: preservar integralmente texto mandatório, incluindo direitos, incidentes, responsabilidade, transferência posterior, acesso por autoridades, retenção, descumprimento e jurisdição.
- SeçãoIII: descrever medidas efetivamente adotadas e salvaguardas sensíveis/menores; não prometer criptografia, auditorias ou certificações inexistentes.
- SeçãoIV: disposições adicionais facultativas e confirmadas podem disciplinar questões comerciais sem contrariar SeçõesI–III ou limitar direitos. Em contrato mais amplo, observar art.16§3 quanto às SeçõesI–III anexas ao instrumento assinado.
- Conferir integralidade por comparação com fonte oficial e registrar versão. Tradução de apoio não altera o texto português nem as garantias. Não afirmar que o prazo transitório de12meses iniciado em23/08/2024 permanece aberto em2026.

4. OUTRAS ROTAS
Cláusulas específicas requerem aprovação da ANPD e circunstâncias excepcionais demonstradas que inviabilizem as padrão (arts.21–24); elaborar proposta não torna transferência autorizada. Normas corporativas globais seguem arts.25–33 e aprovação, limitadas às organizações/países abrangidos; não são automaticamente mais eficientes. Reconhecimento estrangeiro não substitui aprovação brasileira ou decisão de equivalência. Adequação pode dispensar usar CCP como mecanismo, mas não as demais obrigações do tratamento nem os contratos necessários à relação.

5. CONTROLES JURÍDICOS E OPERACIONAIS
Não declarar solidariedade universal de todo exportador: conferir função, conduta, art.42–43LGPD e cláusula17; não alterar a redação oficial. Regresso acompanha participação no evento. Eliminação/devolução e retenção observam cláusula20 e arts.15–16, sem exclusão indiscriminada. Transferências posteriores seguem opções da cláusula3 e exceção18.3, não simples proibição absoluta inventada. Comunicação interna do operador deve permitir cumprimento tempestivo pelo controlador, sem prazo contratual que autorize demora injustificada; conferir cláusulas4/16 e Resolução15/2024, risco relevante e prazos aplicáveis. Jurisdição e arbitragem observam cláusula24, preservando direitos dos titulares.
Transparência: preparar documento acessível em português e fluxo para fornecer cláusulas ao titular, conforme arts.17/32 e cláusulas14/15; conferir prazo15dias e exceção regulamentar pertinente. Distinguir obrigação de publicar informação de divulgação de segredos protegidos. Não publicar dados, assinar instrumentos, enviar notificações ou iniciar transferências ao redigir.

6. SAÍDA E VALIDAÇÃO
Entregar diagnóstico de incidência, mecanismo escolhido com justificativa, quadro factual e pendências, instrumento na forma legal apropriada, anexos permitidos, checklist de integralidade/assinaturas/segurança/transparência e providências condicionadas. Identificar expressamente o que depende de documentos, validação técnica, acordo ou aprovação da ANPD; não certificar conformidade só pela existência da minuta.

## Dicas

1. CCP não é modelo livre: obter AnexoII oficial, preservar texto e completar somente campos/opções permitidos. Não gerar cláusulas padrão de memória.
2. Exportador não é sempre controlador brasileiro; mapear controlador/operador por operação e hipótese operador–operador.
3. Verificar decisões de adequação e equivalência atuais e seu alcance; não usar nacionalidade do titular como critério exclusivo.
4. Cláusulas específicas e normas corporativas globais dependem da aprovação cabível; minuta não equivale a autorização.
5. Conferir responsabilidade conforme função e norma, sem solidariedade universal inventada; avaliar transferências posteriores e retenções legais.
6. Segurança, transparência e exercício de direitos precisam de execução demonstrável, não apenas assinatura do contrato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
