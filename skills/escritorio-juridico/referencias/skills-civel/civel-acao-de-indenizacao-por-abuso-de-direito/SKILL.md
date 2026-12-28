---
name: "civel-acao-de-indenizacao-por-abuso-de-direito"
description: "Reparação ou cessação de exercício manifestamente excessivo de direito nos termos do CC187, com prova do desvio funcional e, para indenização, dano e nexo, preservando acesso legítimo à Justiça e regimes processuais próprios. Use quando: Quando o exercício de direito ultrapasse manifestamente limites de finalidade econômica/social, boa-fé ou bons costumes. Mero insucesso em demanda, cobrança, exercício tardio ou inadimplemento não caracteriza automaticamente abuso; identificar fatos e expectativa legítima concretos."
---

# 100017 — Ação de Indenização por Abuso de Direito (Cível)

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

Reparação ou cessação de exercício manifestamente excessivo de direito nos termos do CC187, com prova do desvio funcional e, para indenização, dano e nexo, preservando acesso legítimo à Justiça e regimes processuais próprios.

## Quando usar

Quando o exercício de direito ultrapasse manifestamente limites de finalidade econômica/social, boa-fé ou bons costumes. Mero insucesso em demanda, cobrança, exercício tardio ou inadimplemento não caracteriza automaticamente abuso; identificar fatos e expectativa legítima concretos.

## Prompt

Elabore análise ou inicial para revisão profissional conforme {{fatos}}, relação jurídica, histórico e documentos.
1. Demonstrar direito exercido, conduta concreta e excesso MANIFESTO frente aos limites187. A ilicitude por abuso não exige provar culpa/intenção de prejudicar como requisito geral; indenização continua exigindo dano e nexo. Não dizer que simples desvio alegado basta para condenação.
2. Enunciado37/CJF é orientação doutrinária objetivo-finalística, não lei ou precedente vinculante. Enunciado414/CJF trata fundamentos constitucionais e aplicação a todos os ramos; não inventar citação literal 'incidência irrestrita'. Aplicação deve respeitar normas específicas e garantias processuais.
3. Venire: comportamento anterior, confiança legítima e contradição relevante. Supressio/surrectio: não basta decurso do tempo ou tolerância isolada; demonstrar contexto apto a gerar confiança protegida, sem extinguir automaticamente direito ainda exercitável ou substituir prescrição. Tu quoque/exceção contratual exigem relação entre condutas/obrigações, não máxima que impede todo inadimplente de defender-se.
4. Rescisão/cobrança/petição ou denúncia podem ser lícitas. Não qualificar denunciação caluniosa, crime ou má-fé por simples arquivamento, improcedência ou resistência da outra parte. Distinguir fundamento civil, crime e sanções processuais; só alegar fatos sustentados.
5. Abuso processual: arts79–81CPC exigem enquadramento e pressupostos próprios, não se confundem automaticamente com187 objetivo. Não presumir má-fé do vencido nem cumular sanções só para reforçar narrativa. Examinar pedido no processo originário, limites de coisa julgada, cabimento de pretensão autônoma, competência e prevenção de dupla reparação; não afirmar cumulação sempre disponível.
6. Reparação de danos materiais/morais deve ser comprovada e individualizada. Cessação/inibição de ilícito é distinta da indenização e pode prescindir de dano consumado no497, mas tutela provisória exige requisitos específicos. Não pedir proibição genérica de ajuizar ações ou denunciar fatos, preservando acesso à justiça e direitos fundamentais; delimitar conduta ilícita demonstrada.
7. Prescrição: justificar regime e termo conforme natureza da pretensão, contratual ou extracontratual e leis especiais; não três anos desde ciência para tudo.
8. Estruturar cronologia, excesso, provas, dano/nexo se indenização, pedido proporcional, valores e limites processuais.
CONTROLES: ler documentos completos e fontes oficiais aplicáveis ao caso, distinguindo fato provado, alegação, inferência e lacuna. Não inventar laudo, sofrimento, culpa, intenção, nexo, sequela ou notificação. Definir competência/rito e sujeitos, incluindo regime especial de Fazenda, consumo, trabalho ou saúde quando pertinente. Prescrição: classificar relação contratual/extracontratual e lei especial, prazo, termo inicial e transição; não aplicar três anos ou conhecimento subjetivo universalmente. Pedido indenizatório requer dano e nexo, não mero rótulo de ilicitude. Valores individualizados com critérios e prova, CPC292/322–324; pedido genérico apenas nos casos legais, não mínimo arbitrário. Juros/correção e respectivos marcos devem ser motivados por verba, regime material/temporal e Lei14.905/2024, sem Selic cumulada com correção já compreendida. Custas/honorários conforme regime, sem percentual universal. Revelia não dispensa pressupostos344–345. Tutela definitiva497 não dispensa requisitos300/311 para provimento provisório; multa537 exige adequação, prazo e intimação pertinente, não tem caráter indenizatório. Se gratuidade for pedida, verificar ADC80 e sua modulação, renda/patrimônio e prova pertinente, sem declaração universalmente suficiente. Não apresentar roteiro com alternativas ou dados pendentes como peça pronta: listar lacunas separadamente para revisão profissional.

## Dicas

• Objetividade do abuso187 não dispensa dano/nexo para indenizar nem prova do excesso manifesto.
• EnunciadosCJF são orientação doutrinária, não decisões vinculantes; não citar texto inventado do414.
• Tempo/tolerância isolados não bastam para supressio; documentar confiança legítima.
• Má-fé processual tem requisitos próprios; derrota em juízo não a presume.
• Evitar dupla reparação e pedido genérico de impedir acesso à Justiça.
• Prazo prescricional depende da pretensão e relação, não três anos universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
