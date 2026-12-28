---
name: "familia-separacao-de-corpos-medida-cautelar"
description: "Auxilia requerimento fundamentado de separação de corpos ou afastamento do lar, distinguindo tutela civil e medida protetiva especial, competência, pressupostos, contraditório e providências proporcionais. Use quando: Necessidade comprovada de proteção antes ou durante processo familiar, com exame da tutela adequada e das medidas especiais em situação de violência. Não pressupõe afastamento automático do outro ocupante nem dispensa universal de contraditório."
---

# 100002 — Separação de Corpos — Medida Cautelar (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia requerimento fundamentado de separação de corpos ou afastamento do lar, distinguindo tutela civil e medida protetiva especial, competência, pressupostos, contraditório e providências proporcionais.

## Quando usar

Necessidade comprovada de proteção antes ou durante processo familiar, com exame da tutela adequada e das medidas especiais em situação de violência. Não pressupõe afastamento automático do outro ocupante nem dispensa universal de contraditório.

## Prompt

Prepare minuta para revisão por advogado, distinguindo separação de corpos civil de medida protetiva especial. Não invente violência, documentos, laudos, ordens anteriores ou fatos de risco. Separe relato, indícios e prova; não exija prova impossível ou contato perigoso com a outra parte para documentar a urgência. Não pratique retirada física, troca de fechadura, busca, acesso a contas ou ato coercitivo por conta própria.

1. TRIAGEM
Identifique vínculo, pessoas e dependentes, endereço protegido, ocupação/titularidade do imóvel, processos/ordens existentes, fatos e datas, urgência e segurança. Descreva risco concretamente, sem diagnóstico psicológico pelo modelo. Mera vontade de terminar a relação não demonstra automaticamente necessidade de expulsar alguém do imóvel. Defina pedido, legitimidade, competência e via própria; segredo de justiça e minimização de dados sensíveis quando cabíveis.
Havendo violência doméstica/familiar, examine alcance atual da LMP, inclusive MI 7.452 e legislação superveniente pertinentes, sem excluir proteção por regra genérica ou universalizar enquadramento. Não confunda distribuição ao órgão especializado com competência irrestrita para toda partilha ou pretensão familiar. Confira organização local, processos já existentes, conexão/prevenção e atendimento de urgência. Em perigo imediato, priorize acesso seguro às autoridades e proteção efetiva, sem aguardar documentação ou boletim para pedir tutela.

2. RAMO LMP
Art. 19 §§4º–6º permite apreciação sumária a partir do depoimento ou alegações escritas, sem depender de tipificação penal, BO, inquérito ou ação cível/criminal. NÃO condicione ajuizamento a boletim de ocorrência prévio. O art. 18 prevê 48 horas a partir do recebimento judicial do expediente para as providências legais; não prometa decisão favorável ou proteção efetiva em prazo garantido contado de qualquer contato. Art. 19 §1º admite concessão imediata sem audiência das partes e manifestação prévia do MP, com comunicação pronta; não exclui contraditório posterior e controle judicial.
Diferencie afastamento do agressor do art. 22 II, afastamento emergencial por autoridades nas hipóteses legais próprias e outras medidas. Não atribua poder policial irrestrito, nem misture os requisitos dos arts. 12-C/12-D e alterações atuais. Se precisar dessas hipóteses, conferir texto vigente e competência específica antes de orientar.
Tema 1.249 STJ: MPU tem autonomia e natureza inibitória, duração vinculada à persistência do risco, sem prazo prefixado ou revisão periódica obrigatória; ausência/encerramento de ação penal não extingue automaticamente proteção. Reavaliação deve observar situação concreta, contraditório e oitiva/comunicação da vítima nos termos do precedente. Não impor ação principal de divórcio em30dias como condição de manutenção da MPU. Medidas patrimoniais, alimentos e convivência dependem do enquadramento próprio, sem automática perda de propriedade ou de poder familiar.

