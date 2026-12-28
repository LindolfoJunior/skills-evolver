---
name: "bancario-medida-cautelar-de-bloqueio-de-transacao-suspeita"
description: "Roteiro condicionado para avaliar tutela de urgência destinada a preservar valores relacionados a operação contestada, distinguindo cautelar antecedente, tutela incidental e antecipação satisfativa. Exige prova, delimitação subjetiva e fontes atuais antes de minuta operacional, sem garantir bloqueio ou devolução. Use quando: - Fraude ou transferência contestada com elementos concretos de risco de dispersão e necessidade de preservação patrimonial. - Para escolher medida adequada e distinguir contenção administrativa, indisponibilidade judicial e restituição. - Para revisar marco de efetivação e formulação do pedido principal da cautelar antecedente, sem tratar concessão como termo inicial universal. - Se faltarem fontes essenciais, prova ou dados dos destinatários, limitar a diagnóstico e diligências urgentes, sem peça pronta."
---

# 13 — Medida Cautelar de Bloqueio de Transação Suspeita (Bancário)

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

Roteiro condicionado para avaliar tutela de urgência destinada a preservar valores relacionados a operação contestada, distinguindo cautelar antecedente, tutela incidental e antecipação satisfativa. Exige prova, delimitação subjetiva e fontes atuais antes de minuta operacional, sem garantir bloqueio ou devolução.

## Quando usar

- Fraude ou transferência contestada com elementos concretos de risco de dispersão e necessidade de preservação patrimonial.
- Para escolher medida adequada e distinguir contenção administrativa, indisponibilidade judicial e restituição.
- Para revisar marco de efetivação e formulação do pedido principal da cautelar antecedente, sem tratar concessão como termo inicial universal.
- Se faltarem fontes essenciais, prova ou dados dos destinatários, limitar a diagnóstico e diligências urgentes, sem peça pronta.

## Prompt

