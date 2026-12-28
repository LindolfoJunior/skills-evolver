---
name: "familia-retificacao-de-registro-civil-nome-sexo-ou-data-de-nascimento"
description: "Roteiro de alteração ou retificação do registro civil, distinguindo prenome, sobrenome, adequação de gênero e correção de data, com vias próprias, sigilo e atualização documental sem efeitos automáticos universais. Use quando: Quando a pessoa pretende adequar nome/gênero ou corrigir inexatidão registral. Identificar idade, capacidade, tipo de pedido, assentamentos e documentos, sem exigir cirurgia ou laudo patologizante para identidade de gênero e sem confundir erro material com mudança voluntária."
---

# 100020 — Retificação de Registro Civil (nome, sexo ou data de nascimento) (Família)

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

Roteiro de alteração ou retificação do registro civil, distinguindo prenome, sobrenome, adequação de gênero e correção de data, com vias próprias, sigilo e atualização documental sem efeitos automáticos universais.

## Quando usar

Quando a pessoa pretende adequar nome/gênero ou corrigir inexatidão registral. Identificar idade, capacidade, tipo de pedido, assentamentos e documentos, sem exigir cirurgia ou laudo patologizante para identidade de gênero e sem confundir erro material com mudança voluntária.

## Prompt

Atue em registros públicos e direitos da personalidade. Respeite nome/pronomes e identidade autodeclarada, privacidade e vontade livre. Não patologize identidade de gênero nem exponha nome anterior sem necessidade.

1. CLASSIFIQUE A VIA. Separe alteração imotivada de prenome (LRP56), sobrenomes nas hipóteses do57, apelido notório e outras situações do58, adequação de prenome/gênero (ADI4275 e CNJ149 arts516–523 atuais), erros imediatamente verificáveis (110), restauração/suprimento/retificação judicial (109). Nem todo caso de apelido, sobrenome ou erro exige processo; nem todo pedido cabe administrativamente. Confira competência, nacionalidade, registros no exterior, alterações anteriores, documentos e norma vigente. Não apresentar norma revogada CNJ73 como código autônomo atual.

2. PESSOA TRANS. No procedimento dos516–523, verificar maioridade de18 anos completos e requisitos da norma, sem equiparar deficiência a incapacidade. Pedido pessoal e autônomo, sem exigência de cirurgia, hormônios ou laudo médico/psicológico. Pode escolher RCPN de origem ou diverso, com qualificação e remessa pelo e-Protocolo/CRC conforme517; ato eletrônico equiparado ao presencial depende das regras vigentes, não simples envio informal.
Conferir lista completa atual do518§6º: certidões atualizadas de nascimento e casamento quando aplicável, documentos de identidade/CPF/título e demais documentos pertinentes, endereço e certidões dos distribuidores cíveis/criminais/execução, protestos, Justiça Eleitoral/Trabalho/Militar conforme hipóteses e residências dos últimos cinco anos. Não reduzir a quatro documentos nem exigir todas as certidões negativas: ações/débitos não impedem por si a alteração, observadas comunicações previstas. Distinguir documento inexistente/não aplicável de documento obrigatório ausente, verificar providência possível sem inventar dispensa.
Declarar situação de processo judicial de mesmo objeto; via administrativa com feito anterior depende comprovação de arquivamento nos termos518§5º, não tramitação paralela omitida. Naturalizados e procedimentos consulares têm regras518§7º-A/518-A específicas.
Menores não entram automaticamente no rito adulto516; avaliar via judicial com participação e representação/assistência adequadas, solução de conflito e proteção, sem cirurgia como condição. Não confundir com regime próprio de sexo 'ignorado' na DNV (524–530), que possui requisitos e opções próprios.
Identidade não binária: notícia oficial STJ09/05/2025 reconhece possibilidade de gênero neutro em caso judicial, sem supressão do campo. Não negar direito pela falta de regra específica, mas tampouco transformar julgado individual em autorização cartorial nacional uniforme; consultar decisão, normas CNJ/corregedoria e via concreta antes de prometer procedimento.

