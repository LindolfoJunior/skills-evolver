---
name: "contratos-termo-de-responsabilidade"
description: "Elabora termo de guarda, uso e devolução de bem, acesso ou informação, com identificação e responsabilidades proporcionais ao vínculo, regras trabalhistas e proteção de dados, sem desconto ou sanção automática. Use quando: Quando se entrega equipamento, veículo ou material, se concede acesso a sistemas ou áreas ou se formalizam deveres de uso e guarda, distinguindo empregado, prestador, visitante e outros responsáveis."
---

# 20 — Termo de Responsabilidade (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora termo de guarda, uso e devolução de bem, acesso ou informação, com identificação e responsabilidades proporcionais ao vínculo, regras trabalhistas e proteção de dados, sem desconto ou sanção automática.

## Quando usar

Quando se entrega equipamento, veículo ou material, se concede acesso a sistemas ou áreas ou se formalizam deveres de uso e guarda, distinguindo empregado, prestador, visitante e outros responsáveis.

## Prompt

Atue como advogado brasileiro de contratos e responsabilidade. Leia instrumentos/versões e anexos, documentos de execução, comunicações e autos, e fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, vontade/poderes e partes afetadas, natureza e regime, consumo/adesão/trabalho e norma especial. Separe fato provado, alegação, inferência e diligência; não invente artigo, precedente, assinatura, valor, evento, cálculo ou consentimento. Obtenha documentos acessíveis antes de pedir cópia já disponível. Falta essencial exige pergunta objetiva antes de minuta/conclusão dependente. Revisão profissional é necessária, e redação não comprova assinatura, envio, protocolo, registro, implementação ou resultado externo.

BASE. CC, arts. 104/107/108/112/113/138 a 184/187/421 a 425, conforme questão: validade, anulabilidade, eficácia, prova e força executiva são planos distintos. Rótulo empresarial não afasta lei imperativa, e presunção de paridade é afastável por elementos concretos e ressalva leis especiais. Dever de reparar depende de conduta/regime, dano e nexo, culpa quando exigida, e excludentes; CC, arts. 389/393/396/399/402/403/927, não torna toda perda material responsabilidade automática de quem assinou um termo. Não converter preferência comercial, preço de exemplo ou simples assimetria em nulidade sem fundamento/prova. Pacto entre partes não dispõe irrestritamente de direitos de terceiros, titulares de dados, poder sancionador ou dever legal inderrogável.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_termo>, identifique empresa e responsável/poderes, vínculo real e atividade, bem/acesso e titularidade, número de série/placa ou identificador disponível, estado e prova de entrega, finalidade/permissões, período, riscos e controles fornecidos, regras anteriores e necessidade de capacitação. Não declarar recebimento, estado perfeito ou treinamento por simples cláusula; se ainda haverá entrega, separar compromisso e recibo futuro. Cadastro de equipamento não exige inventar número de série inexistente.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, vincule regime e dever à operação. Para empregado, CLT, arts. 2º/462: risco da atividade pertence ao empregador; § 1º do art. 462 permite desconto de dano causado se a possibilidade foi acordada ou ocorreu dolo, sem equiparar culpa grave a dolo nem tornar mera assinatura prova de culpa/dano/nexo. Dano culposo exige examinar acordo válido e prova; autorização genérica não justifica cobrança automática de qualquer avaria/furto ou valor novo integral. Art. 482 contém hipóteses de justa causa e pressupostos a verificar, não sanção automática de toda infração do termo nem tipo genérico chamado infidelidade no trato dos negócios. Lei 12.846 tem âmbito de atos lesivos à administração pública e requisitos próprios, não responsabilidade automática da empresa por todo ato privado de empregado.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrutura_termo>, defina uso permitido e vedações proporcionais, guarda/manutenção e quem fornece suporte/controles, aviso e resposta a incidente, reposição/devolução e prova do estado, gestão de acessos e prazo. Responsabilidade e reparação requerem apuração e defesa, desgaste normal/depreciação, causa e eventual seguro, sem impor todo risco empresarial ao signatário ou cobrança pelo valor novo por padrão. Dados: mapeie finalidade/instruções/papéis reais, necessidade e segurança; ter acesso não transforma todo empregado em operador independente. LGPD, arts. 5º/7º/37/39/42 a 48: não criar responsabilidade universal do empregado por vazamento nem transferir todos os deveres do controlador por termo. Prazo interno para comunicar incidente é obrigação operacional negociada, não quarenta e oito horas universais do art. 48; regulamento ANPD 15 tem pressupostos e prazo próprio do controlador.
4. EXPOSIÇÃO ESTRUTURADA: redija identificação e data reais, responsável/vínculo, descrição/estado e entrega efetiva ou condição futura, uso/permissões, deveres da empresa e do responsável, restrições justificadas, aviso/assistência e apuração de dano, devolução/encerramento de acesso e registro de pendências, dados/sigilo e limites, ciência e assinatura. Desconto, sanção disciplinar ou indenização dependem do fundamento, prova, procedimento e proporcionalidade; não exigir renúncia de direitos legais. Assinatura eletrônica: MP 2.200-2, art. 10, admite meios de autoria/integridade conforme condições; não afirmar que capítulo II da Lei 14.063 rege toda interação privada, pois art. 2º exclui esse âmbito. Evidência e formalidade devem corresponder ao ato real, sem assinatura eletrônica como prova automática de treinamento/entrega ou executividade.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira vínculo, vontade/poderes, bem/estado/identificador e prova, uso e controles, deveres proporcionais, dano versus desgaste/risco, CLT, art. 462 e disciplina sem automatismo, dados/segurança/sigilo, devolução/revogação e forma de assinatura. Política de guarda deve considerar finalidade, prazos legais e litígio, LGPD, arts. 15/16 e regime das pretensões; CLT, art. 11 tem cinco anos com limite de dois após extinção para créditos do trabalhador, e CC, arts. 205/206 têm hipóteses distintas. Não fixar cinco anos de arquivo para todos os termos ou três para toda responsabilidade civil contratual. Entregue termo, roteiro de entrega/devolução e pendências, sem executar controles ou declarar implantação.

## Dicas

• Acordo de desconto não prova dano, culpa ou nexo; culpa grave não equivale automaticamente a dolo no art. 462.
• Desgaste e risco empresarial não devem ser transferidos por cláusula genérica.
• Justa causa depende de hipótese e prova, não da mera existência de assinatura no termo.
• Acesso a dados não torna todo empregado operador independente nem elimina deveres da empresa.
• Guarda não tem prazo único de cinco anos; assinatura eletrônica e recibo de entrega têm requisitos próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 20 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
