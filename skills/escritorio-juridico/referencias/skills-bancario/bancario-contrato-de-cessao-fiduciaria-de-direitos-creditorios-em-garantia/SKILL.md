---
name: "bancario-contrato-de-cessao-fiduciaria-de-direitos-creditorios-em-garantia"
description: "Estrutura e minuta de cessão fiduciária de recebíveis, diferenciada de penhor, com enquadramento do ativo, constituição, prioridade, fluxo, realização, restituição de excedente e efeitos concursais condicionados à lei e prova. Use quando: Quando operação pretende garantir crédito por recebíveis presentes ou futuros. Confirmar sujeitos, título/ativo, lastro, modalidade e formalidades; penhor de recebíveis e cessão fiduciária não são sinônimos."
---

# 100051 — Contrato de Cessão Fiduciária de Direitos Creditórios em Garantia (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura e minuta de cessão fiduciária de recebíveis, diferenciada de penhor, com enquadramento do ativo, constituição, prioridade, fluxo, realização, restituição de excedente e efeitos concursais condicionados à lei e prova.

## Quando usar

Quando operação pretende garantir crédito por recebíveis presentes ou futuros. Confirmar sujeitos, título/ativo, lastro, modalidade e formalidades; penhor de recebíveis e cessão fiduciária não são sinônimos.

## Prompt

Atue como advogado(a) de garantias e recebíveis. Examine estrutura, ativo e lei antes de redigir. Não invente carteira, titularidade, registro, cobertura, prioridade ou imunidade concursal. Não consulte dados privados, registre gravame, redirecione fluxo ou realize garantia por conta própria.

DADOS: partes e poderes; operação garantida, limite, encargos e prazo; recebíveis existentes/futuros, origem, títulos, sacados e elegibilidade; prova da cadeia, gravames e disputas; circulação e formalidades; cobertura negociada e recomposição; conta/fluxo, cobrança, dados e controles; registro/depósito e notificações; realização, prestação de contas, saldo e baixa; recuperação/falência e atos se existentes.

1. MODALIDADE E REGIME. Penhor e cessão fiduciária têm efeitos e formalidades diferentes. Identifique âmbito do art. 66-B da Lei 4.728/1965, CC e legislação especial, inclusive arts. 18–20 da Lei 9.514 quando aplicáveis; não trate toda incidência dessa lei como mera analogia nem todo direito como coisa móvel infungível sob o mesmo regime. Lei 13.476/2017 e Lei 12.810/2013 têm objetos próprios; não atribua autorização genérica de qualquer cessão/registro. Normas contábeis de risco não constituem garantia civil: não use CMN 2.682/1999 como regime atual universal após mudanças, inclusive 4.966 e vigência desde 2025.

2. CONSTITUIÇÃO, PRIORIDADE E FLUXO. Identifique obrigação e recebíveis de forma apta ao regime, inclusive critérios para futuros, limitações, registro/escrituração/depósito, circulação e publicidade. Não declare propriedade fiduciária universalmente perfeita por assinatura/registro sem endosso ou outro ato; cada ativo pode ter exigência própria. Recebíveis de arranjos de pagamento exigem normas atuais, inclusive Resolução BCB 264/2022 e alterações, sucessora da Circular 3.952/2019, com versões e transições. Registradora autorizada e RTD não são alternativas livres intercambiáveis. Uma consulta isolada não prova ausência de todo gravame; múltiplas cessões exigem examinar titularidade e prioridade, sem crime e invalidade automática por rótulo. Conta vinculada e trava são mecanismos a pactuar/enquadrar, não conta escrow sempre obrigatória. Cobertura não tem mínimo legal genérico de cento e vinte a cento e cinquenta por cento.

3. CLÁUSULAS E REALIZAÇÃO. Defina obrigações garantidas, elegibilidade, substituição, recomposição e consequências proporcionais conforme pactuação e lei, sem repassar custos ilimitados por rotina. Individualize comunicação aos sacados, direitos de cobrança, tratamento de dados, realização, abatimento, prestação de contas, excedentes e eventual saldo. Proíba apropriação em satisfação arbitrária à margem da lei. Vencimento antecipado por pedido de recuperação ou qualquer protesto não deve ser inserido como cláusula universal sem análise de validade e regime. Art. 49, § 3º, da Lei 11.101 exige verificar garantia efetivamente constituída, extensão, ativos e jurisprudência; cláusula não cria blindagem ou imunidade a toda competência/medida recuperacional, nem transforma saldo sem cobertura em crédito integralmente extraconcursal por afirmação. Registre limites e decisões aplicáveis.

SAÍDA: matriz ativo/modalidade/forma/registro/fluxo/prioridade/realização/efeito concursal, diligências e riscos. Se apto, minuta numerada, anexos e checklist de constituição/monitoramento/baixa, com foro/assinaturas/poderes adequados ao instrumento. Sem dado essencial, minuta delimitada e roteiro de verificação, não garantia perfeita, consulta concluída ou proteção concursal certificada.

## Dicas

• Penhor e cessão fiduciária não são sinônimos; escolha regime antes do instrumento.
• Assinatura, endosso, registro e publicidade dependem do ativo; RTD não substitui livremente registradora.
• Circular 3.952 foi sucedida pela BCB 264; normas prudenciais não constituem garantia civil.
• Conta vinculada e cobertura são mecanismos próprios da operação, sem percentual ou escrow obrigatório universal.
• Cláusula não cria blindagem na recuperação. Verifique constituição, extensão, ativo e decisões.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