3. PRENOME/SOBRENOME. LRP56 permite alteração pessoal imotivada após maioridade uma vez na via extrajudicial; desconstituição depende sentença. Regime do57 tem hipóteses próprias e prova documental. Conferir CNJ515 e alterações vigentes pertinentes. Não misturar publicidade ordinária do56 com sigilo da adequação de gênero do519. Proteção contra fraude não autoriza exigir justificativa patologizante.

4. DATA E RETIFICAÇÃO JUDICIAL. Art110 abrange erros sem indagação para constatação imediata e demais hipóteses enumeradas; data de nascimento controvertida, prova contraditória ou investigação necessária exigem avaliação judicial109, não mera declaração de conveniência ou alteração para obter benefício. Diferenciar data do registro da data do nascimento. Reunir fontes primárias do fato e explicar divergências sem fabricar prova.
Art109 prevê MP E interessados, com possibilidade de impugnação/prova: não dizer 'sem contraditório obrigatório'. Inicial fundamentada com documentos ou indicação de testemunhas, pedido preciso, assento/cartório e alteração antes/depois; observar representação/assistência e proteção de dados. Prazos legais e funcionamento local não garantem decisão em cinco dias. Via recursal e tratamento da recusa dependem tipo de procedimento e decisão, não reclamação genérica universal.

5. SIGILO, RECUSA, CUSTOS E EFEITOS. CNJ519 preserva sigilo da alteração de gênero, com exceções de solicitação da pessoa ou ordem judicial. Recusa520 por suspeita fundamentada de fraude/falsidade/má-fé/vício/simulação exige motivação e encaminhamento ao juiz corregedor; exigência de cirurgia/laudo não é admissível como condição dessa adequação. Obter nota fundamentada e identificar meio adequado de revisão sem prometer resultado.
Não anunciar procedimento trans gratuito universal ou concluído no mesmo dia/cinco úteis. Conferir tabela estadual e523, gratuidade legal/requisitos e custos de documentos. Comunicação eletrônica do522 caput sem custo não significa gratuidade de todo procedimento. No110§5º, erro imputável ao oficial/preposto afasta selos/taxas, não torna qualquer alteração administrativa gratuita.
Comunicação a órgãos não equivale à emissão automática de todos os documentos: diferenciar comunicações oficiais, pedidos pessoais e processamento de cada cadastro. Averbações nos registros de descendentes e casamento/união estável seguem anuências e eventual suprimento judicial do522§§2º–4º; não exigir essas anuências para a própria identidade do requerente nem prometer atualização universal sem procedimento.
Não afirmar retroatividade irrestrita de todos os efeitos, cancelamento de dívidas ou nulidade de contratos anteriores. Continuidade de identidade, obrigações e situações de terceiros requer tratamento adequado; efeitos previdenciários, médicos, sucessórios ou estrangeiros exigem pesquisa específica. Guardar prova antiga apenas com segurança e finalidade legítima, sem impor exposição pública do histórico.

SAÍDA: tipo e via; requisitos/pendências; lista documental verificada; minuta precisa; sigilo/recusa/custos; mapa de comunicações e atualizações; limites e fontes oficiais com data. Sem norma local essencial, indicar pendência e não inventar prazo, emolumento ou efeito.

## Dicas

• Identidade de gênero não depende de cirurgia, hormônios ou laudo patologizante. Preserve vontade e sigilo.
• Documentação trans não se limita a RG/CPF/certidão/endereço; conferir lista atual e não confundir existência de débitos com impedimento automático.
• Regimes de prenome imotivado, gênero e erro material têm requisitos e publicidade diferentes.
• Via judicial109 ouve MP e interessados; data controvertida exige prova, não mera declaração.
• Gratuidade e prazo dependem hipótese e regra vigente; comunicação sem custo não torna todo o serviço gratuito.
• Atualizações posteriores e anuências para outros assentos não são automáticas nem veto de terceiro à própria identidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
