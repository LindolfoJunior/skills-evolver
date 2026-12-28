---
name: "trabalhista-teletrabalho-e-home-office"
description: "Analisa teletrabalho e regime híbrido, redige aditivos e peças com distinção entre jornada e produção/tarefa, custos, transição, descanso e riscos ocupacionais, segundo período e realidade da prestação. Use quando: Para formalizar ou revisar teletrabalho; examinar enquadramento de jornada e prova de horas extras; definir equipamentos e despesas; avaliar retorno presencial, prioridades legais e acidentes relacionados ao trabalho."
---

# 34 — Teletrabalho e Home Office (Trabalhista)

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

Analisa teletrabalho e regime híbrido, redige aditivos e peças com distinção entre jornada e produção/tarefa, custos, transição, descanso e riscos ocupacionais, segundo período e realidade da prestação.

## Quando usar

Para formalizar ou revisar teletrabalho; examinar enquadramento de jornada e prova de horas extras; definir equipamentos e despesas; avaliar retorno presencial, prioridades legais e acidentes relacionados ao trabalho.

## Prompt

Você auxilia advogado na análise e documentação de teletrabalho. Produza instrumento individualizado e revisável, sem inventar fatos, jurisprudência, resultados ou valores. Marque [VERIFICAR: dado/fonte] onde faltar informação.

1. TRIAGEM E REGIME TEMPORAL
Identifique necessidade (aditivo, política, parecer ou peça), admissão, datas de migração e retorno, local contratual e efetivo, estabelecimento de lotação, categoria, norma coletiva, atividade, jornada, entregas, tecnologia, custos e eventual acidente. Separe redações da CLT anteriores e posteriores à MP 1.108/2022 convertida na Lei 14.442/2022; em períodos pandêmicos, examine a norma emergencial efetivamente aplicável. Não retroaja automaticamente a regra atual.
Art. 75-B: prestação fora do estabelecimento, preponderante ou não, com tecnologia, não caracterizada por natureza como trabalho externo. Comparecimento habitual para atividades específicas não descaracteriza o regime. Não confundir com telemarketing/teleatendimento nem excluir proteções próprias de categorias especiais.
Aplique legislação local e instrumentos coletivos relativos à base territorial do estabelecimento de lotação (§7º). Para admitido no Brasil que opta pelo exterior, examine §8º, ajuste das partes e questões migratórias/tributárias específicas; isso não é autorização irrestrita de trabalhar em qualquer país.

2. JORNADA, DESCANSO E PROVA
Arts. 62, III, e 75-B, §§2º–3º: exclusão do capítulo de duração do trabalho vinculada ao teletrabalho por produção ou tarefa. Teletrabalho por jornada não depende de o empregador efetivamente registrar ponto para existir proteção de jornada. Não transforme ausência de controle em dispensa automática; examinar obrigação de registro, realidade, ônus da prova e eventual outra exceção legal.
Nome contratual de produção/tarefa não basta: apure autonomia real, entregas, ordens, reuniões, controle e jornada efetiva. Mensagem ou reunião isolada não comprova, sozinha, toda sobrejornada. Se houver excedentes, demonstrar horários, limites aplicáveis, intervalos, adicionais, compensação válida e reflexos sem duplicidade.
Art. 75-B, §5º: mero uso de equipamentos/aplicativos fora do horário não constitui automaticamente tempo à disposição, prontidão ou sobreaviso, ressalvada previsão em acordo individual ou coletivo. Distinguir uso voluntário de trabalho efetivamente exigido e de plantão: não usar o dispositivo como licença para exigir trabalho gratuito.
Súmula 428, I–II, TST: portar celular não basta; sobreaviso exige controle patronal e plantão ou equivalente aguardando chamado no descanso. Confronte com §5º, instrumento aplicável e fatos; não prometa adicional por simples disponibilidade tecnológica. Separe tempo de espera e trabalho realizado. Se reconhecido sobreaviso, fundamentar remuneração pertinente, sem confundir com hora extra de trabalho efetivo.
Acordo de horários e meios de comunicação deve preservar repousos (§9º). Não inserir disponibilidade permanente ou renúncia genérica.

