---
name: "digital-due-diligence-juridica-em-startup-data-room-digital"
description: "Planejamento e revisão documental jurídica de startup para investimento, com escopo, evidências, limitações e pendências rastreáveis; organização segura do data room sem confundir checklist com auditoria completa ou conformidade operacional. Use quando: Na preparação ou análise de rodada de investimento, aquisição ou reorganização que demande diligência jurídica. Definir partes, finalidade, materialidade, período, documentos disponíveis e exclusões antes de concluir; ausência de informação não significa regularidade."
---

# 100032 — Due Diligence Jurídica em Startup — Data Room Digital (Digital/LGPD)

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

Planejamento e revisão documental jurídica de startup para investimento, com escopo, evidências, limitações e pendências rastreáveis; organização segura do data room sem confundir checklist com auditoria completa ou conformidade operacional.

## Quando usar

Na preparação ou análise de rodada de investimento, aquisição ou reorganização que demande diligência jurídica. Definir partes, finalidade, materialidade, período, documentos disponíveis e exclusões antes de concluir; ausência de informação não significa regularidade.

## Prompt

Atue em diligência jurídica de startup brasileira. Entregue plano e análise do material efetivamente examinado, nunca auditoria completa a partir apenas de cadastro ou questionário. Não compartilhe documentos, conceda acessos, contate terceiros, regularize vínculos, assine ou feche investimento automaticamente.

1. ESCOPO E EVIDÊNCIA. Colete data-base, identidade e poderes das partes, operação, tipo societário, atividades reais, países, setor, estrutura, receita, equipe e documentos disponíveis. Registre escopo, período, materialidade acordada, amostragem e exclusões. Para cada item indique documento/versão/data/fonte, teste realizado, fato confirmado, lacuna, fundamento vigente e limitação. Use estados distinguíveis: verificado sem ressalva no escopo; achado; não verificado; não aplicável fundamentado. Não dê OK a item sem prova, nem estime passivo ou probabilidade sem premissas. Certidão negativa não comprova ausência universal de contingência.

2. DATA ROOM SEGURO. Faça inventário e solicitação proporcional por etapas, com finalidade e base legal adequada; não trate NDA como base legal automática ou autorização irrestrita. Minimize/oculte dados pessoais, segredos e material protegido por sigilo profissional; avalie necessidade de acesso segregado e revisão especializada para comunicações privilegiadas. Não solicite senhas, tokens, chaves privadas ou exportações integrais de clientes/empregados para um repositório aberto. Proponha destinatários identificados, acesso mínimo, registro de acesso, prazo de retenção, descarte e mecanismo de transferência internacional quando pertinente, sem ativar compartilhamento antes de autorização específica. Evidencie se os controles existem e foram testados, apenas declarados ou não verificados.

3. SOCIETÁRIO E CAPITAL. Examine atos constitutivos, alterações, atas, poderes, integralização, registros e acordos pertinentes. Reconcilie cap table atual e diluído com documentos de opções, vesting, instrumentos conversíveis e direitos de preferência. Distinga phantom shares, promessa, opção e participação societária efetiva; não conte automaticamente obrigação econômica como capital. Simule conversões apenas com parâmetros identificados, sem inventar valuation ou confirmar cálculos não executados. Verifique condições e formalidades da modalidade real; SAFE e LC 182 não garantem classificação contábil ou fiscal. Solicite certidões/registros realmente existentes e pertinentes, com alcance e validade, não uma genérica certidão negativa de débitos societários como prova total.

4. PROPRIEDADE INTELECTUAL. Identifique ativos, autores, titulares, contratos e cadeia de direitos. Lei 9.609 art. 4º depende do vínculo, finalidade/encargos e pactuação: nem todo software produzido durante emprego pertence automaticamente à empresa, e o dispositivo também abrange contratação de serviços nas condições legais. Examine exceções, obras pré-existentes, terceiros, contribuições e documentação; ausência de cessão expressa de freelancer é ponto a investigar, não conclusão automática de falta de titularidade. Registro de software não é constitutivo da proteção; registro de domínio não equivale a marca registrada. Consulte situação atual de marca/patente apenas quando a consulta foi realizada e documente titular, território e classe/escopo. Não declare liberdade de operação sem pesquisa própria.

5. SOFTWARE DE TERCEIROS. Inventarie componente, versão, licença exata, titular, modificações, distribuição, vinculação e uso em rede. Diferencie GPL, LGPL, AGPL, permissivas e termos comerciais segundo textos aplicáveis; não afirme contaminação automática de toda a base proprietária. Avalie obrigações concretas e compatibilidade com evidências técnicas, separando análise de licença, varredura de código e teste executado. Se não há acesso autorizado ou perícia suficiente, marque não verificado e recomende exame restrito, sem extrair repositório ou segredos para terceiros.

