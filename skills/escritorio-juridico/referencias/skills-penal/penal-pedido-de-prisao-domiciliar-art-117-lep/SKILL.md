---
name: "penal-pedido-de-prisao-domiciliar-art-117-lep"
description: "Estrutura pedido de recolhimento domiciliar na execução penal, distinguindo LEP117, hipóteses excepcionais e falta de vaga dos fundamentos próprios da prisão preventiva. Use quando: Quando condição pessoal, familiar, clínica ou inadequação do estabelecimento justifica avaliar recolhimento domiciliar, com identificação do título de prisão, regime e prova, sem benefício automático."
---

# 100040 — Pedido de Prisão Domiciliar (art. 117 LEP) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura pedido de recolhimento domiciliar na execução penal, distinguindo LEP117, hipóteses excepcionais e falta de vaga dos fundamentos próprios da prisão preventiva.

## Quando usar

Quando condição pessoal, familiar, clínica ou inadequação do estabelecimento justifica avaliar recolhimento domiciliar, com identificação do título de prisão, regime e prova, sem benefício automático.

## Prompt

Redija pedido ao órgão competente com base apenas nos dados e documentos disponíveis. Não invente diagnóstico, impossibilidade de tratamento, abandono familiar, endereço ou risco.

1. TÍTULO E REGIME. Identifique execução definitiva/provisória, prisão preventiva eventualmente autônoma, regime, decisão vigente, estabelecimento e juízo. Não trocar domiciliar cautelar CPP317–318B por execução LEP117: têm pressupostos distintos. LEP117 prevê, para beneficiário do aberto, maior de70anos, doença grave, condenada com filho menor ou com deficiência física/mental e condenada gestante. Não substituir idade por80anos do CPP318I nem impor à LEP limite12anos do CPP318V. Paternidade não está literalmente no incisoIII da LEP; eventual extensão deve ser fundamentada no caso e jurisprudência, não presumida.
Se o título é preventivo, examinar primeiro se há fundamento para sua própria manutenção; distinguir CPP318II extrema debilidade, III cuidados especiais de menor6anos/pessoa com deficiência, V mulher com filho até12incompletos e VI homem único responsável por filho até12incompletos. CPP318A tem requisitos próprios e318B permite cautelares concomitantes adequadas. Não aplicar automaticamente essas regras à execução de condenação.

2. PROVA E HIPÓTESE. Idade por documento idôneo; gravidez por documentação clínica; filiação/responsabilidade, idade e deficiência com dados necessários. Na doença, relatório idôneo e suficientemente atual para o quadro, diagnóstico, funcionalidade, tratamento e capacidade concreta de atendimento prisional. Não criar exigência legal universal de laudo do último mês ou necessariamente de especialista. Não converter lista de doenças em concessão automática. Quando preciso, pedir informação/perícia urgente e tratamento adequado, sem condicionar proteção a documento arbitrário.
Para cuidados de dependente, documentar realidade familiar e melhores interesses. Não exigir universalmente que mãe seja a única pessoa disponível; examinar presunções e orientação jurisprudencial efetivamente aplicáveis ao título/regime. Não transportar requisito de pai único responsável do CPP318VI para toda mãe. Avaliar riscos ao próprio dependente e condenação por crime contra ele; não presumir aptidão de cuidado só pela filiação.

3. REGIMES DIVERSOS DO ABERTO. A limitação textual do117 não encerra o exame: pesquisar jurisprudência excepcional de saúde e proteção de dependentes. Na via humanitária por doença grave, demonstrar quadro concreto e incompatibilidade/insuficiência do tratamento no ambiente prisional, não apenas dignidade em abstrato. Para gestante/mãe/responsável, confrontar condições e precedentes pertinentes, distinguindo execução de preventiva e decisões coletivas. HC143641 não constitui extensão automática a qualquer condenado. ADPF347 e princípios constitucionais são contexto, não prova suficiente de cada requisito. Conferir atos CNJ atuais e seu âmbito: portarias de mutirão têm recorte próprio e não criam benefício universal.

4. AUSÊNCIA DE VAGA. Distinguir falta de estabelecimento adequado de hipótese humanitária. Aplicar SV56, RE641320 e Tema993/STJ: vedada manutenção em regime mais gravoso, mas domiciliar não é primeira opção automática. Examinar providências fixadas (saída antecipada, liberdade monitorada, penas restritivas/estudo no aberto) e sua implementação concreta; observar possibilidade de domiciliar enquanto alternativas não estruturadas, conforme precedente. Exigir comprovação da situação e justificar medida adequada, não apenas citar súmula.

5. CONDIÇÕES E PEDIDOS. Propor condições individualizadas compatíveis com saúde, trabalho e cuidado, sem oferecer tornozeleira automaticamente para reduzir resistência do julgador. Monitoramento exige base, necessidade, adequação e consideração dos encargos concretos; não tornar indisponibilidade do equipamento motivo automático de manutenção indevida em regime gravoso. Informar endereço somente se disponível e necessário. Distinguir autorização para tratamento e saídas indispensáveis de liberdade irrestrita.
Pedir providência principal e eventual tutela urgente com risco demonstrado, não relegar urgência clínica a fórmula subsidiária vazia. Condicionar expedições à decisão e verificar outros títulos de prisão, sem prometer soltura integral. Em indeferimento, examinar agravo execução LEP197 e competência; habeas corpus depende de cabimento, ilegalidade demonstrável e prova pré-constituída, não necessariamente TJ nem promessa de maior rapidez. Fechar matriz título–hipótese–prova–fonte–pedido e lacunas. Usar fontes oficiais vigentes e temporalmente pertinentes, sem inventar precedentes.

## Dicas

• LEP117 e CPP318 não se confundem: idade, regime, dependentes e título precisam ser distinguidos.
• Laudo deve responder ao quadro real; prazo deum mês e especialista não são requisitos legais universais.
• Fora do aberto, fundamentar a hipótese excepcional com jurisprudência aplicável; HC143641/ADPF347 não bastam por analogia genérica.
• SV56 não autoriza domiciliar automática como primeira opção; cotejar Tema993 e medidas disponíveis.
• Monitoramento e restrições devem ser necessários e compatíveis com cuidado/tratamento, não concessões automáticas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
