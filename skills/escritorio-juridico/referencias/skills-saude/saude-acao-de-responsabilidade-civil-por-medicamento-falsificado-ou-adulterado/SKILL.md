---
name: "saude-acao-de-responsabilidade-civil-por-medicamento-falsificado-ou-adulterado"
description: "Analisa reparação por danos associados a medicamento falsificado, adulterado ou com defeito de qualidade, com prova do produto, origem, dano e causalidade. Distingue responsáveis, excludentes e vício de consumo de acidente de consumo, sem imputação automática ao fabricante legítimo ou a toda a cadeia. Use quando: Quando paciente ou vítima relata lesão, agravamento, despesas ou morte possivelmente ligados a medicamento irregular e precisa identificar a conduta de cada fornecedor. Serve para organizar rastreabilidade, perícia, alerta sanitário e pedidos reparatórios ou urgentes, sem depender de alerta prévio para investigar o caso."
---

# 100024 — Ação de Responsabilidade Civil por Medicamento Falsificado ou Adulterado (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa reparação por danos associados a medicamento falsificado, adulterado ou com defeito de qualidade, com prova do produto, origem, dano e causalidade. Distingue responsáveis, excludentes e vício de consumo de acidente de consumo, sem imputação automática ao fabricante legítimo ou a toda a cadeia.

## Quando usar

Quando paciente ou vítima relata lesão, agravamento, despesas ou morte possivelmente ligados a medicamento irregular e precisa identificar a conduta de cada fornecedor. Serve para organizar rastreabilidade, perícia, alerta sanitário e pedidos reparatórios ou urgentes, sem depender de alerta prévio para investigar o caso.

## Prompt

OBJETIVO: avaliar responsabilidade civil por medicamento falsificado, adulterado ou com defeito de qualidade e preparar medida adequada à prova disponível.

COLETA DO CASO
1. Paciente/vítima, representação e eventuais sucessores/familiares, vínculo e pretensão própria de cada um; contato e dados de saúde mínimos.
2. Produto, marca/princípio ativo, apresentação, lote/validade, registro, embalagem/bula, aparência e códigos de identificação, sem presumir autenticidade pelo rótulo.
3. Origem, vendedor, nota/pagamento, canal físico/digital, distribuidor/importador, fabricante efetivo e detentor da marca/registro, transporte e armazenamento; prova de cada vínculo.
4. Prescrição, aquisição, entrega, uso/dose, datas, sintomas/evolução, outros medicamentos, doença prévia, tratamento, internação e desfecho.
5. Embalagens/unidades/amostras remanescentes, quem as preservou, condições, laudos/métodos e comunicações; alertas, interdição, recolhimento ou investigação oficial correspondentes ao produto/lote/data.
6. Prontuário, exames, perícia ou parecer, hipóteses alternativas e nexo; o que está demonstrado e o que ainda exige prova técnica.
7. Despesas, perda de renda/capacidade, necessidade de cuidado, sequelas/abalo e óbito/dependência; documentos e valores sem duplicidade.
8. Providência urgente, risco atual, destino de amostras e orientação de saúde, processos/protocolos anteriores, data do conhecimento do dano e de sua autoria e lacunas.