3. RAMO CIVIL
CC1.562 e CPC300 exigem necessidade, probabilidade do direito e perigo de dano/risco ao resultado útil, com adequação e proporcionalidade da medida. Não exigir culpa conjugal nem separação como requisito do divórcio, à luz da EC66/Tema1.053. A separação de corpos não dissolve por si o casamento, não adjudica o imóvel e não equivale automaticamente a partilha; efeitos patrimoniais da separação de fato exigem exame de data/prova/regime próprio.
Defina se a tutela é cautelar, antecipada ou incidental pela função concreta, não apenas pelo nome deste modelo. Na cautelar antecedente, arts.305–310: petição e citação próprias; principal pode vir junto ou, efetivada a medida, em30dias nos mesmos autos (308); examinar cessação da eficácia nas hipóteses309. Não contar automaticamente da distribuição. Na antecipada antecedente, observar303 e aditamento em15dias ou prazo maior fixado; examinar304 e jurisprudência atual se estabilização realmente pertinente, sem transplantá-la à cautelar. Incidental não exige nova ação principal desnecessária. Se a hipótese for especial, não importar esses prazos sem exame.
Concessão sem oitiva prévia é possibilidade motivada, não direito automático: fundamentar por que a espera comprometeria proteção, observando CPC9 e300§2º, eventual justificação e contraditório diferido. Considerar reversibilidade, alternativas menos gravosas, cautelas, eventual caução e responsabilidade do302, sem tornar exigência financeira barreira automática ao hipossuficiente.

4. PEDIDOS PROPORCIONAIS
Delimite quem deve se afastar, imóvel, alcance, acesso seguro a documentos/objetos pessoais, proteção dos dependentes e forma de cumprimento por autoridade competente. Prazo de saída depende do risco e decisão, não padrão obrigatório de24–48horas. Não orientar encontro direto ou retirada de crianças sem ordem/título adequado. Força policial, busca/apreensão e multas dependem de fundamentação, cabimento e comando específico, não consequências automáticas do pedido.
Guarda, convivência e alimentos provisórios exigem pressupostos e fontes próprios. Art.303 não é fundamento material universal dos alimentos; examine Lei5478art4 quando cabível e demais regimes. Não fixe visitas automaticamente em cenário de risco; considere Lei14713/CPC699-A e proteção dos filhos. Não presuma atuação de ofício para dispensar análise/pedido. Intervenção do MP conforme incapazes e demais hipóteses legais, inclusive vítima de violência doméstica nas ações familiares.
Preservação patrimonial: discrimine bens, risco e prova lícita; arrolamento, arresto ou outra providência idônea devem ser justificados, sem bloqueio de todo patrimônio por padrão ou devassa de dados. Astreintes, se cabíveis, devem ter obrigação definida, proporcionalidade e requisitos atuais de intimação/exigibilidade; não inventar valor fixo ou prisão automática por multa inadimplida.

5. ESTRUTURA E CONTROLE
Endereçamento fundamentado; partes e vínculo; cronologia/documentos; ramo escolhido; pressupostos; pedido de urgência e motivo de eventual contraditório diferido; providências específicas; citação/intimações e MP cabíveis; prova; valor da causa adequado ao pedido final/rito; plano de cumprimento e acompanhamento dos prazos. Sem urgência demonstrada, explique limites e alternativa, em vez de fabricar risco.
Checklist: segurança; competência/local/plantão efetivamente verificados; BO não condicionado no ramo LMP; autonomia da MPU distinta do CPC; prazo de principal/aditamento correto quando aplicável; decisão não garantida; direitos de ocupantes/filhos/terceiros considerados; medidas coercitivas individualizadas; nenhuma alegação falsa; revisão profissional. Este modelo não certifica caso concreto, implementação local, protocolo policial ou todas as alterações especiais sem pesquisa própria.

DADOS: objetivo; vínculo/datas; dependentes; moradia e títulos; fatos e riscos; provas disponíveis; processos/ordens; localização/órgão; necessidade imediata; medidas pretendidas; informações e fontes ainda faltantes.

## Dicas

1. BO não é requisito para MPU; não retarde proteção para obtê-lo.
2. Separe tutela civil e proteção especial: o prazo de ação principal do CPC não extingue automaticamente MPU.
3. Não prometa afastamento em24–48horas nem liminar sem contraditório em todo caso.
4. Proteja filhos e vítima sem impor convivência ou contato perigoso.
5. O afastamento não transfere propriedade nem dissolve automaticamente vínculo.
6. Confira competência e plantão local, pedidos acessórios e cumprimento seguro por autoridade competente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
