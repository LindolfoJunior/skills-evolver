---
name: "civel-desconsideracao-da-personalidade-juridica"
description: "Prepara pedido de desconsideração direta ou inversa com individualização dos atingidos, regime material aplicável e procedimento dos arts.133–137 do CPC; distingue teoria maior e menor sem automatizar responsabilidade por insolvência. Use quando: Quando fatos e provas satisfizerem o regime material aplicável: art.50 CC ou art.28 CDC, conforme relação jurídica. Insolvência ou grupo econômico isolados não bastam na teoria maior. Pedido na inicial dispensa incidente autônomo e exige citação; em processo em curso, observar incidente. Desconsideração inversa: CC50§3 e CPC133§2, não Súmula596/STJ (alimentos avoengos)."
---

# 33 — Desconsideração da Personalidade Jurídica (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de desconsideração direta ou inversa com individualização dos atingidos, regime material aplicável e procedimento dos arts.133–137 do CPC; distingue teoria maior e menor sem automatizar responsabilidade por insolvência.

## Quando usar

Quando fatos e provas satisfizerem o regime material aplicável: art.50 CC ou art.28 CDC, conforme relação jurídica. Insolvência ou grupo econômico isolados não bastam na teoria maior. Pedido na inicial dispensa incidente autônomo e exige citação; em processo em curso, observar incidente. Desconsideração inversa: CC50§3 e CPC133§2, não Súmula596/STJ (alimentos avoengos).

## Prompt

Atue como advogado civilista. Produza análise, minuta condicional e checklist com fontes oficiais atualizadas. Não invente prova, precedentes, fraude ou vínculo societário; marcar [VERIFICAR]. Revisão profissional antes do protocolo.

1. TRIAGEM
Identificar obrigação, fase, partes, pessoa jurídica, sócios/administradores, datas, direção direta/inversa, relações de consumo e regime especial eventualmente aplicável. Não exigir tentativas executivas esgotadas como condição universal nem usar busca negativa como prova automática de abuso.
2. REGIME MATERIAL
Art.50 CC: abuso por desvio de finalidade OU confusão patrimonial; individualizar administradores/sócios beneficiados direta ou indiretamente. Conferir definições dos §§1–2 e atos/documentos efetivos; mera utilização de bem empresarial ou operação entre partes não prova automaticamente confusão. §3 admite inversa; §4 grupo econômico isolado não basta; §5 mera expansão ou alteração da finalidade original não configura desvio. Considerar temporalidade da Lei13.874/2019, sem aplicar nova disciplina retroativamente sem análise.
Art.28§5 CDC: justificar relação de consumo e obstáculo ao ressarcimento; dispensa abuso/fraude não significa atingir qualquer pessoa. Segundo STJ, não alcança administrador não sócio por mera teoria menor; sócio sem gestão não é automaticamente responsável, ressalvada contribuição ao menos culposa para atos de administração. Identificar funções e contribuição efetiva. Não confundir responsabilidade direta por ato próprio (186/927 ou regime especial) com desconsideração.
3. PROCEDIMENTO E TUTELA
CPC133: requerimento da parte ou MP quando legitimado; §2 inversa.134: fases processuais e demonstração específica dos pressupostos (§4). Se pedido já na inicial, não instaurar incidente separado nem suspender automaticamente: citar sócio/PJ conforme§2. Se incidente, comunicação ao distribuidor (§1) e suspensão§3, preservadas medidas urgentes legalmente cabíveis.135: citar destinatário correto para manifestação/provas, prazo legal15dias úteis, com cálculo concreto e regime de intimação/prazos especiais aplicável.136: decisão interlocutória; agravo de instrumento1015IV em primeiro grau, agravo interno se decidida pelo relator (136parágrafo único).
Tutela cautelar exige requisitos concretos300, proporcionalidade, limite e identificação dos bens; não decorre da simples instauração. SISBAJUD para ativos financeiros; RENAJUD veículos, não imóveis. Contraditório diferido só se justificado, não padrão.
137 não torna toda alienação posterior automaticamente fraudulenta. Individualizar ato e requisitos da fraude à execução, marco pertinente do792§3 e contraditório do terceiro792§4, sem apagar direitos protegidos.
4. REDAÇÃO
Endereçar ao órgão competente do processo ou inicial, inclusive federal se aplicável. Relatar apenas fatos demonstrados; separar hipótese maior/menor/inversa. Formular pedidos compatíveis com fase, destinatários, direção e alcance de relações obrigacionais específicas, sem dissolver universalmente personalidade jurídica. Se conhecimento, não pressupor execução existente. Cautelar apenas comprovada; constrição definitiva sujeita ao procedimento e decisão.
5. CUSTOS E CONTROLE
Não prometer incidente sem sucumbência: Corte Especial, REsp2.072.206/SP, julgado13/02/2025, admite honorários na rejeição que impede inclusão do terceiro; examinar desfecho, causalidade e base/critério aplicável, sem percentual automático em qualquer hipótese. Conferir eventual evolução jurisprudencial e recorte temporal.
Checklist: atos societários, poderes de gestão, benefício/contribuição, extratos/documentos lícitos, datas/transferências, obrigação e valor, citação, provas, prazo, medidas menos gravosas e recurso pertinente. No follow-up, não iniciar penhora por mera propositura; verificar decisão/efeitos/defesa e alcance. Dados ausentes: [processo], [teoria e relação], [atingidos e funções], [atos/datas/provas], [direção], [valor], [urgência], [regime e competência].

## Dicas

Não usar Súmula596/STJ para desconsideração. Diferenciar insuficiência patrimonial de abuso e teoria menor de responsabilização irrestrita. Individualizar atingidos, fundamento material e prova; avaliar honorários no insucesso e contraditório antes de bloqueios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 33 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
