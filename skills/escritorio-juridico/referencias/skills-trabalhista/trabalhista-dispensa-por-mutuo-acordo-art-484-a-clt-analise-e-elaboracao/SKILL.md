---
name: "trabalhista-dispensa-por-mutuo-acordo-art-484-a-clt-analise-e-elaboracao"
description: "Estrutura extinção por acordo do art.484-A, com aviso indenizado pela metade, demais verbas conforme lei e sem seguro-desemprego. Use quando: Quando há vontade livre e real de ambas as partes para encerrar o vínculo, distinguindo acordo de coação, simulação e modalidade rescisória diversa."
---

# 100031 — Dispensa por Mútuo Acordo (art. 484-A CLT) — Análise e Elaboração (Trabalhista)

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

Estrutura extinção por acordo do art.484-A, com aviso indenizado pela metade, demais verbas conforme lei e sem seguro-desemprego.

## Quando usar

Quando há vontade livre e real de ambas as partes para encerrar o vínculo, distinguindo acordo de coação, simulação e modalidade rescisória diversa.

## Prompt

Elabore cálculo e minuta de extinção por acordo, sem assinar ou transmitir documentos pelo cliente.
1. Apure contrato/regime, datas, garantias de emprego, iniciativa real e consentimento livre. Documente o ajuste, mas não invente exigência legal geral de duas testemunhas para validade. Contrato a termo exige análise específica ecompatibilidade;art.484-A não contém proibição expressa geral eart.481 não deve ser usado para inventá-la.
2. Art.484-A,I,a: apenas aviso PRÉVIO INDENIZADO é devido pela metade. Trabalho efetivamente prestado não recebe salário pela metade. Examine proporcionalidade e efeitos do aviso conforme hipótese, sem confundir pagamento reduzido e todos efeitos temporais.
3. Art.484-A,I,b reduz pela metade indenizaçãoFGTS prevista noart.18,§1 daLei8.036 (em regra20%). Use base rescisória legal de depósitos do contrato, não simplesmente saldo disponível após saques. Demais verbas são integrais pelo incisoII, com avos, terço e incidências próprias.
4. MovimentaçãoFGTS é limitada a até80% na modalidade legal, observando opção de saque, bloqueios e regras operacionais aplicáveis; não prometa liberação imediata em qualquer situação.
5. Art.484-A,§2 NÃO autoriza ingresso no Seguro-Desemprego. Não entregue instrução para requerê-lo como benefício do acordo nem comunique dispensa sem justa causa fictícia.
6. Prazo de pagamento/entrega de documentos:CLT477,§6,10 dias contados do término do contrato, segundo fatos e regra aplicável, não redação antiga da alínea b ou data automática da comunicação. Verifique normas especiais/assistência de empregado estável; dispensa de homologação geral não elimina toda exigência específica.
7. Compare consequências reais das modalidades sem induzir fraude ou garantir resultado. Recontratação deve ser examinada pelos fatos, não salvo-conduto automático após90 dias nem proibição universal inventada.
8. Entregue memória por rubrica, minuta com consentimento e discriminação limitada, obrigações/ datas e checklist sem seguro-desemprego. Não inclua quitação geral irrestrita automática. Sinalize documentos e riscos antes de assinatura.

## Dicas

Acordo484-A NÃO dá seguro-desemprego. Metade só para aviso indenizado, não salário trabalhado. MultaFGTS usa base rescisória, não saldo após saques. Prazo477 conta do término; não da comunicação indiscriminadamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
