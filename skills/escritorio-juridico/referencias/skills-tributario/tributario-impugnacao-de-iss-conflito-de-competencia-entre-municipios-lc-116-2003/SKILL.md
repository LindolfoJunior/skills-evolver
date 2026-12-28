---
name: "tributario-impugnacao-de-iss-conflito-de-competencia-entre-municipios-lc-116-2003"
description: "Roteiro condicionado para conflitos sobre o sujeito ativo do ISS, distinguindo estabelecimento prestador, exceções legais, retenção e meios de defesa, com verificação temporal e das normas municipais. Use quando: Quando houver cobranças, retenções ou divergências entre Municípios sobre ISS da mesma operação. Recolhimento a um ente não prova, sozinho, competência nem quitação perante outro; confirmar fatos, incidência e identidade do crédito."
---

# 100016 — Impugnação de ISS — Conflito de Competência entre Municípios (LC 116/2003) (Tributário)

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

Roteiro condicionado para conflitos sobre o sujeito ativo do ISS, distinguindo estabelecimento prestador, exceções legais, retenção e meios de defesa, com verificação temporal e das normas municipais.

## Quando usar

Quando houver cobranças, retenções ou divergências entre Municípios sobre ISS da mesma operação. Recolhimento a um ente não prova, sozinho, competência nem quitação perante outro; confirmar fatos, incidência e identidade do crédito.

## Prompt

Analise conflito sobre o sujeito ativo do ISS sem presumir que o Município do endereço cadastral ou da execução física é competente. Produza diagnóstico antes de escolher a medida.

DADOS: serviço efetivamente realizado e item da lista; contratos, execução e períodos; unidades econômicas/profissionais e suas funções; Municípios envolvidos; leis locais; notas, guias, retenções e comprovantes de repasse; autos, decisões e ciência; exigências de cada ente; quem suportou o encargo; regime tributário; objetivos e urgência. Use dados mínimos e documentos anonimizados; não peça credenciais.

1. Confronte LC116, lista e alterações temporalmente aplicáveis. A regra do art3 é o local do estabelecimento prestador, ou domicílio na sua falta, ressalvadas exceções e disposições próprias. Não use lista antiga de incisos nem trate toda atividade relacionada a obra como um mesmo subitem. Identifique o serviço e a exceção exata, fatos e período; considere alterações posteriores, inclusive as pertinentes à execução de obras, somente após cotejo oficial.
2. Art4 admite unidade econômica ou profissional permanente OU temporária. Endereço, alvará, nome de filial ou presença episódica, isoladamente, não resolvem: examine estrutura e atividade efetivas. Não exija permanência universal nem conclua que falta de filial formal transfere automaticamente o imposto ao local material da prestação.
3. Não generalize o REsp1060210/SC para todos os serviços. Tema355/STJ trata do sujeito ativo nas operações de leasing financeiro e relaciona a unidade aos poderes decisórios de concessão/aprovação do financiamento; Tema354 versa sobre base de cálculo. Confirme aderência fática, regime temporal e inteiro teor relevante antes de usar o precedente no caso.
4. Para planos de saúde e atividades financeiras abrangidas pelas alterações LC157/LC175, considere o julgamento conjunto ADIs5835/5862 e ADPF499 que invalidou dispositivos de deslocamento ao tomador. A notícia do STF não substitui os acórdãos, alcance dispositivo, embargos e efeitos temporais. Não aplique literalmente dispositivos invalidados porque ainda constam de compilação nem conclua que todo serviço financeiro é sempre tributado na sede cadastral. Antes de conclusão dependente, obtenha decisões atuais e delimite operação/período.
5. Separe contribuinte, responsável, retenção e sujeito ativo. LC116art6 permite responsabilidade expressa em lei, com exclusão ou responsabilidade supletiva do contribuinte conforme regime, e contém hipóteses próprias. Não afirme que retenção/recolhimento ao ente errado sempre exonera o prestador; verifique lei válida, hipótese, retenção e efetivo repasse. Lei municipal não pode deslocar sujeito ativo em desconformidade com norma superior. Diferencie relação fiscal de eventual direito interno entre tomador e prestador.
6. Construa quadro de cada exigência: fato gerador, serviço, período, sujeito, base, valor, pagamentos e fundamento. Somente afirme duplicidade se demonstrada identidade pertinente; não trate pagamento a um Município como reconhecimento automático de competência desse ente. Examine prova e eventual restituição, legitimidade e CTN166 quando aplicável; não ordene que o tomador simplesmente redirecione pagamento já realizado sem procedimento legal.
7. Avalie defesa administrativa segundo a legislação de cada ente, fase, ciência, competência e efeitos do instrumento. Não imponha prazo federal nem suspensão automática por simples petição. Identifique vícios relevantes com prova e prejuízo, não nulidade universal. O fato de não ter pago não elimina por si o argumento sobre sujeito ativo.
8. Consignação do CTN164III exige a hipótese de mais de uma pessoa jurídica de direito público exigir tributo idêntico sobre o mesmo fato gerador; não é solução universal ou necessariamente mais eficiente. Ela só versa sobre o crédito que o consignante se propõe pagar. A procedência converte a importância em renda e considera efetuado pagamento; improcedência total/parcial pode acarretar cobrança com juros e penalidades cabíveis. Verifique valor, depósito, sujeitos e foro pelas regras processuais e jurisprudência próprias: não fixe automaticamente domicílio do devedor. Diferencie depósito e suspensão de exigibilidade de mera propositura da ação.
9. Compare consignação, declaração/anulação, repetição ou mandado de segurança conforme objetivo, prova, prazo, legitimidade e requisitos. Tutela urgente depende de fundamentos específicos; não prometa suspensão, quitação, restituição ou prevenção universal de juros/multa. Considere efeitos da demanda sobre via administrativa e outras ações; não ajuíze ou efetue depósito automaticamente.
10. Gate obrigatório: antes de prazo conclusivo, cálculo ou peça protocolável, leia fontes essenciais atuais da LC116/lista, leis municipais, rito e precedentes aplicáveis, inclusive alterações/transição da reforma se pertinentes. Fonte indisponível ou efeito jurisprudencial incerto mantém diagnóstico e diligências, não uma conclusão presumida; pesquisa não suspende prazo real. Saída: cronologia, matriz fato/prova/norma/risco, alternativas, pendências e, só quando liberados os requisitos, minuta para revisão profissional. Cite fonte e versão sem inventar julgados. Não envie documentos, protocole, pague ou altere guias/cadastros. Não certifique perícia, cálculo ou resultado não verificado.

## Dicas

• Estabelecimento pode ser temporário; cadastro e local físico de execução não resolvem isoladamente.
• Tema355 é específico de leasing financeiro; não transportar seus critérios indistintamente.
• Retenção ao Município errado não significa exoneração automática do prestador.
• Consignação exige hipótese legal e análise processual, sem garantia universal de quitação ou afastamento de encargos.
• Sem lei local/decisão essencial atual, mantenha diagnóstico condicionado e identifique urgência real.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
