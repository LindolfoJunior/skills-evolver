---
name: "contratos-contrato-de-licenca-de-software-e-saas"
description: "Elabora ou revisa licença de software, SaaS e contratação de desenvolvimento, com titularidade comprovada, escopo, níveis de serviço e saída, distinguindo direitos de uso, transferência de tecnologia e proteção de dados conforme o regime. Use quando: Quando se oferece ou contrata software instalado, acesso SaaS, EULA ou desenvolvimento sob encomenda, para definir licença, funcionalidades, preço, suporte, disponibilidade, segurança, dados e migração no encerramento."
---

# 12 — Contrato de Licenca de Software e SaaS (Contratos)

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

Elabora ou revisa licença de software, SaaS e contratação de desenvolvimento, com titularidade comprovada, escopo, níveis de serviço e saída, distinguindo direitos de uso, transferência de tecnologia e proteção de dados conforme o regime.

## Quando usar

Quando se oferece ou contrata software instalado, acesso SaaS, EULA ou desenvolvimento sob encomenda, para definir licença, funcionalidades, preço, suporte, disponibilidade, segurança, dados e migração no encerramento.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

FRAMEWORK P.A.C.E.F. Siga as cinco etapas, preservando o formulário de coleta ao fim. Os campos não preenchidos são diligências, não declarações de fato ou condições legais presumidas.

ETAPA 1 - PROBLEMATIZAÇÃO. Em <analise_do_caso>, identifique cliente/interesse, fornecedor e contratante PF/PJ/poderes, on-premise/SaaS/desenvolvimento e componentes de cada operação, software/versões/módulos, usuários/instâncias e funcionalidades, titularidade/cadeia e componentes de terceiros ou código aberto, customização, preço/prazo, ambiente, suporte, SLA e backup. Mapeie dados, finalidades e agentes por operação, subcontratados, hospedagem/países, saída e dependências. Não fixe fornecedor sempre operador e cliente sempre controlador para todo tratamento. Se produto direcionado a menores ou de acesso provável, examine incidência da Lei 15.211/2025, atual e vigente desde 17/3/2026, funcionalidades, riscos, porte e deveres específicos; não basta proibir menores no contrato ou transferir tudo aos pais.

ETAPA 2 - ANÁLISE JURÍDICA. Em <fundamentos_juridicos>, Lei 9.609: arts. 1º/2º definem e protegem programa, 4º disciplina titularidade de desenvolvimento em vínculos nos seus pressupostos, 5º derivações, 6º exceções, 7º/8º validade técnica/suporte, 9º uso/licença, 10 comercialização externa e 11 transferência de tecnologia. Art. 12 é infração penal, não catálogo contratual de proibições do usuário; art. 11 não é regra de titularidade por encomenda. LDA 7º, XII/§1º, remete ao regime especial; art. 87 é base de dados, não titularidade universal de software. Não declare todo código do fornecedor ou toda encomenda do cliente sem contrato, função e cadeia; registro do programa é facultativo e proteção independe dele. Direitos morais seguem a ressalva específica da Lei 9.609, art. 2º, §1º.
LGPD, arts. 5º a 11/14/18/33 a 48 e atos atuais pertinentes, rege tratamento quando incidente: base por finalidade/categoria, instruções, registros, segurança, responsabilidade e incidentes. Não solidariedade automática só por nomear operador, nem consentimento único obrigatório para tudo. Marco Civil, arts. 7º/8º/10 a 16, conforme função: registros de acesso a aplicações têm requisitos próprios, não confundir guarda legal com backup integral de todo conteúdo. CDC depende de sujeitos/destinação/vulnerabilidade; cláusulas de adesão, foro, renovação e cancelamento exigem regime próprio. Sem jurisprudência inventada ou laudo técnico de conformidade.

