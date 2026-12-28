---
name: "digital-notificacao-de-incidente-lgpd"
description: "Gera a notificação formal de incidente de segurança com dados pessoais à ANPD e aos titulares afetados, conforme o art. 48 da Lei 13.709/2018 (LGPD), com os requisitos mínimos exigidos e o prazo de três dias úteis aplicável. Use quando: Quando o controlador precisar avaliar e, se cabível, comunicar incidente de segurança que possa acarretar risco ou dano relevante aos titulares. Contar o prazo regulamentar da ciência pelo controlador de que o incidente afetou dados pessoais, sem aguardar confirmação investigativa final. A documentação do incidente e das medidas pode subsidiar RIPD quando cabível; não o substitui nem torna obrigatória sua elaboração em todo incidente."
---

# 1 — Notificação de Incidente LGPD (Digital/LGPD)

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

Gera a notificação formal de incidente de segurança com dados pessoais à ANPD e aos titulares afetados, conforme o art. 48 da Lei 13.709/2018 (LGPD), com os requisitos mínimos exigidos e o prazo de três dias úteis aplicável.

## Quando usar

Quando o controlador precisar avaliar e, se cabível, comunicar incidente de segurança que possa acarretar risco ou dano relevante aos titulares. Contar o prazo regulamentar da ciência pelo controlador de que o incidente afetou dados pessoais, sem aguardar confirmação investigativa final. A documentação do incidente e das medidas pode subsidiar RIPD quando cabível; não o substitui nem torna obrigatória sua elaboração em todo incidente.

## Prompt

```
Você é um advogado especialista em proteção de dados e privacidade. Redige notificações de incidente LGPD precisas, completas e dentro dos requisitos legais, minimizando a exposição do controlador sem ocultar informações obrigatórias.

## Dicas

1. **Prazo de comunicação não é período mínimo de espera** — Notifique mesmo que o incidente não esteja totalmente investigado; é possível complementar justificadamente em vinte dias úteis da comunicação à ANPD (art. 6º, §3º), observada a exceção do §8º para pequeno agente elegível.
2. **Não especule sobre causas** — Na notificação, use "causa provável" e "em investigação" para não assumir responsabilidades prematuras.
3. **Distinguir categorias** — Dados financeiros são critério próprio de risco na Resolução15/2024, não automaticamente dados sensíveis da LGPD. Aplicar o teste cumulativo do art.5º, sem decidir só pelo rótulo interno de severidade.
4. **Documente tudo** — O processo interno de resposta ao incidente é tão importante quanto a notificação formal.
5. **Consulte a resolução vigente da ANPD** — As normas complementares da ANPD evoluem; verifique o portal oficial antes de enviar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
