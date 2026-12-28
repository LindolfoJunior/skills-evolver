# Learnings — lpbc_frontend-design
Nível: Júnior (4 regras promovidas) · Lições ativas: 15 · Última evolução: 2026-07-23

## Lições ativas

- id: L-019
  hits: 1
  last_seen: 2026-07-23
  regra: "Nunca atribuir variaveis de layout dentro de sections Blade para sobrescrever uma topbar quando a view usa helpers locais, porque a avaliacao das sections pode alterar o escopo de renderizacao; prefira um contrato explicito do layout ou ajuste DOM isolado no prototipo."

- id: L-016
  hits: 2
  last_seen: 2026-07-23
  regra: "Sempre validar no breakpoint móvel real os controles que dependem de JavaScript e oferecer fallback nativo para menu e perfil, porque um bundle em cache ou indisponível deixa a navegação totalmente inoperante."

- id: L-001
  hits: 2
  last_seen: 2026-07-22
  regra: "Sempre validar telas de login desktop em uma viewport baixa real (ex.: 1900x900 com ~889px uteis) antes de finalizar, porque cards e heroes grandes podem cortar conteudo critico."

- id: L-004
  hits: 2
  last_seen: 2026-07-06
  regra: "Sempre usar estado de grupo unico em accordions de menu interno quando a navegacao representa a pagina ativa, porque multiplos grupos abertos criam ruido e escondem o contexto operacional."

- id: L-005
  hits: 1
  last_seen: 2026-07-06
  regra: "Sempre inicializar accordions de sidebar com estado de expansao vazio e renderizar filhos apenas quando abertos, porque CSS com display pode anular hidden e mostrar submenus."

- id: L-006
  hits: 1
  last_seen: 2026-07-06
  regra: "Sempre fazer clique em item pai de sidebar recolhida expandir a sidebar e abrir o grupo clicado, porque alternar apenas o accordion mantem os filhos invisiveis no modo icon-only."

- id: L-007
  hits: 1
  last_seen: 2026-07-08
  regra: "Sempre validar scripts geradores de assets com uma execucao completa antes de considerar a troca finalizada, porque erro parcial pode deixar o conjunto de imagens incompleto."

- id: L-008
  hits: 1
  last_seen: 2026-07-08
  regra: "Nunca substituir fotos institucionais por ilustracoes quando o pedido for imagem de segmento real; usar fotografias reais com pessoas trabalhando, porque arte gerada pode parecer infantil e quebrar a credibilidade."

- id: L-009
  hits: 1
  last_seen: 2026-07-08
  regra: "Nunca usar imagens proprietarias enviadas como referencia no asset final; tratar como briefing visual e gerar/adquirir substitutos originais, porque o site precisa de uso seguro em producao."

- id: L-010
  hits: 1
  last_seen: 2026-07-21
  regra: "Sempre fazer templates PDF consumirem os mesmos tokens globais de cor e tipografia das telas, porque documentos e sistema precisam preservar uma unica identidade visual."

- id: L-011
  hits: 1
  last_seen: 2026-07-21
  regra: "Sempre priorizar o manual oficial da marca sobre mockups e cores amostradas quando referencias visuais divergirem, porque somente o manual define os tokens normativos."

- id: L-012
  hits: 1
  last_seen: 2026-07-21
  regra: "Sempre separar master, estrutura de pagina e stylesheet quando uma jornada de autenticacao atende multiplos perfis, porque cada tela deve variar apenas conteudo, imagem e endpoints sem duplicar layout ou CSS."

- id: L-013
  hits: 1
  last_seen: 2026-07-21
  regra: "Sempre inspecionar e seguir o diretorio de assets adotado pelo projeto Laravel antes de criar CSS ou JavaScript, porque a convencao local pode usar storage/app/public em vez de public diretamente."

- id: L-014
  hits: 1
  last_seen: 2026-07-22
  regra: "Sempre centralizar verticalmente o conjunto completo de acesso em paineis altos de login, mantendo compactacao por altura, porque alinhar o formulario ao topo desequilibra o card em desktops."

- id: L-015
  hits: 1
  last_seen: 2026-07-22
  regra: "Sempre manter o hero de autenticacao livre de textos e ornamentos no template quando a comunicacao puder vir no asset, porque a equipe consegue trocar a imagem sem depender de alteracao de codigo."

## Regras aprendidas (promovidas)

- id: L-003
  hits: 3
  promoted_at: 2026-07-23
  regra: "Sempre manter exemplos de redesign em validacao integralmente no namespace isolado indicado, incluindo views, estilos e assets, sem modificar telas, rotas ou arquivos do projeto principal antes da autorizacao de implantacao."

- id: L-018
  hits: 3
  promoted_at: 2026-07-23
  regra: "Sempre calcular a reserva horizontal da topbar a partir da largura total e do deslocamento externo de controles da sidebar, porque considerar apenas o botão ainda deixa o título visualmente apertado."

- id: L-017
  hits: 7
  promoted_at: 2026-07-23
  regra: "Sempre revisar contraste, logos, labels e badges no tema escuro usando tokens semanticos de texto (ink/on-brand), nunca presumindo que um token visual como white continua branco, e validar variantes como arquivos publicos reais."

- id: L-002
  hits: 3
  promoted_at: 2026-07-06
  regra: "Sempre esconder submenus e labels no breakpoint icon-only de sidebars recolhidas, porque accordions abertos podem vazar largura e cortar a area de trabalho mobile."

## Arquivo