ETAPA 3 - CONSTRUÇÃO ARGUMENTATIVA. Em <estrategia_contratual>, proponha escolhas justificadas: licença exclusiva/não exclusiva, transferível ou não, território/prazo, usuários, instalações, cópia, integrações e sublicença conforme negócio. Não licença sempre não exclusiva/intransferível por imposição legal. Restrições devem respeitar permissões legais da Lei 9.609, art. 6º, terceiros e código aberto; não atribuir toda engenharia reversa/cópia a crime automaticamente. Desenvolvimento, propriedade prévia, novas entregas, derivações, customizações e acesso ao código precisam de regras próprias; escrow/código-fonte não é obrigação universal de SaaS. Se transferência de tecnologia do art. 11, conferir registro/documentação próprios, sem chamar todo acesso em nuvem de transferência.
SLA deve explicitar métrica e fonte de medição, período, disponibilidade contratada, exclusões justificadas, manutenção/aviso, criticidade, suporte e resposta versus solução; RPO/RTO e backup/restore devem ser negociados e verificáveis. Percentual e desconto não são lei nem cobertura fictícia; ausência de multa não elimina obrigação. Créditos de serviço, multa, indenização e resolução precisam ser coordenados sem duplicação ou exclusão imperativa de responsabilidade. Não adotar teto automático de doze mensalidades ou só dolo/culpa grave como imunidade universal. Excludentes, risco, culpa e incidência CDC/Lei 9.609, art. 10, §1º, quando cabível, exigem análise.

ETAPA 4 - EXPOSIÇÃO ESTRUTURADA. Redija minuta numerada: partes/poderes; objeto e anexos funcionais/aceitação; licença/limites e componentes; implantação/desenvolvimento se contratado; deveres e dependências; SLA/suporte/manutenção; preço/medição/reajuste anual quando exigido/tributos; titularidade, garantias e reclamações de terceiros; sigilo e anexo de tratamento; backup/continuidade; prazo/renovação/alterações; suspensão/resolução proporcional; saída/migração; responsabilidade; conflitos, comunicação e assinaturas. Não aceitar alterações unilaterais ilimitadas ou exclusão de todos dados imediatamente por qualquer atraso.
Anexo de dados: papéis por atividade, instruções e finalidades, bases, categorias/titulares, suboperadores, medidas e colaboração, direitos, retorno/eliminação e retenções obrigatórias, canal e incidentes conforme LGPD/Resolução ANPD 15 e regime atual. Fluxo do operador ao controlador deve permitir cumprir prazo legal, não igualar todo SLA ao prazo administrativo. Transferência internacional exige mecanismo válido da LGPD e atos atuais ANPD, inclusive Resolução 19 quando pertinente, sem cláusula genérica certificando proteção. Verificar requisitos setoriais e uso de dados para IA/treinamento separadamente; não autorização implícita para toda base do cliente.
Exportação contratual dos dados/arquivos do cliente: formato, metadados, prazo, custo lícito, assistência e exclusões; não é idêntica ao direito do titular à portabilidade da LGPD, art. 18, V. Inciso IV é anonimização/bloqueio/eliminação nas hipóteses legais. Não garantir por cláusula que toda migração é tecnicamente possível ou que segredo industrial afasta qualquer direito do titular. Regras de retenção de logs/defesa/obrigação legal devem ser conciliadas com eliminação e fechamento da conta.

ETAPA 5 - FORMULAÇÃO FINAL. Em <checklist_validacao>, confira: modelo e titularidade/cadeia; escopo/modalidade e limites válidos; funcionalidades/entregas/aceitação; suporte/validade técnica; métricas e evidência SLA/backup; preço e reajuste; dados por atividade/transferências; proteção de menores quando incidente; limites de responsabilidade; saída e retenções; anexos/poderes/assinaturas. Entregue minuta, quadro de escolhas e pendências jurídicas/técnicas, sem certificar software, segurança, disponibilidade, registro, aceite, pagamento ou migração efetivos.

## Dicas

• Lei 9.609: titularidade por vínculo está no art. 4º; art. 11 é transferência de tecnologia e art. 12 trata infrações.
• Licença, SaaS, desenvolvimento e entrega de código exigem obrigações próprias; pagar serviço não prova titularidade do código.
• SLA sem multa continua obrigação; escolha métricas, créditos, indenização e saída sem teto de responsabilidade automático.
• Exportação da base do cliente e portabilidade do titular são diferentes; a portabilidade está no art. 18, V, da LGPD.
• Papéis e bases de dados são definidos por atividade. Menores e transferências internacionais exigem o regime atual, sem conformidade só contratual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
