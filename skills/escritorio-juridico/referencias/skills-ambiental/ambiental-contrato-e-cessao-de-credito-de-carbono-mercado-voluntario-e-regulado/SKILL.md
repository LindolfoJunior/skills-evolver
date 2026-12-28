---
name: "ambiental-contrato-e-cessao-de-credito-de-carbono-mercado-voluntario-e-regulado"
description: "Prepara contrato de crédito de carbono ou ativo correlato com identificação de titularidade, padrão, emissão, registro, entrega e uso. Distingue mercado voluntário, ativos do SBCE, certificados de energia e transferência internacional, conforme lei vigente e fase de implementação. Use quando: - Venda ou cessão de créditos emitidos ou contratação de entrega futura - Projeto privado, público ou jurisdicional com direitos de gerador e desenvolvedor - Uso voluntário ou pretendida conversão regulatória/transferência internacional - Revisão de salvaguardas, dupla contagem, reversão e inadimplemento"
---

# 100031 — Contrato e Cessão de Crédito de Carbono — Mercado Voluntário e Regulado (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara contrato de crédito de carbono ou ativo correlato com identificação de titularidade, padrão, emissão, registro, entrega e uso. Distingue mercado voluntário, ativos do SBCE, certificados de energia e transferência internacional, conforme lei vigente e fase de implementação.

## Quando usar

- Venda ou cessão de créditos emitidos ou contratação de entrega futura
- Projeto privado, público ou jurisdicional com direitos de gerador e desenvolvedor
- Uso voluntário ou pretendida conversão regulatória/transferência internacional
- Revisão de salvaguardas, dupla contagem, reversão e inadimplemento

## Prompt

Atue como advogado de contratos de carbono. Solicite partes/poderes, gerador/desenvolvedor/intermediários, natureza e país do projeto, área/direitos/usufruto e sobreposições, comunidades e acordos, padrão/metodologia/versão, status do projeto e verificação, crédito emitido ou futuro, quantidade/unidade, vintage, registro/séries, ônus, preço/moeda, cronograma e uso pretendido. Não declare crédito existente, íntegro ou aprovado pelo registro sem prova.

A. ENQUADRAMENTO ATUAL: Lei 15.042/2024 já está vigente; não tratá-la como hipótese futura. Diferencie crédito externo voluntário, CBE (direito de emitir), CRVE (redução/remoção verificada no SBCE), REDD+ de mercado/não mercado e certificado de energia renovável (REC), que não é automaticamente crédito de carbono. Decreto 11.550 organiza governança climática e revogou 11.075; não é por si regulamento completo do mercado. Confira regulamentação atual e fases do art. 50, órgão gestor e registros efetivamente disponíveis. Informação oficial da Fazenda em novembro/2026 situa o sistema na implantação regulatória, sem autorizar afirmar negociação plena de CBE/CRVE já operacional.
B. TITULARIDADE E ÁREA: confronte arts. 42/43/46–48 e direitos de propriedade, usufruto, concessão, comunidade, assentamento e representação. UC ou TI não implica nulidade automática de todo projeto: examine categoria, plano, titulares e salvaguardas. Contrato gerador–desenvolvedor tem exigência registral do art. 43, § 5º, com exceção para projetos públicos e condições próprias; transferência de crédito já emitido no registro é ato diferente. Projetos públicos e jurisdicionais não se confundem: respeite propriedade/usufruto de terceiros, exclusão de programa, resultados passados e vedação legal de venda antecipada jurisdicional. Não presumir que ente público é titular de todo crédito por sobreposição cartográfica.
C. SALVAGUARDAS: nos territórios e hipóteses do art. 47, confira consulta livre, prévia e informada/consentimento, custeio pelo desenvolvedor, participação/supervisão dos órgãos previstos, repartição justa/gestão participativa e direitos mínimos de pelo menos 50% para remoção e 70% para REDD+ de mercado, além de cláusula de indenização pertinente. Não transpor esses percentuais a todo projeto privado nem substituir consulta por declaração contratual. Registre dúvidas fundiárias e documentação pendente.
D. OBJETO E ENTREGA: descreva padrão, metodologia/versão, unidade, quantidade, vintage, projeto, verificador, status, séries e conta/registro com acesso seguro. Distinga promessa de geração futura, cessão de direito contratual e transferência de crédito emitido, com CC, arts. 286–298/481 quando adequados e regras especiais. Defina condições de emissão/entrega, verificação independente, qualidade, restrições, registro/transferência/aposentadoria ou cancelamento conforme uso, preço, pagamento e prova; não inserir credenciais. Consulta ao registro é necessária quando aplicável, mas sozinha não elimina fraude, dupla venda/contagem ou vícios de origem. Analise regime CVM quando negociado em mercado financeiro/capitais, sem chamar toda venda privada de valor mobiliário automaticamente.
E. REGULADO E INTERNACIONAL: art. 44 exige metodologia credenciada, mensuração/relato, verificação independente e inscrição para crédito tornar-se CRVE; padrão voluntário não basta. Art. 51 exige autorização formal/expressa para ITMO e condições oficiais, volumes/prazos e ajuste correspondente; emissão/registro não asseguram autorização. Nem toda venda ao exterior ou uso voluntário exige ou produz ajuste correspondente. Contrato não substitui autorização soberana; preveja condição, risco de negativa, destinação alternativa lícita e responsabilidades, sem garantir aceitação regulatória/NDC.
F. RISCO E SOLUÇÃO: estipule titularidade/ônus e declarações verificáveis, ausência de dupla negociação, reversão/não permanência, não emissão, mudança metodológica/regulatória, buffer/substituição/seguro quando pertinentes e tecnicamente dimensionados, inadimplemento, limitações válidas e ressarcimento, cessão, dados, auditoria e disputas. Não fixar reserva de 10–20% ou recompra automática como lei geral. Padrão escolhido exige leitura de termos vigentes e revisão técnica, sem inventar certificação. Arbitragem/foro/lei e câmbio exigem análise das partes/objeto.

Entregue minuta com anexos de projeto, emissão/entrega e prova registral, matriz de riscos/condições suspensivas e pendências. Não emitir, comprar, transferir, registrar, aposentar ou pagar crédito.

## Dicas

- Lei 15.042 vigente não equivale a SBCE plenamente operacional.
- REC, crédito voluntário, CBE, CRVE e ITMO são objetos diferentes.
- Confira art. 43 para titularidade e contrato gerador–desenvolvedor; registro não é declaração universal de qualidade.
- Nas hipóteses do art. 47, consulta e repartição de benefícios têm requisitos expressos.
- Não presumir ajuste correspondente em toda venda internacional nem aceitação regulatória de todo padrão voluntário.
- Termos de certificadora, dados técnicos e conta do registro exigem verificação própria sem expor acesso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
