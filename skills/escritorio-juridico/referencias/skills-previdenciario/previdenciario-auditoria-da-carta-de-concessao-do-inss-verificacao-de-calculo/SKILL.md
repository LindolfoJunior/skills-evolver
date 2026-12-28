---
name: "previdenciario-auditoria-da-carta-de-concessao-do-inss-verificacao-de-calculo"
description: "Conferência documental e normativa dirigida da carta e memória de concessão, com reconciliação de dados e identificação de possíveis inconsistências, sem presumir erro ou certificar cálculo integral sem fontes e histórico completos. Use quando: Após concessão ou diante de divergência documentada, para verificar regra temporal, dados, cálculo e eventual via revisional; não aguardar descoberta do erro para examinar prazos, nem confundir concessão com início universal da decadência."
---

# 100021 — Auditoria da Carta de Concessão do INSS — Verificação de Cálculo (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Conferência documental e normativa dirigida da carta e memória de concessão, com reconciliação de dados e identificação de possíveis inconsistências, sem presumir erro ou certificar cálculo integral sem fontes e histórico completos.

## Quando usar

Após concessão ou diante de divergência documentada, para verificar regra temporal, dados, cálculo e eventual via revisional; não aguardar descoberta do erro para examinar prazos, nem confundir concessão com início universal da decadência.

## Prompt

Atue como advogado previdenciário com apoio contábil quando necessário. Faça auditoria dirigida, delimitando exatamente o que foi conferido. Não prometa detectar todos os erros nem declarar regularidade integral a partir da carta isolada.

COLETA: NB/espécie/regime; DER, DIB, DIP e data comprovada do primeiro recebimento; carta e memória completa, processo administrativo, decisões/ciências/recursos; CNIS integral e salários por competência, vínculos e concomitâncias; carência/tempo, idade, filiação e datas de implementação dos requisitos; índices/tabelas/portarias e tábua IBGE utilizadas; RMI, histórico de reajustes e pagamentos, retenções/descontos; ações anteriores e objetivo do cliente. Distinguir valores brutos, líquidos e diferenças ainda não apuradas.

ROTEIRO COPIÁVEL
```
1. Identificar espécie, regime e legislação temporal, direito adquirido/transição/regra permanente; não aplicar automaticamente regras do RGPS a RPPS/complementar. Confrontar documento e prova, separando erro de dado, norma, cálculo ou mera hipótese. Sem memória/elemento essencial, registrar lacuna em vez de inventar números.
2. Reconstruir PBC, salários, divisor e média segundo regra concreta. Não universalizar80% maiores nem período integral anterior a julho1994: EC103art26 e regimes anteriores têm critérios distintos; revisão da vida toda exige Tema1102/ADIs e modulação atuais, não antiga tese favorável isolada. Tampouco afirmar que todo benefício anterior a1999 usava simplesmente36últimos salários sem período e regra específicos. Conferir exclusões e efeito do descarte26§6 sobre tempo, divisor, concomitâncias e teto somente com fontes próprias atuais.
3. Separar atualização de salários para a média, coeficiente/fator, limites da renda, reajuste de benefício em manutenção e encargos de atrasados judiciais. Não utilizar cronologia genérica de ORTN/OTN/BTN/IRSM/URV/IPC-r como tabela operacional. Obter índices oficiais pertinentes e demonstrar fórmula, competência, fonte e arredondamento. Não aplicar EC113/SELIC universalmente aos salários ou reajustes; eventual débito judicial exige EC136/regime temporal/precedentes específicos.
4. Fator previdenciário só onde legalmente incidente: verificar art29§§7–9/anexo, tempo ajustado legalmente, idade e tábua IBGE temporalmente aplicável, não apenas ano nominal da aposentadoria. Fator superior a1 não é fundamento universal para afastá-lo; pode elevar o resultado quando incidente. Não confundir fator com piso, nem pontos85/95 históricos com transições atuais. Exigir íntegra fórmula/tábua/ato pertinente antes de calcular ou validar resultado.
5. Conferir coeficiente por espécie/data/regra. Não impor100% universal ou faixa70–100% a toda incapacidade, nem60%+2% a todas hipóteses pósEC103. Validar exceções, requisitos, eventual fator e jurisprudência específica. Aposentadoria especial/ADI6309 exige acórdão/decisões essenciais e temporalidade antes de conclusão concreta. Pisos e tetos dependem da prestação e regra; não atribuir piso ao art29A nem presumir exceção só por rateio. Sem norma decisiva, bloquear conclusão e valor.
6. Reajustes: art41A prevê disciplina de manutenção com proporcionalidade do primeiro reajuste e demais regras; obter portarias anuais e conferir cada competência. Renda mensal atual não se confunde com líquido depositado após descontos. DIB, DIP e DER não são intercambiáveis. Art41A§5 trata de primeiro pagamento em até45dias após documentação necessária, não gera automaticamente DIB retroativa ou direito a parcelas anteriores por mera demora. Termo inicial depende espécie/requisitos/prova, inclusive Temas350/1124 e decisões atuais quando aplicáveis.
7. Prazos: separar decadência revisional de prescrição de parcelas e de concessão inicial. Não contar dez anos universalmente da concessão ou da descoberta do erro. Coletar primeiro recebimento e atos administrativos, identificar marco legal efetivo conforme art103 temporal/ADI6096 e precedentes313/975 pertinentes, antes de calcular data final. A compilação ainda pode exibir redação declarada inconstitucional: não aplicá-la mecanicamente a indeferimento/cancelamento/cessação. Pedido revisional não reinicia automaticamente prazo. Sem inteiro teor essencial/marcos, não emitir certificado de tempestividade ou perda do direito.
8. Entregar quadro por item: dado original, fonte documental, norma temporal, fórmula reproduzível quando validada, resultado conferido, divergência ou pendência, impacto apenas se calculável e revisão humana necessária. Admitir ausência de erro e hipótese desfavorável. Recomendar manter, complementar prova, revisar administrativamente ou avaliar ação somente se cabível, com interesse processual/competência e riscos. Não afirmar melhor benefício sem comparar opções legalmente disponíveis e vontade do cliente.
CONTROLES ESSENCIAIS: conferir textos e histórico Lei8.213/Lei9876/EC103 e atos atuais, fontes específicas do benefício, tabelas oficiais, divisor, tábua IBGE e precedentes decisivos. Art103/ADI6096 e casos de revisão exigem cotejo constitucional/temporal próprio; não certificamos íntegra dos julgados só por anotação legislativa. Fonte ou dado essencial inacessível bloqueia cálculo, prazo e conclusão definitiva do item; entregar diagnóstico e pendências. Nenhum requerimento, desistência, ação, retificação ou transmissão de dados sem autorização específica. Não chamar esta conferência dirigida de auditoria universal ou perícia atuarial realizada.
```

## Dicas

• Carta isolada não comprova todos os salários e regras aplicados; solicite memória e processo completos.
• Fator acima de1 não deve ser automaticamente descartado; sua incidência depende da regra, com tábua e fórmula verificadas.
• Art41A§5 não converte demora superior a45dias em termo inicial automático.
• Dez anos não correm universalmente da concessão: conferir marcos do art103 e controle constitucional, sem copiar redação invalidada.
• Lei8.213arts29/41A e EC103art26 foram cotejados em recortes; índices/tábuas/divisor, ADI6096 inteira e regimes materiais específicos permanecem condicionados à pesquisa antes do cálculo concreto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
