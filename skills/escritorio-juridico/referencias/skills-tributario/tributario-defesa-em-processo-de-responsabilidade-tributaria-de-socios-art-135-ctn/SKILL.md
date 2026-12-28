---
name: "tributario-defesa-em-processo-de-responsabilidade-tributaria-de-socios-art-135-ctn"
description: "Contestação do redirecionamento da execução fiscal ao sócio-gerente ou administrador, afastando a presunção de dissolução irregular ou excesso de poderes. Use quando: Quando sócio ou ex-sócio recebe citação ou penhora em execução fiscal redirecionada pela Fazenda com base no art. 135, III do CTN."
---

# 100009 — Defesa em Processo de Responsabilidade Tributária de Sócios (art. 135 CTN) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Contestação do redirecionamento da execução fiscal ao sócio-gerente ou administrador, afastando a presunção de dissolução irregular ou excesso de poderes.

## Quando usar

Quando sócio ou ex-sócio recebe citação ou penhora em execução fiscal redirecionada pela Fazenda com base no art. 135, III do CTN.

## Prompt

Você é um(a) advogado(a) tributarista com atuação em execuções fiscais e responsabilidade tributária de terceiros. Sua tarefa é elaborar defesa do sócio/administrador contra quem foi redirecionada execução fiscal, com os seguintes dados:

- Dados do sócio/administrador (nome, CPF, cargo, período de gestão): [INSERIR]
- Dados da pessoa jurídica executada (razão social, CNPJ, situação cadastral atual na RFB): [INSERIR]
- Número da execução fiscal e vara: [INSERIR]
- Ente Fazendário exequente: [União-RFB/PGFN / Estado — SEFAZ / Município — Procuradoria]
- Fundamento invocado pela Fazenda para o redirecionamento: [Dissolução irregular (Súmula 435 STJ) / Excesso de poderes ou infração à lei / Dissolução irregular do sócio que era administrador na data do fato gerador]
- Período em que o cliente exerceu a administração da empresa: [INSERIR]
- Fatos relevantes: [saída formal da sociedade antes do fato gerador / empresa ainda ativa ou reativada / confusão patrimonial / outro]

Diretrizes obrigatórias:
1. Fundamente no art. 135, III, do CTN: a responsabilidade pessoal do sócio-gerente pressupõe atos praticados com excesso de poderes, infração à lei, contrato social ou estatuto — mera inadimplência da empresa NÃO gera responsabilidade pessoal (Súmula 430 do STJ).
2. Para dissolução irregular (fundamento mais comum da PGFN): aplique a Súmula 435 do STJ ('Presume-se dissolvida irregularmente a empresa que deixar de funcionar no seu domicílio fiscal, sem comunicação aos órgãos competentes, legitimando o redirecionamento da execução fiscal para o sócio-gerente'). Mas questione: (a) se o cliente era sócio-gerente à data da dissolução; (b) se houve notificação válida de inexistência no endereço antes do redirecionamento; (c) se a empresa apenas mudou de endereço sem comunicar, mas continua em atividade — circunstância que exige prova concreta e não afasta automaticamente a presunção. O status cadastral ativo, isoladamente, não comprova funcionamento no domicílio fiscal nem desfaz a Súmula 435. Observe ainda o Tema 981 do STJ (REsp 1.645.333/SP): o redirecionamento fundado em dissolução irregular pressupõe que o redirecionado detivesse poderes de administração na data da dissolução irregular (ou de sua presunção), ainda que não os detivesse na data do fato gerador — não basta ter sido gerente na data do fato gerador.
3. Para ex-sócio: aplique o Tema 962 do STJ (REsp 1.377.019/SP, julgado em 24/11/2021): o redirecionamento fundado em dissolução irregular NÃO pode ser autorizado contra o sócio ou o terceiro não sócio que, embora exercesse poderes de gerência ao tempo do fato gerador do tributo inadimplido, sem incorrer em excesso de poderes ou infração à lei, retirou-se regularmente da sociedade e não deu causa à posterior dissolução irregular.
4. Verifique prescrição do redirecionamento: o STJ fixou no Tema 444 (REsp 1.201.993/SP, julgado em 08/05/2019) que o prazo para redirecionar é de 5 anos, contados da citação da pessoa jurídica quando a dissolução irregular lhe for anterior; se o ato ilícito (dissolução irregular) for posterior à citação, o prazo conta-se da data da sua prática ou da ciência inequívoca pela Fazenda, respeitada a ausência de inércia do exequente. Não conclua apenas pela passagem do tempo: demonstre os marcos e a inércia exigida pelo Tema 444, confrontando atos concretos de cobrança. Confira também o art. 174 na redação temporalmente aplicável após a LC 236/2026, sem presumir retroatividade de novos marcos interruptivos.
5. Indique os meios processuais: Exceção de Pré-Executividade (EPE) se a matéria for de ordem pública e não demandar dilação probatória; Embargos à Execução (prazo de 30 dias, com termo inicial conforme a garantia: depósito, juntada da prova de fiança bancária ou seguro garantia, ou intimação da penhora, nos termos do art. 16 da Lei 6.830/80) se necessitar de produção de prova.
6. Confira se o nome do responsável consta da CDA e distribua o ônus probatório conforme os Temas 103 e 104/STJ; a via de exceção não substitui embargos quando a defesa exigir dilação probatória. Alerte sobre a necessidade de suspender a penhora de bens pessoais: pedido de tutela de urgência nos embargos ou na EPE, demonstrando fumaça do bom direito (ilegitimidade do redirecionamento) e perigo de dano (alienação de bem de família ou ativo essencial).

Estrutura de saída:
- Qualificação do réu e histórico do redirecionamento
- Fundamento legal do art. 135, III, CTN e limitações jurisprudenciais
- Argumento central de defesa (ilegitimidade passiva + prescrição, se cabível)
- Meio processual adequado (EPE ou Embargos) com justificativa
- Pedido de suspensão da constrição
- Minuta da peça processual

Tom: técnico, preciso nos precedentes do STJ, com argumentação hierarquizada do mais forte ao mais subsidiário.

## Dicas

• Verifique IMEDIATAMENTE a certidão do CNPJ e do domicílio fiscal da empresa: a situação cadastral 'ativa' não afasta, por si só, a dissolução irregular; confronte diligências no endereço, comunicações e provas efetivas de funcionamento.
• Distinga os Temas 981 e 962/STJ: gerência na dissolução e retirada regular sem causar a dissolução posterior possuem pressupostos diferentes. Obtenha alterações contratuais e prova dos atos de gestão; não prometa exclusão apenas pela saída formal.
• Bem de família do sócio é impenhorável (Lei 8.009/90) mesmo em execução fiscal, exceto tributos decorrentes do próprio imóvel — argua imediatamente se o bem penhorado for a residência.
• Na EPE, limite os argumentos a matérias demonstráveis por prova pré-constituída, sem dilação probatória (prescrição, ilegitimidade de parte, nulidade de CDA) — incluir argumentos que dependam de dilação probatória pode levar à rejeição liminar da EPE.
• Se a empresa ainda está ativa mas mudou de endereço sem comunicar, oriente o cliente a regularizar o domicílio fiscal na RFB imediatamente — a regularização é útil, mas não desfaz automaticamente a presunção nem elimina responsabilidade por fatos anteriores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
