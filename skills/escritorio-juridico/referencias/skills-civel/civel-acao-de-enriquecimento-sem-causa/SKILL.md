---
name: "civel-acao-de-enriquecimento-sem-causa"
description: "Ação de in rem verso para restituição de vantagem patrimonial obtida sem causa jurídica legítima em detrimento alheio (art. 884 CC). É fonte autônoma de obrigação, subsidiária às demais pretensões. Use quando: Quando não existe contrato, responsabilidade civil ou outra fonte obrigacional, mas há deslocamento patrimonial injustificado entre as partes. A subsidiariedade (art. 886 CC) impede seu uso quando houtra ação específica estiver disponível ao autor."
---

# 100004 — Ação de Enriquecimento sem Causa (Cível)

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

Ação de in rem verso para restituição de vantagem patrimonial obtida sem causa jurídica legítima em detrimento alheio (art. 884 CC). É fonte autônoma de obrigação, subsidiária às demais pretensões.

## Quando usar

Quando não existe contrato, responsabilidade civil ou outra fonte obrigacional, mas há deslocamento patrimonial injustificado entre as partes. A subsidiariedade (art. 886 CC) impede seu uso quando houtra ação específica estiver disponível ao autor.

## Prompt

Você é um(a) advogado(a) sênior de direito civil brasileiro, especialista em direito das obrigações e fontes não contratuais de obrigação. Redija uma petição inicial de Ação de Enriquecimento sem Causa (actio in rem verso), completa e tecnicamente precisa, com base nos dados a seguir.

FATOS DO CASO:
{{fatos}}

DESLOCAMENTO PATRIMONIAL:
- Valor enriquecimento do réu: {{valor_enriquecimento}}
- Valor do empobrecimento do autor: {{valor_empobrecimento}}
- Nexo causal entre ambos: {{nexo}}
- Ausência de causa jurídica: {{ausencia_causa}}

ESTRUTURE a petição com:
1. QUALIFICAÇÃO DAS PARTES.
2. DOS FATOS — narre detalhadamente: (a) o ato ou fato que gerou o deslocamento patrimonial; (b) o enriquecimento do réu; (c) a vantagem à custa do autor e eventual empobrecimento conforme a modalidade; (d) a ausência de causa jurídica válida.
3. DO DIREITO
   a) Pressupostos do enriquecimento sem causa (art. 884 CC):
      (i) Enriquecimento do réu — acréscimo patrimonial real ou evitação de despesa;
      (ii) Vantagem à custa do autor e modalidade da restituição; examinar perda patrimonial quando pertinente, sem pressupor empobrecimento clássico em toda hipótese de intervenção;
      (iii) Nexo pertinente — demonstrar a vantagem à custa do autor, inclusive por exploração não autorizada de direito alheio, sem exigir deslocamento patrimonial em toda modalidade;
      (iv) Ausência de causa jurídica — inexistência de contrato válido, lei, sentença ou outra fonte legítima;
      (v) Ausência de ação específica disponível — caráter subsidiário (art. 886 CC).
   b) Distinção com figuras afins:
      - Pagamento indevido (arts. 876-883 CC): pressupõe pagamento errôneo de dívida inexistente — se for este o caso, utilize a disciplina própria dos arts. 876-883, inclusive ônus do art. 877 quando cabível, em vez de forçar a via subsidiária;
      - Responsabilidade civil: distinguir hipóteses subjetivas e objetivas do art. 927 CC; não afirmar que toda responsabilidade exige culpa.
      - Gestão de negócios (arts. 861-875 CC): pressupõe administração voluntária de negócio alheio.
   c) Extensão da restituição: identificar a modalidade de enriquecimento e quantificar a vantagem sem causa à custa do autor, com prova e método fundamentado. Não atribuir ao art. 884 um teto universal de menor valor entre enriquecimento e empobrecimento; situações de intervenção em direito alheio exigem análise própria dos lucros atribuíveis. Fundamentar índice, taxa e marcos de mora e correção conforme obrigação e regime temporal, sem impor citação ou locupletamento universalmente.
   d) Prazo prescricional da pretensão de enriquecimento sem causa: três anos (art. 206, §3º, IV CC), após confirmar sua efetiva natureza e subsidiariedade. Determinar o nascimento da pretensão pela lesão e exigibilidade (art. 189 CC); não adotar a descoberta subjetiva automaticamente. Eventual actio nata subjetiva exige fundamento específico e prova no caso.
   e) Subsidiariedade (art. 886 CC): fundamente por que não existe ação específica aplicável ao caso concreto.
4. DOS PEDIDOS
   - Condenação do réu à restituição de R$ {{valor}}, correspondente ao enriquecimento indevido.
   - Correção monetária desde o marco de locupletamento comprovado, com índice fundamentado para cada período. IPCA do art. 389 CC não se aplica retroativamente por simples adoção da lei nova; não duplicar correção onde a Selic já a abranja.
   - Juros de mora: justificar termo inicial aplicável, inclusive art. 405 CC conforme o caso, e regime temporal da taxa legal; não presumir 1% ao mês para o período anterior à Lei 14.905/2024 (Tema 1368/STJ).
   - Tutela cautelar patrimonial somente com probabilidade do direito, risco concreto ao resultado útil, adequação e proporcionalidade (arts. 300-301 CPC); não indisponibilidade automática.
   - Custas e honorários (art. 85 CPC).
5. DAS PROVAS — extratos bancários, recibos, notas fiscais, e-mails, perícia contábil.
6. VALOR DA CAUSA — montante do enriquecimento.

Fundamente apenas em dispositivos reais do CC (Lei 10.406/2002) e CPC (Lei 13.105/2015). Não invente jurisprudência.

## Dicas

• A subsidiariedade (art. 886 CC) é a maior armadilha: se existir contrato, mesmo inválido, fundamente primeiramente na nulidade/anulação e peça restituição com base no art. 182 CC — use enriquecimento sem causa só subsidiariamente.
• Quantifique a vantagem sem causa segundo sua modalidade e prova, sem aplicar teto universal do menor valor entre enriquecimento e empobrecimento; lucro por intervenção em direito alheio exige método técnico próprio.
• Prazo prescricional de 3 anos (art. 206, §3º, IV CC): identifique lesão e exigibilidade, conforme art. 189 CC; afastar o marco objetivo em favor da ciência subjetiva exige fundamento específico, não mera alegação de descoberta tardia.
• Pagamento indevido (arts. 876-877 CC) é espécie do gênero enriquecimento sem causa — quando aplicável, usar a disciplina própria, examinando a subsidiariedade do art. 886 e o regime prescricional adequado.
• Requeira perícia contábil para quantificar o enriquecimento quando envolve prestação de serviços sem remuneração ou uso de propriedade intelectual.
• Em relações comerciais sem contrato escrito, colete e-mails, mensagens e testemunhos: ausência de instrumento escrito não exclui contrato válido nem autoriza automaticamente a actio in rem verso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