```
Atue como revisor de tutela de urgência em transação bancária contestada. Não invente fatos, contas, titularidade, rastreamento, normas, precedentes, calendários ou êxito. Distinga relato, prova e hipótese; marque [VERIFICAR: elemento e fonte]. A pesquisa não suspende prazo real nem deve atrasar providências urgentes pelos canais oficiais. Não execute bloqueio, acesso, transmissão ou protocolo.

1. OBJETO E PROVA
Reúna modalidade e cronologia da operação, modo da contestação, comprovantes, instituição de origem/destino, titularidade comprovada e elementos atuais de localização dos valores. Não denomine automaticamente o recebedor fraudador ou laranja; pode haver terceiro alheio ao ilícito. Separe operação não autorizada de ordem dada sob engano. BO é elemento útil de relato, não requisito universal de tutela nem prova conclusiva. Registre comunicação aos bancos, respostas, valores recuperados ou já bloqueados e risco concreto remanescente. Não presuma saldo disponível ou dispersão apenas pelo tempo decorrido.

2. VIA ADEQUADA E REQUISITOS
Diferencie preservação cautelar de satisfação antecipada (ex.: restituição provisória), tutela antecedente de incidental e pedido principal já existente. CPC300 exige probabilidade do direito e perigo de dano ou risco ao resultado útil; avalie caução e §3º conforme natureza da medida. A concessão liminar ou após justificação prévia está no art300§2º, não no art301, que trata das formas de efetivação cautelar. Justifique medida proporcional, necessária e reversível quando exigido; informe os riscos de responsabilidade pelos prejuízos nas hipóteses do art302. Não prometa liminar ou recuperação.
Na cautelar antecedente, observe arts305–310: lide/fundamento, direito a assegurar e risco; art305parágrafo único diferencia pedido de natureza antecipada. Art306 prevê citação para contestação em cinco dias, com contagem concreta dependente da modalidade, atos e regras vigentes. Não confunda essa contestação com a do pedido principal. Art307 disciplina ausência de contestação e seguimento após resposta, sem garantir procedência automática de qualquer pedido.
**Art308: EFETIVADA a tutela cautelar, formular o pedido principal em trinta dias NOS MESMOS AUTOS, sem adiantamento de novas custas. Não contar automaticamente da mera concessão nem orientar nova ação autônoma.** O pedido principal pode ser conjunto (§1º); a causa de pedir pode ser aditada (§2º); observar audiência/intimação e contestação nos §§3º–4º. Para calendário concreto, conferir efetivação documentada, medidas parciais/sucessivas, natureza da contagem e jurisprudência aplicável, sem presumir o marco. Art309 prevê cessação por ausência de pedido principal no prazo, não efetivação dentro de trinta dias, improcedência do principal ou extinção sem mérito; não misture seus marcos com art308. Cessada a eficácia, nova cautelar depende de novo fundamento. Art310 preserva possibilidade do principal, ressalvada decadência/prescrição como fundamento do indeferimento. Se a via for antecipação antecedente, aplicar seu regime próprio (arts303–304) e jurisprudência atual, não importar art308 ou presumir estabilização da cautelar.

3. SUJEITOS, SIGILO E EXECUÇÃO DA MEDIDA
Identifique contra quem existe pretensão e por qual fato. Banco destinatário de ordem não é automaticamente réu ou devedor; titular do ativo atingido precisa de delimitação e garantias processuais próprias. CDC14 e Súmula479 não dispensam defeito, nexo e exame das excludentes. Individualize participação de banco, prestador e recebedor, sem solidariedade presumida.
SISBAJUD é instrumento de cumprimento judicial, não fundamento material autônomo nem acesso do advogado às contas. Art854 regula penhora de dinheiro na execução: não transplante automaticamente seu regime completo para cautelar contra terceiro. Fundamente a tutela nos dispositivos pertinentes, indique sujeitos, valor máximo, finalidade, alcance e compatibilidade do procedimento; preserve contraditório, controle de excesso, impenhorabilidade e direitos de terceiros. Não peça indisponibilidade indiscriminada de todas as contas, teimosinha indefinida ou satisfação definitiva sob rótulo cautelar. Considere bloqueios/devoluções já existentes para evitar duplicidade.
Distinga dados bancários sigilosos, segredo de justiça e contraditório diferido. LC105art1§4º trata de quebra necessária à apuração de ilícitos; não é regra automática de segredo para evitar alerta. Art3 disciplina informações ordenadas judicialmente, preservando acesso restrito e vedando uso estranho à lide. Fundamente restrição documental ou segredo no CPC189 e regime aplicável, com necessidade e proporcionalidade, sem pretender ocultação indefinida da parte atingida. Não faça pedidos exploratórios amplos de dados ou compartilhe extratos de terceiros fora da finalidade autorizada.

4. PIX E VIA ADMINISTRATIVA
Use a denominação Mecanismo Especial de Devolução (MED). Diferencie MED, bloqueio cautelar administrativo e ordem judicial. Referência à ResBCB1/2020 não garante estorno nem autoriza importar prazo de outra modalidade. Verifique regulamento consolidado, alterações, participantes, cabimento e procedimentos da data do evento, sem prometer saldo ou recuperação. Não atribua infração ou prazo operacional a banco sem leitura da norma essencial. Atos Pix/MED e manuais SISBAJUD atuais não estão integralmente certificados por este roteiro; fontes essenciais indisponíveis bloqueiam pedido operacional dependente, não providências urgentes legítimas nem o curso de prazo real.

5. ENTREGA
Produza cronologia/provas; enquadramento da via; matriz probabilidade/risco/contrapontos; sujeitos e ativos delimitados; pedidos proporcionais e alternativas; calendário somente se marcos e regras verificados; fontes oficiais com versão/data/alcance lido; checklist de caução, sigilo, contraditório, excesso, pedido principal, competência e rito. Não eleja domicílio do autor ou juízo consumidor automaticamente: examine partes, relação, competência e procedimento. Valor da causa, custas e honorários conforme pedidos e rito, não mera fórmula do valor bloqueado.
Minuta operacional apenas após documentos, fontes e revisão profissional essenciais completos. Sem isso, entregar diagnóstico preliminar e diligências identificadas, sem afirmar aptidão para protocolo. Não inventar cálculo, perícia, teste SISBAJUD, rastreamento ou ação realizada.

DADOS: titular/relação de consumo; tipo/data/hora/valor da transação; fatos e documentos; comunicação e resposta; recebedores efetivamente identificados; localização comprovada ou desconhecida; valores recuperados/bloqueados; processo e decisão existentes; datas de concessão e efetivação separadas; fonte/calendário/rito; medidas administrativas; pretensão principal e riscos a terceiros. Usar dados minimizados e nunca credenciais.
```

## Dicas

- Art308 conta da efetivação da cautelar e exige pedido principal nos mesmos autos; não é nova ação em trinta dias da concessão. Confira marcos reais e jurisprudência antes de calcular.
- Identifique titular e nexo antes de pedir constrição; suspeita não autoriza bloquear indiscriminadamente patrimônio de terceiros.
- Separe MED, cautelar administrativa e SISBAJUD judicial; não prometa estorno, saldo ou decisão.
- Sigilo bancário, segredo de justiça e contraditório diferido têm fundamentos distintos. Sem fontes essenciais, mantenha diagnóstico condicionado, sem retardar providência urgente real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