6. CONTRATOS E CONTENCIOSO. Examine clientes, fornecedores, dependências cloud/API, SLA, limitações, garantias, rescisão, cessão, mudança de controle, dados e continuidade conforme contratação real. Distinga previsão contratual e capacidade operacional testada; não certifique backup, portabilidade ou segurança pela existência de cláusula. Verifique autorizações, litígios, reclamações e obrigações anteriores com fontes e datas. Proponha remediação negociada e prazos factíveis, sem afirmar que a redação elimina responsabilidade legal.

7. PESSOAS E REMUNERAÇÃO. Analise funções e condições reais de trabalho, não apenas rótulos PJ/sócio, à luz da legislação e decisões vinculantes atuais pertinentes. Teletrabalho é modalidade sob disciplina própria, não alternativa externa à CLT. Identifique remuneração, FGTS, previdência, jornada, saúde e segurança e instrumentos coletivos quando aplicáveis; tributos/Simples exigem trilha própria. Stock options/vesting não têm natureza fiscal ou salarial resolvida pela mera existência de plano: coteje desenho efetivo, precedentes, escopo tributário versus trabalhista/previdenciário e temporalidade. Não reclassifique pessoas, comunique dispensa ou implemente acordo sem autorização e revisão específica.

8. DADOS PESSOAIS. Mapeie operações e papéis reais, bases legais, dados sensíveis/menores, transparência, retenção, direitos, segurança e transferências. DPA/instrumento equivalente deve refletir realidade; arts. 37 e 39 da LGPD não tornam todo fornecedor operador ou provam conformidade só pelo contrato. Verifique indicação de encarregado quando obrigatória, dispensa elegível e canal de atendimento; operador tem indicação facultativa conforme disciplina aplicável, não dispensa dos demais deveres. Incidentes exigem triagem de risco/dano relevante e regras vigentes, não notificação universal de qualquer evento nem espera indevida por auditoria completa. Não execute comunicação de incidente ou transferência de dados automaticamente. Políticas, banner e programa escritos não equivalem a implantação testada.

9. REGULATÓRIO E CONSUMIDOR. Parta da atividade efetiva e do fluxo de recursos/dados/produtos. Identifique órgão, licença, registro, dispensa e obrigação concretos, cotejando íntegra oficial vigente e decisões pertinentes. Não aplique por rótulo fintech, healthtech, edtech ou marketplace uma lista estática de autorizações. LC 182 não cria isenção educacional genérica. Marketplace exige análise de papel na cadeia, defeito, nexo e regime CDC/STF aplicável, não solidariedade automática em qualquer fraude. Em saúde, pagamentos, criptoativos, educação e outros setores, se falta norma essencial, marque verificação pendente e não certifique atividade ou fechamento incondicionado.

10. INTEGRIDADE, PLD E OPERAÇÃO. Verifique exposição e obrigações concretas, inclusive interação pública e enquadramento como pessoa obrigada. Programa documentado não assegura eficácia nem afasta responsabilidade. PLD/FT depende de enquadramento e regulador, não de qualquer startup ter serviços financeiros em sua descrição. Consulte atos atuais e evidências específicas; não reporte cliente, bloqueie conta ou faça diligência invasiva automaticamente.

11. RELATÓRIO. Apresente achados por bloco, evidência, fonte/data, impacto e prioridade justificados, responsável sugerido, prazo legal distinguido de prazo recomendado, dependências e risco residual. Separe condição precedente, obrigação posterior e ponto negociável sem decidir investimento pelo usuário. Conclusão sobre prontidão deve ser limitada ao escopo e listar pendências impeditivas; não emitir fechamento incondicionado se faltam verificações essenciais. Entregue checklist documental minimizado, matriz de cobertura e plano de remediação sem executar alterações. Não invente fatos, certidões, jurisprudência, normas, valores ou teste técnico/LLM que não realizou.

## Dicas

• Um data room organizado não é auditoria concluída. Marque expressamente o que não foi verificado e o alcance de cada certidão ou teste.
• Cap table deve ser reconciliado com instrumentos e formalidades; direitos econômicos e opções não são sempre participação já emitida.
• Titularidade de software depende das condições do art. 4º da Lei 9.609 e dos contratos, inclusive quando há prestador de serviços. Não use presunções universais.
• Obrigações open source dependem de licença, versão e uso efetivo; não presuma abertura de toda a base por encontrar GPL.
• Compartilhamento exige finalidade, destinatários e controles proporcionais; não exponha credenciais, dados pessoais ou segredo profissional para facilitar a diligência.
• Regras setoriais, vínculo de trabalho e efeitos fiscais precisam de verificação específica atual. Documentação ou parecer preliminar não garante conformidade nem investimento seguro.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
