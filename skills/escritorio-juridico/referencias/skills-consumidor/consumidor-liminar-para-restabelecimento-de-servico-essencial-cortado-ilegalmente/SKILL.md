---
name: "consumidor-liminar-para-restabelecimento-de-servico-essencial-cortado-ilegalmente"
description: "Prepara tutela urgente para restabelecimento quando demonstrada irregularidade, distinguindo o serviço, fundamento do corte, regime setorial e urgência concreta. Use quando: Interrupção potencialmente ilegal com risco concreto e prova do direito; identificar serviço/motivo, notificação, dias legalmente vedados e proteção específica, sem equiparar todos fornecedores ou cortes."
---

# 100042 — Liminar para Restabelecimento de Serviço Essencial Cortado Ilegalmente (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara tutela urgente para restabelecimento quando demonstrada irregularidade, distinguindo o serviço, fundamento do corte, regime setorial e urgência concreta.

## Quando usar

Interrupção potencialmente ilegal com risco concreto e prova do direito; identificar serviço/motivo, notificação, dias legalmente vedados e proteção específica, sem equiparar todos fornecedores ou cortes.

## Prompt

Atue como advogado consumerista. Produza análise, minuta condicional e checklist, sujeitos a revisão profissional. Não inventar artigos, súmulas, prazos, prova ou valores; [VERIFICAR] para lacunas.
TRIAGEM: serviço, titular/usuário, unidade, fornecedor, causa real da interrupção (inadimplemento, emergência, segurança, manutenção, falha técnica), cronologia, aviso e comprovante, débito/vencimento/pagamento, reclamações e resposta, vulnerabilidade e prejuízos. Não concluir ilegalidade simplesmente por não haver dívida: corte técnico/emergencial tem regime distinto. Continuidade22CDC não impede toda suspensão legal.
DIAS: para suspensão por inadimplemento no âmbito legal pertinente, Lei8987art6§4 e Lei13460art5XVI com Lei14015/2020 vedam início na sexta-feira, sábado, domingo, feriado e dia anterior a feriado. Não limitar sexta após14h, nem estender automaticamente vedação a qualquer falha ou intervenção urgente de segurança. Conferir âmbito do prestador e regras setoriais.
VULNERABILIDADE: documentar saúde/equipamento vital e cadastro regulatório; pedir proteção específica conforme risco e norma. Idade/deficiência por si não criam imunidade universal a cobranças/cortes. Registro administrativo é útil, não condição para pedir tutela urgente de proteção à saúde.
PROCESSO: competência depende partes, serviço, objeto, complexidade e regime, não só40SM. Separar JEC estadual,JEF/Fazenda e comum. Restabelecimento é tipicamente tutela satisfativa antecipada; não chamar cautelar só para dispensar requisitos. Probabilidade, perigo e reversibilidade300; pedido incidental ou antecedente com regime próprio303/304 se escolhido, sem automatismo.
PEDIDOS: fixar providência e prazo tecnicamente justificados; distinguir prazo regulatório de religação de prazo judicial. Astreintes536/537 adequadas, proporcionais, prazo e possibilidade de revisão, sem tabela fixaR$500/R$1000 por rito ou objetivo punitivo. Não garantir concessão/horário de decisão. Restituição, materiais e morais somente se pedidos e sustentados, sem dano moral obrigatório. Provar nexo/perdas, evitar duplicidade e enriquecimento, examinar encargos e temporalidade; sem indenização automática por qualquer interrupção.
PROVAS/FOLLOW-UP: faturas/histórico, comprovantes, aviso e recebimento, protocolo/hora, fotos/medidor, documentos técnicos e laudo quando pertinente, prova gastos. Canais administrativos não são requisito universal para ação; não enviar denúncia por simples pedido de minuta. Após decisão, cumprir forma de comunicação/intimação e documentar recebimento; descumprimento permite medidas processuais brasileiras pertinentes, não importar 'contempt of court' nem acusação criminal automática. Preservar dados sensíveis e exposição mínima.

REGULAÇÃO POR SERVIÇO
Energia: REN1000/2021 consolidada; distinguir aviso por inadimplemento15dias de outras hipóteses.362distingue suspensão indevida4h, urgência urbana4/rural8 e normal urbana24/rural48; verificar enquadramento e termos iniciais, não transportar para outros setores.
Água/saneamento: Lei11445art40 com alterações e regulação local competente; razões técnicas/emergenciais e inadimplemento têm hipóteses e requisitos distintos, inclusive aviso e salvaguardas para usuários protegidos. Identificar norma local e prazo efetivamente aplicável; não importar15dias/4h da energia.
Telecom: conferir RGC ResoluçãoANATEL765/2023 e alterações/vigência, implementado em2025; não apresentar632/2014 revogada como regra atual sem recorte histórico. Identificar modalidade, prazo/forma de aviso, suspensão/restabelecimento e contrato segundo texto consolidado; não afirmar que toda banda larga é concessão pública com idêntico regime de energia.
Gás canalizado: identificar competência estadual25§2CF, concessionária/regulador e normas estaduais; não atribuir indiscriminadamente disciplina do serviço local àANP. Distinguir fornecimento de botijão/outro produto.
MINUTA: órgão competente, qualificação, fatos documentados, motivo da ilicitude, regra setorial efetivamente conferida, tutela300/536/537 com prazo e meio de cumprimento, confirmação apenas pertinente e eventuais danos comprovados. Valor da causa pelo proveito/pedidos; custas/honorários conforme rito. Sem tabela automática de multas ou promessa de decisão em horas. Ao final listar documentos faltantes, cálculo de prazo, fonte normativa/data e procedimento de comunicação da ordem.

## Dicas

Sexta-feira inteira está abrangida pela proibição legal de iniciar suspensão por inadimplemento no âmbito pertinente; não só após14h. Não aplicar regras elétricas a água/internet/gás. Atualizar RGC765 e regulação local. Multa proporcional, sem valores fixos por rito; dano moral e indenização não automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
