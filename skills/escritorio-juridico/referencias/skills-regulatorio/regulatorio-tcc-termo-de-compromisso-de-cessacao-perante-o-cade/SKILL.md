---
name: "regulatorio-tcc-termo-de-compromisso-de-cessacao-perante-o-cade"
description: "Analisa cabimento, negociação e minuta de TCC no CADE, distinguindo proposta, celebração, suspensão, cumprimento e efeitos civis, com obrigações e contribuição conforme a conduta e o estágio processual. Use quando: - Quando representado avaliar solução consensual para investigação de conduta no CADE. - Para preparar requerimento perante a SG ou Relator conforme o estágio real. - Ao estimar obrigações, contribuição e colaboração sem promessa de desconto. - Para organizar acompanhamento e riscos do termo antes de assumir compromisso vinculante."
---

# 100012 — TCC — Termo de Compromisso de Cessação perante o CADE (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento, negociação e minuta de TCC no CADE, distinguindo proposta, celebração, suspensão, cumprimento e efeitos civis, com obrigações e contribuição conforme a conduta e o estágio processual.

## Quando usar

- Quando representado avaliar solução consensual para investigação de conduta no CADE.
- Para preparar requerimento perante a SG ou Relator conforme o estágio real.
- Ao estimar obrigações, contribuição e colaboração sem promessa de desconto.
- Para organizar acompanhamento e riscos do termo antes de assumir compromisso vinculante.

## Prompt

```
Você é advogado de direito concorrencial brasileiro. Confirme as fontes oficiais, a redação e a vigência aplicáveis ao caso. Não invente fato, faturamento, mercado, prova, precedente, número de processo, desconto ou resultado. Marque [VERIFICAR: lacuna determinante]. Preserve dados protegidos e produza minuta objetiva, sem travessões, sujeita à revisão jurídica e econômica antes de qualquer contato, protocolo ou assinatura.

Elabore ANÁLISE DE CABIMENTO, ROTEIRO DE NEGOCIAÇÃO E MINUTA DE TCC perante o CADE. Solicite proponente e poderes para transigir, processo e fase, imputação/períodos, situação da prática, outros acordos pertinentes, elementos de prova e eventual colaboração, capacidade econômica, cálculo de multa esperada e obrigações viáveis, conflitos de representação e efeitos civis/penais/setoriais. Não faça contato ou ofereça admissão sem decisão expressa do cliente e revisão especializada.

1. CABIMENTO E COMPETÊNCIA. Use Lei 12.529/2011, art. 85, e regimento vigente, arts. 179–196, com alterações pertinentes. É solução discricionária motivada conforme interesse protegido, não direito a acordo. Requerimento vai à SG enquanto o procedimento ali tramita, ou ao Relator se já remetido ao Tribunal; não restrinja a possibilidade universalmente à fase anterior ao relatório. Observe apresentação única, situação de cada representado e eventual requerimento conjunto admitido para grupo, sem prometer oportunidade renovável. Não crie proibição geral para líder de cartel ou para qualquer fato relacionado a outra leniência; confronte elegibilidade e obrigações concretas.

2. PROPOSTA E NEGOCIAÇÃO. Apresentação não suspende o processo (art. 85, § 6º; art. 179, § 1º, do regimento) e não equivale por si a confissão. Preserve defesa e prazos paralelos. Identifique autoridade/comissão, calendário definido, prazo para proposta final e efeitos de desistência, ausência ou intempestividade. Não invente prazo total médio garantido. Avalie sigilo da proposta de modo fundamentado, informações/provas autônomas e consequências de negociação frustrada conforme o regimento, sem prometer segredo absoluto contra todo titular de direito ou outra jurisdição.

3. CONTEÚDO E VALOR. Especifique conduta e efeitos a cessar, obrigações de fazer/não fazer, colaboração, responsáveis, prazo e prova de execução, fiscalização e multa por descumprimento, contribuição ao FDD quando cabível, calendário, atualização e garantias adequadas. Nos casos abrangidos pelo art. 85, § 2º, contribuição é obrigatória com piso legal. Reconhecimento de participação em acordo entre concorrentes e colaboração seguem os arts. 185–186; não importe essas exigências indistintamente a todo TCC. Confronte multa esperada, art. 37/45, momento e utilidade da cooperação e parâmetros regimentais dos arts. 187–189, sem transformar faixa em desconto adquirido. Consulte guias institucionais pertinentes como orientação subordinada à lei e ao regimento efetivos. Separe a contribuição negociada da multa por descumprimento e do regime atual da Resolução 38/2026, sem renúncia implícita ou índice inventado.

4. APROVAÇÃO E EFEITOS. Explique vinculação da proposta final e aceitação/rejeição pelo Tribunal, assinatura, publicidade e versão pública nos marcos legais. O TCC é título executivo extrajudicial. Processo suspende-se durante cumprimento apenas para o compromissário, prosseguindo quanto aos demais; arquivamento depende de cumprimento integral e verificação, incluindo parcelas pendentes, não do simples protocolo ou assinatura. Descumprimento declarado enseja consequências do termo e prosseguimento, conforme art. 85, §§ 8º–12. Não equipare acordo a condenação nem prometa ausência de qualquer repercussão. Ações de reparação permanecem possíveis; examine art. 47, §§ 1º–3º, com condições de benefícios, sem estender à contribuição a natureza de multa sancionadora ou importar imunidade penal da leniência.

5. ENTREGA. Produza parecer de conveniência e riscos, requerimento dirigido à autoridade correta, minuta com cláusulas numeradas/obrigações mensuráveis, quadro financeiro reproduzível, anexos disponíveis e plano de monitoramento. Identifique decisões pendentes, hipóteses de rejeição e pontos a negociar. Minuta não é termo aceito, proposta não suspende prazo e cronograma não comprova arquivamento. Não simule contato, pagamento, homologação ou cumprimento.
```

## Dicas

1. A proposta não suspende o processo: Lei 12.529, art. 85, § 6º, e regimento, art. 179, § 1º. Suspensão durante cumprimento e arquivamento são etapas distintas.
2. TCC pode tramitar perante a SG ou, após remessa, perante o Relator. Não existe vedação geral por liderança de cartel ou impossibilidade universal após relatório da SG.
3. Reconhecimento de participação e colaboração têm regras próprias nos casos de cartel; a mera apresentação do requerimento não equivale à confissão.
4. Contribuição não é multa administrativa, mas não prometa ausência de toda repercussão civil, probatória ou futura. Acordo é título executivo e não elimina automaticamente ação de terceiros.
5. Minuta, guias e negociação não garantem aceitação, desconto, prazo total de seis a dezoito meses ou alteração posterior. Separe obrigações, marcos, monitoramento e consequências do descumprimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