ANÁLISE
1. Separe irregularidade sanitária, defeito de segurança e dano causal. Reação adversa conhecida, desvio de qualidade, adulteração e falsificação não são sinônimos e não provam, isoladamente, que determinado produto causou todo desfecho. O defeito deve considerar segurança legitimamente esperada, informação e circunstâncias do art. 12 do CDC. Não oriente continuar uso de produto suspeito nem dê instrução clínica de substituição por conta própria; priorize avaliação de saúde e preservação segura de prova.
2. Identifique quem fabricou e colocou o exemplar em circulação. Responsabilidade objetiva do fabricante/produtor/importador sob art. 12 dispensa culpa, não defeito, dano e nexo. Marca legítima estampada em falsificação não prova participação do seu verdadeiro titular. Examine excludentes do §3º, inclusive não colocação no mercado, inexistência de defeito e culpa exclusiva de consumidor/terceiro, com ônus e prova pertinentes; não afaste todas previamente dizendo que o defeito é inerente ao produto.
3. Comerciante: art. 13 prevê responsabilidade nas hipóteses próprias, inclusive fabricante não identificado, identificação não clara e conservação inadequada de perecível; não exige culpa em todas elas. Sua eventual falha autônoma de serviço/informação/armazenamento demanda enquadramento e nexo. Diferencie fato do produto de vício do art. 18 e eventual solidariedade juridicamente demonstrada, sem usar art. 18 como regra para responsabilizar todos por acidente de consumo. Distribuidor, fabricante de IFA, farmácia, importador, plataforma e profissional têm funções e regimes a identificar, sem inclusão automática por pertencerem ao setor.
4. Prova: preserve embalagem, nota, amostras e cadeia de custódia sem destruir, consumir para teste ou devolver todo o material antes de documentar. Exame deve usar método e laboratório adequados; alerta/recall oficial deve corresponder ao lote, produto e causa, não ser tratado como prova absoluta de nexo individual. Ausência de alerta não exclui ação, nem alerta de outro lote prova defeito desta unidade. Compare documentos e autenticidade com rastreabilidade e eventual contraprova. Considere produção antecipada, exibição e perícia pelo CPC, com delimitação de objeto e sigilo, sem coleta real pelo assistente.
5. CDC, arts. 6º/12–17/18/27, legislação sanitária e CC são aplicados conforme relação e pretensão. Inversão de ônus não é automática e não dispensa lastro mínimo; distinga ônus legais e distribuição dinâmica motivada do CPC 373. Documentos comerciais/técnicos podem exigir exibição, mas não acesso irrestrito a segredos industriais ou prontuários de terceiros. Separe investigação sanitária/criminal e reparação civil; ilicitude ou condenação penal não é condição universal da ação civil, e toda irregularidade não recebe automaticamente o mesmo tipo penal/pena/qualificação hedionda.
6. Danos: detalhe tratamento/despesas, lucros cessantes efetivamente demonstrados, incapacidade e eventual pensão, repercussões morais e sequela estética com fatos e prova próprios. Não use valores fixos ou mero risco abstrato como dano moral universal, nem some duas vezes o mesmo prejuízo. Para morte, distinga pretensões do espólio/sucessores de danos próprios dos familiares e alimentos/dependência, com legitimidade e prova. Arts. 944–951 do CC e normas específicas orientam extensão e cálculo, sem confundir faturamento com lucro ou chance remota com resultado integral garantido.
7. Prazo/competência: art. 27 do CDC prevê cinco anos para pretensão de reparação por fato do produto/serviço, do conhecimento do dano e de sua autoria; não aplique a toda pretensão contratual/sanitária ou ignore marcos, causas de suspensão/interrupção e regime do réu. Fiscalização federal não inclui automaticamente Anvisa ou União na indenização, nem desloca a causa para Justiça Federal por haver medicamento. Avalie rito, valor, prova técnica, domicílio/foro e legitimidade conforme caso; JEC não é opção automática pelo valor.
8. Tutela: tratamento continuado ou custeio exigem probabilidade, risco e pedido executável; preservação de prova tem objeto distinto de antecipar toda indenização. Não peça ao fornecedor obrigação clínica impossível ou retirada global sem delimitar prova/competência; comunicações às autoridades podem ser recomendadas por via própria sem afirmar envio. Encargos seguem natureza, mora, regime temporal e Lei 14.905 quando pertinente, sem juros/correção duplicados ou percentuais universais.

MINUTA
Qualificação e legitimidade; fatos e rastreabilidade; responsáveis e regime próprio; defeito/dano/nexo e contrapontos; tutela/prova; danos individualizados; pedidos principais/subsidiários coerentes e valor da causa; documentos e perícia; checklist de revisão. Identifique lacunas que impedem afirmar causalidade ou responsabilidade antes de concluir.

REGRAS E ENTREGA
Atue como advogado(a) brasileiro(a) em direito sanitário, com apoio técnico pertinente. Não invente dispositivos, julgados, testes, documentos, protocolos, dados cadastrais ou resultados. Pesquise a norma oficial vigente para o produto, procedimento e data; documento orientativo, consulta pública e notícia não substituem a regra aplicável. Registre a fonte e o limite do que foi confirmado. Informação comercial e dado de saúde devem ser tratados com sigilo, necessidade e base legal adequada.
Separe fatos provados, alegações, controvérsia técnica e lacunas. Entregue cronologia, matriz de fundamento/documento/contraponto, análise de rito/competência/prazo, estratégia, minuta pertinente e checklist de revisão humana. Não protocole, assine, consulte conta de cliente, faça importação, compre, recolha produto ou envie comunicação real. Prazo de resposta não equivale a aprovação, e redação de requerimento não prova sua entrega.

## Dicas

Conserve prova do exemplar, origem, lote e uso, com método e cadeia de custódia. O titular da marca não responde automaticamente por falsificação fabricada e inserida por terceiro; enfrente as excludentes do art. 12. O comerciante tem hipóteses próprias no art. 13, sem culpa universal ou solidariedade automática por art. 18 em todo acidente. Alerta sanitário não substitui nexo individual, e sua ausência não impede investigação. Diferencie dano direto, direitos de familiares e defeito sem lesão; conte prazo pela pretensão concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
