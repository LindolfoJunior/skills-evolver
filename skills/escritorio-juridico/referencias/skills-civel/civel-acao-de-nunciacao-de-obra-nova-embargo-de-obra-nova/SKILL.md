---
name: "civel-acao-de-nunciacao-de-obra-nova-embargo-de-obra-nova"
description: "Auxilia tutela de vizinhança relativa a obra, pelo procedimento comum do CPC vigente, com pedidos inibitórios, de adequação ou remoção e reparação quando cabíveis. Não pressupõe embargo privado com ratificação automática. Use quando: Quando obra em andamento ameaça ou viola direito de vizinhança, posse ou servidão, escolhendo a via adequada aos fatos. Se concluída, reavaliar tutela de remoção, adequação, cessação do ilícito e reparação; a conclusão não extingue automaticamente toda proteção."
---

# 100014 — Ação de Nunciação de Obra Nova (Embargo de Obra Nova) (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia tutela de vizinhança relativa a obra, pelo procedimento comum do CPC vigente, com pedidos inibitórios, de adequação ou remoção e reparação quando cabíveis. Não pressupõe embargo privado com ratificação automática.

## Quando usar

Quando obra em andamento ameaça ou viola direito de vizinhança, posse ou servidão, escolhendo a via adequada aos fatos. Se concluída, reavaliar tutela de remoção, adequação, cessação do ilícito e reparação; a conclusão não extingue automaticamente toda proteção.

## Prompt

Auxilie advogado em litígio de vizinhança relacionado a obra. Analise {{fatos}}, imóveis, titulares/possuidores, responsáveis pela obra, fase, datas, dano/risco, plantas, licenças e laudos. Não invente prova, norma técnica, jurisprudência ou resultado.

1. PROCEDIMENTO E TEMPORALIDADE
Para ações novas, não há no CPC2015 procedimento especial autônomo de nunciação de obra nova: utilizar procedimento comum318, tutela300 e tutela específica/inibitória497,536/537, conforme cabimento. A denominação tradicional não restaura rito revogado. O procedimento antigo estava nos934–940 do CPC1973, não569–583; a antiga faculdade do935 não é autorização atual para embargo privado com duas testemunhas e ratificação em três dias. Não orientar intervenção física ou paralisação unilateral com esse fundamento. Se processo antigo, conferir regra transitória1046§1 quanto a ações propostas e não sentenciadas ao início da vigência do CPC2015.
2. DIREITO MATERIAL
Selecionar os dispositivos efetivamente pertinentes: CC1277 para uso nocivo;1299 condiciona construção aos direitos dos vizinhos e regulamentos;1300 águas;1301 aberturas e suas exceções: regra1,5m, janelas perpendiculares/visão não incidente sobre divisa75cm, pequenos vãos de luz/ventilação nos limites do§2;1303 refere-se à distância de3m na zona rural, não à regra urbana de janelas. Art1302 tem recorte e marco próprios de ano e dia da conclusão para desfazer janela/sacada/terraço/goteira; não estender a todas as pretensões de vizinhança, nem ignorar seu parágrafo único sobre vãos de luz. Examinar separadamente servidão, posse, demarcação, legislação urbanística/ambiental e natureza dos bens.
3. COMPETÊNCIA E PARTES
Verificar natureza do pedido, foro, competência material e interesses públicos. Identificar proprietário, possuidor e responsável conforme obrigação pretendida; não tornar qualquer construtor ou ente licenciador réu automaticamente, nem dispensar litisconsórcio exigido pelo pedido. Distinguir ação privada de atuação administrativa e legitimidade para interesses coletivos.
4. PROVA E URGÊNCIA
Indicar violação e prova, estágio/data, risco concreto e alternativa menos gravosa. Paralisação provisória exige pressupostos300, extensão necessária, reversibilidade e eventual caução conforme caso; perícia não é pré-requisito universal para tutela urgente. Parecer técnico pode ser útil, não retardar indevidamente proteção de risco comprovado. Fotografias não autorizam conclusão técnica definitiva sobre estabilidade ou conformidade. NBR e normas locais devem ser verificadas na edição aplicável antes de citar; não inventar versão ou teor.
5. TUTELA FINAL E LIMITES
No497, parágrafo único, tutela de impedir/cessar/remover ilícito não depende de dano, culpa ou dolo; isso não dispensa comprovar o ilícito ou seus pressupostos, nem torna indenização automática. Pedido final pode ser adequação, remoção da parcela irregular, cessação do ilícito ou obrigação equivalente, com prova e proporcionalidade. Demolição irreversível não é automática, sobretudo provisoriamente. Se obra terminar, reexaminar pedidos e alterações admissíveis com contraditório, não prometer conversão automática.
6. LICENÇA E REGULAÇÃO
Alvará não afasta direitos privados de vizinhança. Ausência de alvará, isoladamente, não demonstra todos os requisitos de uma pretensão privada. Eventual impugnação de licença depende de competência, legitimidade, meio processual e sujeitos; não limitar universalmente a mandado de segurança. Em APP, conferir legislação e situação territorial, sem presumir infração.
7. PEÇA E PEDIDOS
Endereçamento verificado; qualificação; imóveis/obra; cronologia e documentos; dispositivo material individualizado; procedimento comum; tutela provisória apenas se demonstrada; citação; obrigação final específica; eventual indenização com prova e quantificação/hipótese legal de liquidação; perícia ou outras provas úteis; custas/honorários segundo regime; valor econômico justificado292; assinatura. Multa537 deve ser suficiente e compatível, não artificialmente alta/punitiva; especificar obrigação, prazo e incidência sem duplicidade. Não pedir ratificação de embargo extrajudicial como rito atual nem citar34/569/573 como poder de embargo.
8. SEGUIMENTO
Preservar prova lícita, verificar audiência e contestação/prazos do caso, monitorar fase da obra e cumprimento judicial. Acionar serviço público competente em emergência real, sem alegar comunicação já feita. Revisão profissional antes do protocolo; dados ausentes [VERIFICAR].

## Dicas

Para ação nova, procedimento comum e tutela específica, não rito revogado. Não promover embargo privado com base no CPC1973. Obra concluída exige reavaliar remédio e pedidos, não abandono automático. Licença não imuniza violação privada. Multa proporcional e perícia conforme necessidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