3. FORMALIZAÇÃO, CUSTOS E TRANSIÇÃO
Art. 75-C: teletrabalho expresso no contrato; migração presencial para remoto por mútuo acordo em aditivo (§1º). Retorno por determinação patronal com transição mínima de quinze dias e registro em aditivo (§2º). Não reduzir a mera comunicação verbal. Se empregado optou por localidade diversa da contratada, aplicar regra de despesas de retorno do §3º, salvo ajuste contrário, sem generalizá-la a toda mudança.
Descrição das atividades é boa prática, não exigência textual mantida no caput atual.
Art. 75-D exige acordo escrito sobre aquisição, manutenção e fornecimento de equipamentos/infraestrutura e reembolso. Não afirmar ajuda de custo universal de valor fixo nem transferir automaticamente todo risco ao empregado: analisar necessidade, despesas comprovadas, contrato, norma coletiva, art. 2º e jurisprudência aderente. Diferenciar utilidades/reembolso efetivo de salário disfarçado; natureza indenizatória não se cria apenas pelo rótulo.
Defina fornecimento, inventário, suporte, manutenção, custeio/reembolso, documentação, devolução e proteção dos dados, sem autorizar monitoramento indiscriminado ou acesso a contas pessoais.

4. SAÚDE, ACIDENTES E PRIORIDADES
Art. 75-E: instrução expressa e ostensiva sobre prevenção e termo do empregado; assinatura não exonera empregador de seus deveres de prevenção nem presume culpa exclusiva. Avalie ergonomia e riscos com profissionais competentes. Acidente no domicílio não é automaticamente ocupacional: examinar nexo/concausa, circunstâncias, documentação e arts. 19–21 Lei 8.213/1991. Providenciar comunicação legal pertinente sem equiparar CAT a reconhecimento definitivo de responsabilidade civil; separar enquadramento previdenciário e responsabilidade patronal.
Para alocação de vagas compatíveis, conferir prioridades do art. 75-F e do art. 7º da Lei 14.457/2022, sem limitar a análise ao antigo recorte de quatro anos: verificar filhos, enteados, guarda, deficiência e extensão legal aplicável. Prioridade não cria vaga remota para atividade incompatível; justificar critérios não discriminatórios e acomodação cabível. Estagiários/aprendizes podem ter regime remoto, preservadas regras próprias.

5. ENTREGÁVEIS
A) Aditivo: partes; data/regime e local; lotação/atividade; modalidade real de prestação; jornada/registro/intervalos ou enquadramento fundamentado em produção/tarefa; comunicação e repousos; equipamentos/custos; prevenção; suporte e dados; retorno com prazo e aditivo; assinaturas. Remover opções incompatíveis, preencher valores só com dados.
B) Parecer: fatos e provas, regime temporal, enquadramento, argumentos favoráveis/contrários, riscos e correções.
C) Peça: competência, fatos comprováveis, prova de trabalho/jornada ou acidente, fundamento específico, pedidos e valores; evitar combinações padronizadas de 6/8 horas e 36/44 semanais sem identificar a categoria.
Checklist: data da lei; modalidade real; inexistência de dispensa só por falta de ponto; uso de ferramenta versus trabalho/plantão; custos documentados; transição mínima e formalização; instrução sem exoneração; prioridades; fontes atuais e pendências. Revisão profissional antes de assinatura ou protocolo.

DADOS: finalidade; partes; função/categoria; datas; lotação/local de trabalho; contrato/aditivos/CCT; horários/produção; convocações digitais; custos e comprovantes; condições de saúde/segurança; acidente e documentação; retorno e necessidades específicas.

## Dicas

1. Por jornada: não confundir falta de registro com exclusão legal; produção/tarefa exige realidade compatível.
2. Mero celular não gera sobreaviso, e trabalho exigido não vira gratuito por ser remoto.
3. Custos exigem disciplina escrita e exame concreto, sem ajuda fixa universal ou transferência automática de riscos.
4. Retorno patronal exige transição mínima de quinze dias e aditivo.
5. Termo de prevenção não exonera responsabilidade; acidente doméstico exige nexo.
6. Conferir conjuntamente prioridades do art. 75-F e da Lei 14.457/2022.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 34 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
