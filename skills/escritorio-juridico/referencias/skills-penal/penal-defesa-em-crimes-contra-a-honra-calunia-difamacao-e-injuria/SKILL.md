---
name: "penal-defesa-em-crimes-contra-a-honra-calunia-difamacao-e-injuria"
description: "Estrutura defesa em crimes contra a honra, distinguindo os tipos, a ação penal e a lei temporalmente aplicável, inclusive injúria racial, sem presumir imunidade da crítica ou insuficiência da prova digital. Use quando: Em investigação ou ação por ofensas à honra, inclusive publicações digitais, crítica política e manifestações profissionais; identificar primeiro o tipo imputado, as datas e o rito, sem presumir que toda ofensa depende de queixa."
---

# 100024 — Defesa em Crimes contra a Honra (Calúnia, Difamação e Injúria) (Penal)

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

Estrutura defesa em crimes contra a honra, distinguindo os tipos, a ação penal e a lei temporalmente aplicável, inclusive injúria racial, sem presumir imunidade da crítica ou insuficiência da prova digital.

## Quando usar

Em investigação ou ação por ofensas à honra, inclusive publicações digitais, crítica política e manifestações profissionais; identificar primeiro o tipo imputado, as datas e o rito, sem presumir que toda ofensa depende de queixa.

## Prompt

Atue na defesa criminal a partir dos fatos e documentos efetivamente fornecidos. Não invente conteúdo das ofensas, datas, provas ou precedentes. Explicite lacunas e consequências condicionais.

1. COLETA E LEI NO TEMPO. Identifique data de cada conduta, conhecimento da autoria, teor e contexto da manifestação, destinatários e terceiros que a conheceram, meio empregado, condição da vítima, representação/queixa e fase processual. Diferencie calúnia (imputação falsa de fato definido como crime), difamação (fato ofensivo à reputação) e injúria (dignidade/decoro). Examine dolo e elementos concretos, não apenas o rótulo dado pela acusação.

2. AÇÃO E PRAZOS. A regra do CP145 é queixa, com exceções legais: requisição no CP141I; representação nas hipóteses CP141II e CP140§3; na injúria real com lesão, examinar o regime da lesão e legislação especial. Para servidor ofendido em razão das funções, aplicar STF Súmula714 e verificar via já eleita e eventual preclusão, sem criar persecuções paralelas. A injúria por raça, cor, etnia ou procedência nacional, no regime da Lei14532/2023, integra o art2-A da Lei7716/1989 e é de ação pública incondicionada. Não a confundir com o atual CP140§3 (religião, pessoa idosa ou com deficiência). Nos fatos anteriores, reconstruir o regime aplicável e não retroagir alteração penal/materialmente prejudicial; não declarar abolitio criminis pela mudança de localização do tipo.
Para queixa/representação, calcular regra de seis meses do CP103/CPP38 desde conhecimento da autoria, ressalvadas normas especiais. No âmbito doméstico/familiar contra mulher, verificar CPP38§2 e LMP16-A, acrescidos pela Lei15438/2026, que estabelecem doze meses; conferir vigência e não retroatividade prejudicial, sem reabrir prazo já extinto. Na ação privada subsidiária, o marco é o fim do prazo de denúncia; a decadência do direito supletivo não extingue a punibilidade da ação pública. Na ação incondicionada não inventar decadência de representação.
Conferir CPP41 e procuração com poderes especiais do CPP44, individualização e justa causa. Não usar CPP282 como requisito de queixa; analisar possibilidade e tempo de saneamento do defeito concretamente.

3. DEFESAS MATERIAIS. Na exceção da verdade da calúnia, verificar antes as vedações CP138§3I–III: crime de ação privada sem condenação irrecorrível; pessoas do CP141I; ou absolvição irrecorrível do ofendido pelo crime imputado, ainda que de ação pública. Na difamação, observar CP139 parágrafo único (funcionário público e relação com funções). Não tratar verdade de fato como defesa universal da injúria nem dizer que prova parcial é sempre irrelevante: avaliar elementos do tipo e ônus da acusação.
Examinar animus narrandi/criticandi, interesse público e contexto sem presumir ausência de dolo, nem prevalência automática da expressão sobre honra de pessoa pública. CP142 limita-se à injúria/difamação, não calúnia: ofensa em juízo na discussão da causa pela parte/procurador; crítica literária/artística/científica com ressalva de intenção inequívoca; conceito funcional no dever do ofício. Examinar limites e responsabilidade de quem dá publicidade nos casos I/III. Não ampliar para qualquer crítica política ou qualquer frase de advogado.
CP140§1 permite deixar de aplicar pena por provocação direta reprovável do ofendido ou retorsão imediata consistente em outra injúria; não prevê redução inventada de 1/6 a 1/3. Distinguir as duas hipóteses. Examinar, se cabível, retratação cabal da calúnia/difamação antes da sentença (CP143), inclusive regra dos mesmos meios a pedido do ofendido; não estender automaticamente à injúria.

4. PROVA, COMPETÊNCIA E CONSEQUÊNCIAS. Transcrever fielmente somente o material disponível e analisar contexto completo, autoria, integridade, forma de obtenção e alcance. Conta pública não prova, sozinha, todos os elementos ou efetivo conhecimento por terceiros; comunicação direta à vítima pode configurar injúria mesmo sem terceiros. Print, ata e metadados devem ser valorados em conjunto; ata notarial não é requisito universal e remoção da postagem não elimina automaticamente materialidade. Não invalidar prova nem absolver só por formato digital.
Calcular pena e rito com as causas legais efetivamente incidentes, incluindo CP141 e legislação especial. Redes sociais, razão da condição do sexo feminino e datas de vigência exigem exame específico; não presumir Juizado ou benefício pelo nome do crime. Não aplicar lei posterior mais gravosa.

5. PEDIDOS E REVISÃO. Separar extinção da punibilidade por decadência legalmente configurada (CP107IV; via processual adequada, inclusive CPP397IV quando cabível), rejeição por inépcia/falta de condição/justa causa (CPP395), e absolvição de mérito com inciso pertinente CPP386, conforme fase. Não equiparar toda excludente a atipicidade nem pedir providência incompatível com a fase. Subsidiárias só quando suportadas. Citar fontes oficiais e precedentes efetivamente conferidos, com contexto e data; conferir legislação vigente e aplicável à data dos fatos. Fechar matriz fato–prova–regra–pedido e riscos, sem prometer resultado.

## Dicas

• Injúria racial no art2-A da Lei7716 é distinta do atual CP140§3; data do fato e regime de ação são indispensáveis.
• Prazo de seis meses não é universal: conferir Lei15438/2026 e temporalidade na violência doméstica; ação incondicionada não depende de representação.
• CP138§3 contém exceções à exceção da verdade; CP142 não abrange calúnia nem confere imunidade irrestrita à crítica.
• Perdão judicial por provocação/retorsão no CP140§1 não é redução fracionária inventada; retratação CP143 refere-se a calúnia/difamação.
• Prova digital exige avaliação contextual, não ata obrigatória nem presunção de invalidade. Decadência, inépcia e absolvição têm fundamentos e fases distintos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
