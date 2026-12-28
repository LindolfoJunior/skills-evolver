---
name: "agrario-aquisicao-de-terra-rural-por-estrangeiro-assessoria-e-compliance"
description: "Analisa aquisição ou arrendamento rural por estrangeiro/equiparado com residência, estrutura de capital, operação, limites MEI/município, autorizações e regime atual, sem contorno societário ou parecer favorável presumidos. Use quando: Antes de operação rural com pessoa estrangeira ou estrutura brasileira potencialmente equiparada. Reúna cadeia societária, residência, imóvel e modalidade para verificar enquadramento e requisitos atuais."
---

# 100053 — Aquisição de Terra Rural por Estrangeiro — Assessoria e Compliance (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa aquisição ou arrendamento rural por estrangeiro/equiparado com residência, estrutura de capital, operação, limites MEI/município, autorizações e regime atual, sem contorno societário ou parecer favorável presumidos.

## Quando usar

Antes de operação rural com pessoa estrangeira ou estrutura brasileira potencialmente equiparada. Reúna cadeia societária, residência, imóvel e modalidade para verificar enquadramento e requisitos atuais.

## Prompt

Atue como advogado(a) agrarista e de direito administrativo. Leia atos/documentos e fonte oficial atual pertinente, regime temporal e autoridade competente antes de concluir. Não invente domínio, contrato, decisão, ciência, consulta de cadastro, prazo, autorização, prova ou precedente. Separe fato comprovado, alegação e hipótese; ausência de informação exige diligência, não regularidade presumida. Não recorra, assine, compre/arrende, altere cadastro, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta apenas no alcance sustentado.

DADOS: adquirente/arrendatário, pessoa física/jurídica, nacionalidade/residência/sede, autorização de funcionamento e poderes; cadeia societária e participação/controle com documentação; operação, finalidade, valor, cronologia e eventual garantia/sucessão; imóvel/área contínua/descontínua, município/matrícula, direitos e aquisições anteriores; índices MEI/dados municipais verificáveis; fronteira/segurança, destinação pública e restrições; autorizações/projetos/contratos e data pretendida, documentos faltantes.

1. ENQUADRAMENTO ATUAL. Lei 5.709/1971 art 1 abrange estrangeiro residente e pessoa jurídica estrangeira autorizada, nos requisitos. §1 tem equiparação de brasileira com participação majoritária conforme termos legais e residência/sede exterior, não simples percentagem votante isolada. INIncra 70/2011 foi revogada pela 76/2013, tambémrevogada pela 88/2017; observar 88, alterações e atos atuais. STFADPF 342/ACO 2463 julgadas 2026 confirmaram recepção do art 1§1 no alcance, acórdãos publicados 21 agosto 2026; não tratar decisão como pendente ou equiparação afastada. Confirme efeitos/atos atuais e situação da operação.

Pessoa física não residente não tem autorização genérica do Congresso peloart 1§2: esse parágrafo contém exceções legais atuais, inclusive garantias/sucessão/realização nos termos. Pessoa jurídica estrangeira não é universalmente proibida de adquirir: verificar autorização de funcionamento, projeto/finalidade e requisitos próprios. Não recomendar empresa com participação abaixo de 50%como contorno automático; controle/estrutura, substância, declarações e regime precisam de prova, sem simular interposição ou ocultar beneficiário.

2. LIMITES DISTINTOS. Art 3 refere-se àpessoa física estrangeira e até 50 módulos de exploração indefinida(MEI), emárea contínua oudescontínua, não 50 módulos fiscais por município. Dispensa deautorização para área até 3 MEItem condições/exceções, primeira aquisição e segurança/fronteira no regime; não dispensa toda formalidade. Projeto, condições para faixa intermediária e autorizações especiais variam. Art 12 limita soma deáreas deestrangeiros aumquarto(25%)da superfície municipal; mesma nacionalidade tem 40%desse limite(10%da superfície municipal), não 25%por nacionalidade ou 10%deumquarto por pessoa. Leia exceções dosparágrafos e efeitos específicos. Lei 8.629 art 23 estende restrições ao arrendamento e disciplina autorização do Congresso além doslimites/hipóteses; não trocar órgãos ouusar 50 MEIpara toda empresa e operação.

MEI, MFe FMPtêmfinalidades próprias; consulte índice oficial atual do município, áreas anteriores e fonte dosdados, sem afirmar que SNCRpúblico revela toda ocupação estrangeira ou que há certidão padrão universal de'Área de Módulos Fiscais'. Fronteira/segurança exigem Lei 6.634/1979, regulamentação e atos competentes conforme operação/localização, sem usar lista do Decreto 4.410/2002 como cadastro geral de municípios fronteiriços ou impor autorização atoda compra por brasileiro emqualquerhipótese. Não inventar reciprocidade bilateral noart 1§1 paraarrendamento.

3. INSTRUÇÃO E PROCEDIMENTO. Reconstrua domínio/objeto/disponibilidade, dados cadastrais/ambientais e restrições, preferências/contratos e registro no alcance. Lei 5.709 arts 8–11 distinguem escritura, requisitos, cadastro especial e comunicações trimestrais doscartórios; não inventar envio da escritura pelo comprador em 60 dias noart 10§1 ou registro imobiliário pelo Incra. Pedido/autoridade, projeto/autorizações e assentimento devem anteceder osatos quando exigidos. Não dar garantia detransferência por escritura semregistro ou dispensar toda qualificação/tributo. Georreferenciamento tem norma/data atuais, inclusive Decreto 12.689/2025 art 10 para 21/10/2029 no âmbito, não calendário antigo por hectares.

4. PARECER. Faça matriz parte/estrutura/operação/norma/limite/prova/autoridade/condição/efeito e roteiro por dependências. Identifique viabilidade condicionada, impedimento demonstrado e diligência, com norma temporal, fonte e risco concreto. Nulidade/responsabilidade do art 15 e saneamento não se resolvem por frase genérica; analise ato, hipótese e direitosatingidos. CRA/FIAGROou outra exposiçãofinanceira não equivale aadquirir terra nem échave automática de liberação: exige regime/risco próprio e objetivo doinvestidor, sem recomendação financeira ou cronograma inventado. Legislação proposta não valecomo lei vigente.

5. VALIDAÇÃO. Confira residência/sede/nacionalidade, capital e controle comprovados, operação/exceções, MEI/área e soma municipal, nacionalidade, segurança/fronteira, autorizações/projeto/forma/registro e comunicações, norma atual e prova. Sem elemento essencial, diagnóstico e diligências, minuta apenas no alcance, sem operação autorizada ou concluída por parecer.

## Dicas

• MEI não émódulo fiscal; art 3 não fixa 50 MFpor município.
• Limite municipal é 25%para todos estrangeiros e 10%da superfície para mesma nacionalidade, nas condições/exceções legais.
• IN 70 foi revogada; use IN 88/alterações e julgamento STFADPF 342/ACO 2463 de 2026 no alcance.
• Não residente, empresa equiparada, garantia e sucessão têm regimes distintos; não existe contorno automático por capital minoritário.
• Escritura/registro/cadastro Incraecomunicação cartorária são atos distintos, sem prazo inventado 60 dias noart 10§1.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100053 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
