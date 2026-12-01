# Sankofa 360 — Plano de execução

**Fase:** 0 — Pesquisa e planejamento  
**Versão do escopo:** 2.0  
**Data:** 26/11/2026  
**Status:** aprovado — Fase 1 em execução  
**Responsável:** desenvolvimento individual

---

## Adenda — diretriz desktop first (26/11/2026)

O escopo foi ajustado após a aprovação inicial: o Sankofa 360 é uma **experiência web para computadores e notebooks**, incluindo projetores escolares. Não haverá aplicativo mobile, PWA, interface específica para smartphones nem otimizações para telas pequenas.

**Resoluções de referência:** 1366×768 e 1920×1080. O layout se adapta a monitores diferentes, mas não há uma experiência mobile dedicada.

Onde este documento ainda mencionar menu mobile, breakpoints de celular ou testes em 360 px, vale a diretriz acima. As seções 11 e 13 foram atualizadas; a moldura mobile dos wireframes está arquivada.

---

## 1. Diagnóstico do repositório e do ambiente

### 1.1 Situação encontrada

| Item | Situação | Implicação |
|---|---|---|
| Pasta do projeto | `D:\dowloads\Sankofa 360` existe e está vazia | Não há código, conteúdo ou repositório anterior a preservar. Começo do zero. |
| Git | Não instalado | Não é obrigatório para o MVP. O projeto pode ser versionado por cópia de pasta ou, se desejado, instalar Git depois. |
| Python | 3.13.17 disponível como `python`; 3.15.0 disponível como `py` | A pilha Python 3.13 é viável. O projeto usará `python` (3.13) para evitar diferenças. |
| pip | 26.2.2 | Instalação de dependências funciona. |
| FastAPI, Uvicorn, Jinja2 | Não instalados | Serão instalados apenas se a arquitetura com backend for aprovada. |
| Node.js | Não instalado | Não será necessário: o frontend é HTML, CSS e JavaScript puro. |
| Docker, PostgreSQL, Redis | Não instalados | Não serão usados. |
| Internet | Disponível para instalação e pesquisa | O produto final não dependerá de serviços externos em execução. |
| Espaço em disco | ~496 GB livres | Suficiente. |
| Sistema | Windows 11 | Todos os comandos e instruções serão pensados para Windows 11. |

### 1.2 Restrições técnicas confirmadas

- Execução local, sem dependência de APIs externas ou serviços pagos.
- Sem inteligência artificial no produto.
- Sem React, TypeScript, Docker, PostgreSQL ou Redis.
- Sem atividades, quizzes, pontuação, rankings, gamificação ou acompanhamento de aprendizagem.
- Sem coleta de dados pessoais, contas ou perfis.
- Conteúdo em português brasileiro.
- Prazo de três semanas, com 2–3 horas diárias.
- Prioridade absoluta: impacto educativo e qualidade do conteúdo.

### 1.3 Conclusão do diagnóstico

O ambiente é suficiente para o projeto. Não há repositório existente nem restrição que impeça a execução local. A principal restrição não é técnica: é de **tempo e curadoria de conteúdo**. O plano, portanto, protege o tempo de pesquisa e escrita, evitando complexidade de infraestrutura que não acrescente valor pedagógico.

---

## 2. Requisitos consolidados

### 2.1 O que o Sankofa 360 é

Uma **experiência digital expositiva, educativa, visual e narrativa** sobre ancestralidade, história e cultura afro-brasileira, identidade, resistência e combate ao racismo.

O objetivo é **promover conscientização**. A tecnologia é instrumento; o conteúdo é o centro.

### 2.2 Funcionalidades incluídas

1. Página inicial de apresentação.
2. Página sobre o símbolo Sankofa, sua origem Akan e seus significados.
3. Seis jornadas educativas:
   - Raízes e ancestralidade.
   - Memória, escravização e resistência.
   - Abolição e luta por direitos.
   - Cultura, identidade e contribuições.
   - Racismo e sociedade contemporânea.
   - Reflexão e transformação.
4. Conteúdos organizados por módulos e seções.
5. Linha do tempo histórica navegável e filtrável.
6. Apresentação de personalidades negras e suas contribuições.
7. Conteúdos multimídia contextualizados (imagens, mapas, gráficos e, se houver material adequado, áudio/vídeo local).
8. Galeria de imagens históricas e culturais, quando pertinente e licenciada.
9. Biblioteca de referências e fontes.
10. Navegação entre conteúdos e jornadas.
11. Encerramento educativo que conecta passado, presente e futuro.
12. Glossário curto de termos (opcional, se o tempo permitir), com definições e fontes.

### 2.3 Interatividade permitida

- Navegação entre jornadas.
- Linha do tempo navegável e filtros por período/tema.
- Conteúdos expansíveis (seções, contextos, fontes).
- Galerias de imagens.
- Filtros de personalidades por área e período.
- Animações discretas e transições suaves.
- Elementos visuais interativos que ajudem a compreender o conteúdo (por exemplo, camadas do racismo, mapa conceitual, comparação de períodos).

Toda interatividade deve ter finalidade pedagógica e funcionar com teclado.

### 2.4 Funcionalidades expressamente excluídas

- Quizzes, questionários, mito ou fato, exercícios, perguntas e respostas.
- Atividades avaliativas, pontuação, rankings, conquistas, gamificação.
- Registro de desempenho, acompanhamento de aprendizagem, progresso do visitante.
- Formulários de respostas, sistemas de contas, perfis de usuário.
- Qualquer funcionalidade semelhante com outro nome.
- Backend, banco de dados ou API sem finalidade concreta.
- Inteligência artificial.
- Serviços pagos, APIs externas como dependência de execução, Docker, PostgreSQL, Redis, React, TypeScript.

### 2.5 Requisitos não funcionais

- Interface desktop first, otimizada para computadores, notebooks e projetores; sem interface específica para smartphones.
- Compatibilidade com Windows 11.
- Português brasileiro.
- Acessibilidade e legibilidade.
- Navegação intuitiva.
- Código organizado e legível.
- Carregamento adequado dos conteúdos.
- Funcionamento local e offline após a instalação.
- Fontes e créditos identificados.
- Proteção contra conteúdo fictício ou não verificado.
- Nenhuma funcionalidade anunciada sem implementação real.

---

## 3. Arquitetura: avaliação e decisão pendente

### 3.1 O produto precisa de backend e banco de dados?

**Não há, no escopo aprovado, necessidade funcional de backend.** O Sankofa 360:

- não recebe dados de visitantes;
- não tem contas, login ou perfis;
- não tem atividades, respostas ou pontuação;
- não tem conteúdo gerado pelo usuário;
- não tem transações;
- não precisa de consultas em tempo real;
- tem conteúdo curado, finito e conhecido antes da publicação.

O conteúdo é uma **exposição**: pode ser organizado em arquivos estruturados, validado por um script e publicado como site estático. Isso reduz pontos de falha, dispensa instalação de servidor no dia da apresentação e deixa mais tempo para a pesquisa e a escrita.

Ao mesmo tempo, o modelo de dados proposto (módulos, conteúdos, fontes, associações, linha do tempo, pessoas) é útil como **estrutura de organização e validação**, mesmo sem um banco relacional em execução. Ele garante que todo conteúdo tenha fonte, que não existam referências órfãs e que a linha do tempo esteja ordenada.

### 3.2 Opção A — Site estático com conteúdo estruturado (recomendada)

**Stack:**

- HTML5, CSS3 e JavaScript puro no frontend.
- Conteúdo em JSON estruturado, versionável e legível.
- Python 3.13 + Jinja2 apenas na **etapa de build/validação**.
- Saída: pasta `dist/` com HTML, CSS, JS e imagens locais.
- Execução: abrir `dist/index.html` ou usar `run.bat` para iniciar um servidor local simples.

**Por que recomendar:**

- **Confiabilidade:** não depende de venv, servidor ou banco no momento da apresentação.
- **Foco no conteúdo:** o esforço vai para pesquisa, redação e revisão.
- **Offline:** funciona sem internet após o build.
- **Auditoria:** o conteúdo e as fontes ficam em arquivos legíveis; é fácil revisar.
- **Acessibilidade:** HTML renderizado no build, com links profundos e funcionamento sem JavaScript para o conteúdo principal.
- **Manutenção:** alterações são feitas no JSON e o site é reconstruído.
- **Custo:** zero dependências pagas.

**O que se perde:**

- Não há consultas dinâmicas em banco. Para este escopo, não são necessárias.
- Filtros e interações são feitos em JavaScript sobre dados já carregados. Para o volume previsto (dezenas de eventos e pessoas), isso é adequado.
- Não há API pública. Não é um requisito do produto.

**Justificativa técnica:** a arquitetura estática é suficiente porque o produto é expositivo, o conteúdo é fixo e não há dados de usuário. Introduzir FastAPI e SQLite apenas para “cumprir stack” contrariaria a diretriz de simplicidade e aumentaria o risco de falha na demonstração escolar.

### 3.3 Opção B — FastAPI + SQLite com páginas renderizadas no servidor

**Stack:**

- FastAPI + Jinja2 + Uvicorn.
- SQLite via `sqlite3` da biblioteca padrão (sem ORM, para evitar dependência desnecessária).
- Banco de conteúdo com as entidades do projeto.
- Rotas de páginas renderizadas no servidor; API somente se houver necessidade concreta.
- `run.bat` cria o ambiente virtual, instala dependências, inicializa o banco e inicia o servidor.

**Por que poderia ser escolhida:**

- Demonstra a stack completa prevista no briefing original.
- O banco impõe integridade referencial entre conteúdos, fontes e pessoas.
- Permite consultas e filtros no servidor.
- Pode ser útil se a avaliação escolar exigir backend e banco de dados.

**Custos:**

- Mais código e mais pontos de falha.
- Necessidade de ambiente virtual e instalação de dependências.
- Inicialização do banco e seed reproduzível.
- Maior tempo de desenvolvimento, retirado da pesquisa de conteúdo.
- No dia da apresentação, o servidor precisa iniciar corretamente.

### 3.4 Opção C — Híbrido (não recomendada)

FastAPI + SQLite para autoria/API e exportação estática para a apresentação. Tecnicamente possível, mas cria dois modos de funcionamento, duas formas de testar e mais complexidade. Não se justifica para o prazo e o escopo.

### 3.5 Comparação

| Critério | A — Estático | B — FastAPI + SQLite | C — Híbrido |
|---|---|---|---|
| Simplicidade | Alta | Média | Baixa |
| Confiabilidade na apresentação | Alta | Média | Média |
| Foco no conteúdo | Alto | Médio | Médio |
| Demonstração de backend/banco | Não | Sim | Sim |
| Integridade referencial | Validação no build | Banco relacional | Banco + build |
| Tempo de implementação | Menor | Maior | Muito maior |
| Dependências em execução | Nenhuma | Python + venv + servidor | Python + venv + build |
| Funciona offline | Sim | Sim | Sim |
| Adequação ao escopo expositivo | Alta | Média | Média |

### 3.6 Recomendação

**Adotar a Opção A**, salvo se houver uma exigência externa (por exemplo, rubrica escolar) de demonstrar backend e banco de dados. Nesse caso, adotar a Opção B, mantendo o escopo funcional idêntico e usando o banco apenas como organizador de conteúdo.

A decisão será registrada em `docs/DECISOES.md` após a aprovação.

---

## 4. Estrutura de diretórios proposta

### 4.1 Opção A — estática

```text
Sankofa 360/
├─ README.md                     # visão geral, como executar, estrutura
├─ requirements.txt              # Jinja2 (build) e dependências de desenvolvimento
├─ run.bat                       # servidor local simples para Windows 11
├─ .gitignore                    # se Git for usado
├─ data/                         # fonte de verdade do conteúdo
│  ├─ site.json                  # metadados, navegação, textos institucionais
│  ├─ modules.json               # as seis jornadas
│  ├─ content_items.json         # seções de conteúdo
│  ├─ sources.json               # referências e fontes
│  ├─ timeline_events.json       # eventos históricos
│  ├─ people.json                # personalidades
│  ├─ media.json                 # imagens, créditos e licenças
│  └─ glossary.json              # glossário (opcional)
├─ src/
│  ├─ templates/                 # Jinja2: base, home, jornada, linha do tempo, etc.
│  ├─ static/
│  │  ├─ css/                    # tokens, base, layout, componentes, páginas
│  │  ├─ js/                     # navegação, filtros, linha do tempo, galeria
│  │  ├─ img/                    # SVGs originais e imagens licenciadas
│  │  └─ fonts/                  # fontes OFL auto-hospedadas (se aprovadas)
│  └─ build.py                   # valida e renderiza o site em dist/
├─ dist/                         # site gerado (não editar à mão)
├─ docs/
│  ├─ PLANO-FASE-0.md            # este documento
│  ├─ FONTES.md                  # catálogo de fontes
│  ├─ PESQUISA.md                # tabela afirmação → fonte → status
│  ├─ CREDITOS-IMAGENS.md        # licenças e créditos
│  ├─ TESTES.md                  # testes executados e resultados
│  ├─ DECISOES.md                # decisões técnicas e justificativas
│  ├─ APRESENTACAO.md            # roteiro de demonstração escolar
│  └─ wireframes.html            # wireframes navegáveis
├─ scripts/
│  ├─ validate.py                # validação de dados, links e acessibilidade básica
│  └─ check_links.py             # verificação de links internos e externos
└─ tests/
   └─ test_data.py               # testes de integridade (pytest opcional)
```

### 4.2 Opção B — FastAPI + SQLite

```text
Sankofa 360/
├─ app/
│  ├─ main.py                    # aplicação FastAPI
│  ├─ db.py                      # conexão SQLite e repositórios
│  ├─ schema.sql                 # DDL e índices
│  ├─ seed.py                    # carga inicial a partir de data/*.json
│  ├─ routes/
│  │  ├─ pages.py                # rotas HTML
│  │  └─ api.py                  # somente se houver finalidade concreta
│  ├─ templates/                 # Jinja2
│  └─ static/                    # CSS, JS, imagens, fontes
├─ data/                         # conteúdo-fonte
├─ instance/                     # banco gerado (fora do versionamento)
├─ scripts/                      # init, validate, backup
├─ tests/                        # pytest + httpx
├─ requirements.txt              # fastapi, uvicorn, jinja2
├─ run.bat                       # venv + install + init + uvicorn
└─ docs/
```

> A estrutura final será ajustada após a escolha da arquitetura. A Opção A é a base do restante deste plano.

---

## 5. Modelo de dados

### 5.1 Princípios

- O conteúdo é a fonte de verdade; o layout é derivado dele.
- Toda afirmação factual deve apontar para pelo menos uma fonte.
- Toda imagem deve ter crédito, licença e texto alternativo.
- Não há tabelas para atividades, perguntas, respostas, pontuação, desempenho, progresso ou conquistas.
- Não há dados pessoais de visitantes.
- Slugs são únicos e estáveis; IDs internos são únicos.
- A ordem de exibição é explícita.
- Datas aproximadas são representadas como aproximadas, sem falsa precisão.

### 5.2 Entidades

#### `modules` — as seis jornadas

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único, ex.: `m1` |
| `slug` | string | Único, URL-safe, ex.: `raizes` |
| `number` | integer | 1–6 |
| `title` | string | Obrigatório |
| `subtitle` | string | Obrigatório |
| `guiding_question` | string | Pergunta que orienta a jornada |
| `summary` | string | 1–2 frases para cards e metadados |
| `description` | blocks | Texto de abertura |
| `accent` | string | Cor de destaque dentro da paleta |
| `source_refs` | array | Fontes da abertura |
| `display_order` | integer | Único |

#### `content_items` — seções de cada jornada

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único, ex.: `c1-1` |
| `module_id` | string | FK para `modules.id` |
| `slug` | string | Único dentro do módulo |
| `title` | string | Obrigatório |
| `subtitle` | string | Opcional |
| `content_type` | enum | `intro`, `section`, `context`, `gallery`, `quote`, `closing` |
| `body` | blocks | Conteúdo estruturado |
| `source_refs` | array | Pelo menos uma fonte |
| `media_refs` | array | Opcional |
| `display_order` | integer | Único dentro do módulo |

#### `sources` — referências e fontes

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único, ex.: `src-ibge-censo-2022` |
| `title` | string | Obrigatório |
| `institution` | string | Obrigatório |
| `author` | string | Opcional; usar “Não identificado” quando necessário |
| `url` | string | URL válida ou `null` para documentos físicos |
| `publication_date` | string | ISO ou ano; opcional |
| `access_date` | string | ISO; obrigatório para fontes online |
| `source_type` | enum | `legislacao`, `dados`, `academica`, `museu`, `arquivo`, `educacao`, `cultura`, `imagem` |
| `notes` | string | O que a fonte fundamenta e eventuais ressalvas |

#### `content_sources` — associação entre conteúdos e fontes

No JSON, a associação é feita por `source_refs` dentro de cada conteúdo, com:

```json
{ "source_id": "src-ibge-censo-2022", "locator": "Seção X", "note": "Dado citado no parágrafo 2" }
```

O script de build valida se todos os `source_id` existem e se todo conteúdo tem pelo menos uma referência. Se SQLite for adotado, a associação vira uma tabela `content_sources (content_id, source_id, locator, note)` com chave composta e FKs.

#### `timeline_events` — acontecimentos históricos

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único |
| `title` | string | Obrigatório |
| `description` | string | Texto curto |
| `historical_context` | blocks | Contexto expandido |
| `date_display` | string | Ex.: “século XVII”, “20/11/1695” |
| `date_iso` | string | Opcional; apenas quando a data é precisa |
| `sort_year` | integer | Para ordenação; negativo para a.C. |
| `date_precision` | enum | `day`, `year`, `decade`, `century`, `period` |
| `period` | enum | `africa`, `colonial`, `imperio`, `republica`, `contemporaneo` |
| `themes` | array | Ex.: `resistencia`, `direitos`, `cultura` |
| `module_id` | string | Opcional; liga o evento a uma jornada |
| `source_refs` | array | Pelo menos uma fonte |
| `media_refs` | array | Opcional |
| `display_order` | integer | Único |

#### `people` — personalidades

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único |
| `slug` | string | Único, URL-safe |
| `name` | string | Obrigatório |
| `birth_year` | integer | Opcional |
| `death_year` | integer | Opcional |
| `period_display` | string | Ex.: “século XVII”, “1930–2022” |
| `areas` | array | `literatura`, `musica`, `ciencia`, `politica`, `artes`, `esporte`, `religiao`, `educacao`, `ativismo` |
| `bio_short` | string | 1–2 frases para o card |
| `biography` | blocks | Biografia contextualizada |
| `contributions` | blocks | Contribuições e legado |
| `historical_context` | blocks | Contexto histórico |
| `image_id` | string | Opcional; FK para `media.id` |
| `source_refs` | array | Pelo menos uma fonte |
| `display_order` | integer | Único |

#### `media` — imagens e créditos

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único |
| `file` | string | Caminho local em `src/static/img/` |
| `alt` | string | Obrigatório; descritivo, não decorativo |
| `caption` | string | Obrigatório; contextualiza a imagem |
| `author` | string | Obrigatório ou “Não identificado” |
| `institution` | string | Acervo/instituição |
| `license` | string | Obrigatório |
| `license_url` | string | Obrigatório quando aplicável |
| `source_url` | string | Obrigatório |
| `access_date` | string | ISO |
| `width` / `height` | integer | Para evitar layout shift |
| `type` | enum | `foto`, `ilustracao`, `padrao`, `grafico`, `mapa` |
| `sensitivity_note` | string | Cuidados de contexto, quando aplicável |

#### `glossary` — glossário (opcional)

| Campo | Tipo | Regra |
|---|---|---|
| `id` | string | Único |
| `term` | string | Obrigatório |
| `slug` | string | Único |
| `definition` | blocks | Definição acessível |
| `source_refs` | array | Pelo menos uma fonte |

### 5.3 Integridade e validação

O script `scripts/validate.py` verificará:

- JSON válido e codificado em UTF-8.
- IDs e slugs únicos.
- FKs existentes (`module_id`, `source_id`, `media_id`, `image_id`).
- Todo `content_item`, `timeline_event` e `person` tem pelo menos uma fonte.
- Toda `source` tem instituição e, se online, URL e data de acesso.
- Toda `media` tem alt, caption, crédito, licença e URL de origem.
- `display_order` único dentro do escopo.
- Datas coerentes (`sort_year` compatível com `date_display`).
- Nenhum bloco vazio.
- Nenhum texto de placeholder (`TODO`, `lorem`, `inserir`, `exemplo`).
- Nenhuma referência a arquivo de imagem inexistente.
- Nenhum link interno quebrado no `dist/`.
- Nenhum recurso externo obrigatório no `dist/` (fontes, imagens, scripts).

### 5.4 Se SQLite for adotado (Opção B)

O schema terá as tabelas `modules`, `content_items`, `sources`, `content_sources`, `timeline_events`, `people`, `media` e as associações `content_media`, `person_media`, `timeline_media`. Regras:

- `PRAGMA foreign_keys = ON`.
- Chaves primárias e estrangeiras explícitas.
- `UNIQUE` em slugs e em `(parent_id, display_order)`.
- `CHECK` para enums e para `sort_year`.
- Seed idempotente a partir de `data/*.json`.
- Nenhuma tabela de atividades, perguntas, respostas, pontuação, progresso ou usuários.

---

## 6. Mapa de navegação

### 6.1 Estrutura de páginas

```text
/ (Início)
├─ /sankofa.html                  O símbolo Sankofa
├─ /jornadas/                     Visão geral das seis jornadas
│  ├─ /jornadas/raizes.html
│  ├─ /jornadas/memoria.html
│  ├─ /jornadas/abolicao.html
│  ├─ /jornadas/cultura.html
│  ├─ /jornadas/racismo.html
│  └─ /jornadas/reflexao.html
├─ /linha-do-tempo.html           Linha do tempo navegável
├─ /personalidades/               Galeria de personalidades
│  └─ /personalidades/{slug}.html
├─ /referencias.html              Biblioteca de fontes
├─ /glossario.html                Glossário (opcional)
├─ /sobre.html                    Sobre o projeto, método e acessibilidade
└─ /creditos.html                 Créditos de imagens, fontes e tecnologias
```

### 6.2 Navegação principal

- **Início**
- **Sankofa**
- **Jornadas** (submenu com as seis)
- **Linha do tempo**
- **Personalidades**
- **Referências**
- **Sobre**

Em janelas estreitas, a navegação quebra em duas linhas sem esconder itens. Não há menu hambúrguer: a interface mobile está fora de escopo.

### 6.3 Navegação interna das jornadas

- Índice de capítulos sticky na lateral; em janelas estreitas, vira bloco recolhível acima do texto.
- “Anterior” e “Próxima jornada” no final.
- Links para eventos da linha do tempo e personalidades relacionadas.
- Bloco “Fontes desta jornada” ao final.

### 6.4 Linha do tempo

- Filtros por período e tema.
- Eventos em ordem cronológica, com ano, título, resumo e contexto expansível.
- Deep link por evento (`#evento-1695`).
- Botão “limpar filtros”.
- Contagem de resultados anunciada para leitores de tela (`aria-live="polite"`).
- Nenhum evento é ocultado permanentemente; filtros apenas refinam a visualização.

### 6.5 Personalidades

- Filtros por área e período.
- Cards com nome, datas, áreas e uma frase de contribuição.
- Página individual com biografia, contribuições, contexto, fontes e relações com jornadas/timeline.
- Sem favoritos, sem progresso, sem ranking.

### 6.6 Referências

- Agrupadas por tipo: legislação, dados, história e museus, educação, cultura e patrimônio, imagens.
- Filtro por instituição e busca textual simples.
- Cada item: autor/instituição, título, ano, URL, data de acesso e “o que fundamenta”.
- Nota metodológica sobre escolha e verificação das fontes.
- Link para a página de créditos de imagens.

---

## 7. Mapa editorial das seis jornadas

### 7.1 Princípios editoriais

1. **Protagonismo:** a população negra é sujeito da história, não apenas objeto de sofrimento.
2. **Profundidade:** cada jornada tem contexto, evidências, tensões e conexões com o presente.
3. **Precisão:** toda afirmação factual tem fonte; datas e números são verificados.
4. **Respeito:** linguagem cuidadosa, sem estereótipos, exotização ou sensacionalismo.
5. **Conexão:** passado, presente e futuro estão articulados.
6. **Legibilidade:** textos curtos, subtítulos claros, glossário e recursos visuais.
7. **Autoria:** fontes e créditos visíveis; interpretações atribuídas.

### 7.2 Estrutura padrão de cada jornada

- Abertura com pergunta orientadora e resumo.
- 5 a 7 seções de conteúdo (150–250 palavras cada).
- 1 a 2 blocos de contexto ou “Para entender melhor”.
- 2 a 4 imagens/mapas/gráficos licenciados (ou pranchas tipográficas).
- 3 a 5 personalidades ou contribuições relacionadas.
- 4 a 8 fontes.
- Links para eventos da linha do tempo.
- Encerramento com síntese e gancho para a próxima jornada.

**Meta de extensão:** 1.200–1.600 palavras por jornada; ~8.000–10.000 palavras no total, incluindo linha do tempo, personalidades e páginas institucionais.

### 7.3 Jornada 1 — Raízes e ancestralidade

**Pergunta orientadora:** O que a história africana nos ensina sobre conhecimento, organização e criação antes da colonização europeia?

**Seções previstas:**

1. **África não é um país** — diversidade de povos, línguas, territórios e ecossistemas; crítica a generalizações.
2. **Cidades, reinos e comércio** — Aksum, Mali, Grande Zimbábue, Benim, Kongo; arquitetura, metalurgia, agricultura, comércio transaariano e no Oceano Índico.
3. **Conhecimento e oralidade** — tradições orais, griôs, centros de saber, manuscritos, matemática, astronomia e medicina; cuidado para não romantizar nem simplificar.
4. **Arte, símbolos e espiritualidade** — Adinkra, tecidos, escultura, música e ritual; contexto e significado, não decoração.
5. **África no Brasil** — diáspora, línguas, técnicas, cultivos, religiosidades e formas de organização; como essas heranças se transformaram em solo brasileiro.
6. **O que permanece** — memória, ancestralidade e invenção cultural no presente.

**Personalidades/contribuições:** figuras e centros de saber a definir com fontes; evitar nomes sem documentação. Possíveis eixos: Mansa Musa (Mali), rei Ezana (Aksum), artesãos e escribas de Timbuktu. Todos com verificação prévia.

**Interatividade:** mosaico de regiões/objetos com textos expansíveis; linha do tempo filtrada para “África”.

**Cuidados:** não apresentar a África como bloco homogêneo; não usar “tribo” de forma genérica; não reduzir a história africana à escravização.

### 7.4 Jornada 2 — Memória, escravização e resistência

**Pergunta orientadora:** Como o tráfico transatlântico e a escravização foram enfrentados por pessoas que criaram formas de vida, cultura e liberdade?

**Seções previstas:**

1. **A travessia** — o sistema do tráfico transatlântico, rotas, volumes e a centralidade do Brasil; uso de dados do SlaveVoyages com ano e recorte.
2. **Vida sob escravização** — trabalho, família, comunidade, cultura material, resistência cotidiana; evitar generalizações e sensacionalismo.
3. **Quilombos** — Palmares e outros quilombos; organização social, economia, defesa, diversidade regional; quilombos como fenômeno histórico e comunidades contemporâneas.
4. **Revoltas e resistência** — Revolta dos Malês, insurreições, fugas, irmandades, capoeira, religiosidade; a resistência não foi passiva.
5. **Memória e patrimônio** — 20 de novembro, Serra da Barriga, museus, arquivos e a luta contra o esquecimento.
6. **O que a memória exige** — o presente das comunidades quilombolas e a diferença entre memória e nostalgia.

**Personalidades/contribuições:** Zumbi, Ganga Zumba, Dandara, Tereza de Benguela, Luiza Mahin, João Cândido (a depender de fontes e recorte). Figuras com documentação limitada terão nota historiográfica.

**Interatividade:** mapa conceitual “formas de resistência” com expansão; linha do tempo filtrada para “escravização” e “resistência”.

**Cuidados:** não exibir imagens de violência sem contexto; não tratar pessoas escravizadas como passivas; não usar “escravo” como identidade.

### 7.5 Jornada 3 — Abolição e luta por direitos

**Pergunta orientadora:** O que mudou com a abolição e o que permaneceu na luta por cidadania?

**Seções previstas:**

1. **Uma abolição gradual e conflituosa** — leis de 1850, 1871, 1885 e 1888; pressão social, movimento abolicionista e protagonismo negro.
2. **Liberdade sem reparação** — ausência de terra, educação e trabalho protegido; políticas de imigração e branqueamento; racismo após 1888.
3. **Imprensa negra e organizações** — Frente Negra Brasileira, Teatro Experimental do Negro, Movimento Negro Unificado e outras organizações.
4. **Direitos conquistados** — Constituição de 1988, art. 68 do ADCT, Lei 7.716/1989, Lei 10.639/2003, Lei 11.645/2008, Estatuto da Igualdade Racial, cotas, Lei 14.532/2023.
5. **20 de novembro** — memória, feriado nacional e disputa de narrativas.
6. **O que falta** — igualdade formal e igualdade real; ganchos para a jornada 5.

**Personalidades/contribuições:** Luiz Gama, André Rebouças, José do Patrocínio, Abdias do Nascimento, Lélia Gonzalez, Sueli Carneiro, Milton Santos (conforme recorte).

**Interatividade:** linha do tempo das leis e conquistas; comparação “direito conquistado / desafio atual”.

**Cuidados:** não apresentar a Lei Áurea como ato isolado de generosidade; explicar a pressão e a resistência; não confundir abolição com igualdade.

### 7.6 Jornada 4 — Cultura, identidade e contribuições

**Pergunta orientadora:** Como a produção negra moldou a cultura, a ciência, a literatura e a vida social brasileira?

**Seções previstas:**

1. **Literatura** — Machado de Assis, Lima Barreto, Carolina Maria de Jesus, Conceição Evaristo e outros; contexto, obra e recepção.
2. **Música e corpo** — samba, capoeira, jongo, maracatu, funk e outras manifestações; patrimônio, comunidade e indústria cultural.
3. **Religiões de matriz africana** — Candomblé, Umbanda e outras tradições; cosmologias, patrimônio e intolerância religiosa.
4. **Ciência e pensamento** — Juliano Moreira, Milton Santos, Lélia Gonzalez, Sueli Carneiro, Abdias do Nascimento e outros; contribuições e crítica ao racismo científico.
5. **Esporte e representatividade** — atletas e suas trajetórias; cuidado para não reduzir a presença negra ao esporte.
6. **Contribuições estruturais** — língua, culinária, agricultura, arquitetura, medicina, política e tecnologia; como a sociedade brasileira foi formada por essas presenças.

**Personalidades/contribuições:** 12–16 perfis verificados, com diversidade de áreas, gêneros e períodos. Lista candidata na seção 9.

**Interatividade:** galeria filtrável por área; “prancha” visual com citação curta e fonte; mapa de áreas de contribuição.

**Cuidados:** evitar “contribucionismo” que trate a cultura negra apenas como adição; mostrar produção, autoria e contexto; não folclorizar religiões.

### 7.7 Jornada 5 — Racismo e sociedade contemporânea

**Pergunta orientadora:** Como o racismo se manifesta hoje e por que ele é estrutural?

**Seções previstas:**

1. **O que é racismo** — preconceito, discriminação e racismo; níveis individual, institucional e estrutural; raça como construção social.
2. **Como o racismo opera** — estereótipos, humor, colorismo, intolerância religiosa, violência policial, mercado de trabalho e mídia.
3. **Desigualdades em números** — renda, educação, moradia, segurança e representação; dados do IBGE e do IPEA com ano e recorte.
4. **Representatividade** — presença e ausência em espaços de poder, cultura, ciência e comunicação; limites da representação simbólica.
5. **Enfrentamento** — educação, políticas públicas, ações afirmativas, movimentos sociais, alianças e responsabilidade coletiva.
6. **O que os dados não dizem** — histórias, subjetividades e resistência para além dos indicadores.

**Interatividade:** diagrama de camadas do racismo (individual → institucional → estrutural) com expansão; gráfico acessível com tabela alternativa.

**Cuidados:** não usar números sem fonte; não tratar racismo como problema apenas individual; não vitimizar; mostrar agência e enfrentamento.

### 7.8 Jornada 6 — Reflexão e transformação

**Pergunta orientadora:** O que podemos fazer, no cotidiano, para transformar as relações raciais?

**Seções previstas:**

1. **Voltar para seguir** — Sankofa como método: memória, crítica e transformação.
2. **Reconhecer** — nomear o racismo, entender privilégios e responsabilidades; evitar culpa paralisante.
3. **Escutar** — vozes negras, comunidades, estudantes; aprender com produções e experiências.
4. **Agir** — educação, linguagem, consumo crítico, apoio a iniciativas negras, combate à intolerância religiosa, participação cidadã.
5. **Construir** — uma sociedade mais justa como projeto coletivo, não como favor.
6. **Encerramento** — mensagem editorial que conecta passado, presente e futuro; sem pergunta obrigatória, formulário ou avaliação.

**Interatividade:** nenhuma atividade avaliativa. Pode haver um “manifesto” rolável, com frases curtas e fontes, e um convite a revisitar as jornadas. Nada é enviado ou armazenado.

**Cuidados:** não prescrever comportamentos de forma simplista; não substituir a luta coletiva por “atitude individual”; não encerrar com clichê vazio.

---

## 8. Linha do tempo — proposta inicial

A linha do tempo terá **25–30 eventos**, com contexto e fonte. A lista abaixo é um rascunho de trabalho; datas e fontes serão confirmadas na Fase 2. Eventos aproximados serão apresentados como tais.

| Período | Evento | Por que importa | Fonte prevista | Status |
|---|---|---|---|---|
| Antiguidade | Cultura Nok (Nigéria) | Produção de terracotas e metalurgia; complexidade cultural anterior à colonização. | UNESCO / Met | Verificar datação |
| séc. I–VIII | Reino de Aksum | Comércio, escrita, moedas e arquitetura monumental. | Met | Verificada |
| séc. XI–XV | Grande Zimbábue | Arquitetura em pedra, comércio e organização política. | Met | Verificada |
| séc. XIII–XVI | Império do Mali | Comércio transaariano, cidades e centros de saber. | UNESCO | Verificar |
| séc. XIII–XIX | Reino do Benim | Arte, metalurgia e organização política. | UNESCO / museus | Verificar |
| séc. XIV–XIX | Reino do Kongo | Formação política, comércio e relações com Portugal. | UNESCO | Verificar |
| 1514–1866 | Tráfico transatlântico | Sistema de deslocamento forçado de milhões de africanos. | SlaveVoyages | Verificada |
| séc. XVI–XVII | Formação da economia colonial escravista no Brasil | Trabalho escravizado, açúcar, mineração e sociedade colonial. | MEC / Arquivo Nacional | Verificar |
| séc. XVII | Quilombo dos Palmares | Resistência coletiva e organização social. | Palmares | Verificada |
| 1678 | Acordo de Ganga Zumba | Tensão entre negociação e resistência. | Palmares / academia | Verificar |
| 1694 | Destruição da Cerca do Macaco | Ofensiva contra Palmares. | Palmares | Verificar |
| 20/11/1695 | Morte de Zumbi | Marco de memória e resistência. | Palmares | Verificada |
| 1835 | Revolta dos Malês | Insurreição de africanos escravizados e libertos em Salvador. | Arquivo Nacional / academia | Verificar |
| 1850 | Lei Eusébio de Queirós | Repressão ao tráfico de africanos. | Planalto | Verificada |
| 1871 | Lei do Ventre Livre | Liberdade condicional de filhos de mulheres escravizadas. | Planalto | Verificada |
| 1885 | Lei dos Sexagenários | Libertação condicional de pessoas com 60 anos ou mais. | Planalto | Verificada |
| 13/05/1888 | Lei Áurea | Extinção formal da escravidão; não significou igualdade. | Planalto | Verificada |
| 1931 | Frente Negra Brasileira | Organização política e imprensa negra. | Academia / Itaú Cultural | Verificar |
| 1944 | Teatro Experimental do Negro | Arte, política e afirmação da identidade negra. | IPEAFRO / Itaú Cultural | Verificar |
| 1978 | Movimento Negro Unificado | Nova fase do movimento negro brasileiro. | Academia | Verificar |
| 1988 | Constituição e art. 68 do ADCT | Direitos culturais e territoriais; quilombos. | Planalto / ISA | Verificada |
| 1995 | Marcha Zumbi dos Palmares | Mobilização nacional contra o racismo. | ISA | Verificada |
| 2003 | Lei 10.639 | Obrigatoriedade do ensino de História e Cultura Afro-Brasileira. | Planalto | Verificada |
| 2008 | Lei 11.645 | Inclusão da história e cultura afro-brasileira e indígena. | Planalto | Verificada |
| 2010 | Estatuto da Igualdade Racial | Marco legal de direitos e políticas de igualdade. | Planalto | Verificada |
| 2012 | Lei de Cotas | Reserva de vagas em instituições federais. | Planalto | Verificada |
| 2014 | Roda de Capoeira — patrimônio da humanidade | Reconhecimento internacional da capoeira. | IPHAN / UNESCO | Verificada |
| 2022 | Censo quilombola | Primeira identificação oficial da população quilombola no Censo. | IBGE | Verificada |
| 2023 | Lei 14.532 e feriado nacional | Endurecimento de penas e reconhecimento do 20 de novembro como feriado. | Planalto | Verificada |

**Regras:**

- Cada evento terá `date_display`, `sort_year` e `date_precision`; não haverá falsa precisão.
- Eventos com datas disputadas serão apresentados com “por volta de” e nota.
- A linha do tempo não será uma lista de catástrofes: incluirá criação, conhecimento, cultura e conquistas.
- O texto do evento será curto; o contexto expandirá.

---

## 9. Personalidades e contribuições — lista candidata

A lista final terá **12–16 perfis**, com diversidade de áreas, gêneros e períodos. Cada perfil terá biografia, contribuições, contexto, fontes e, quando possível, imagem licenciada.

| Nome | Área | Período | Motivo da inclusão | Fonte prevista | Status |
|---|---|---|---|---|---|
| Zumbi dos Palmares | Resistência/política | séc. XVII | Liderança do Quilombo dos Palmares; símbolo de liberdade. | Palmares | Verificar detalhes |
| Dandara dos Palmares | Resistência | séc. XVII | Liderança e resistência; documentação limitada. | Palmares / academia | Verificar com cautela |
| Ganga Zumba | Resistência/política | séc. XVII | Liderança de Palmares e acordo de 1678. | Palmares / academia | Verificar |
| Luiz Gama | Direito/literatura/abolição | 1830–1882 | Advogado autodidata, jornalista e abolicionista. | Academia / arquivos | Verificar |
| André Rebouças | Engenharia/abolição | 1838–1898 | Engenheiro e abolicionista. | Academia | Verificar |
| José do Patrocínio | Jornalismo/abolição | 1853–1905 | Imprensa e movimento abolicionista. | Academia / arquivos | Verificar |
| Machado de Assis | Literatura | 1839–1908 | Um dos maiores escritores brasileiros; identidade negra e recepção. | ABL / academia | Verificar |
| Lima Barreto | Literatura | 1881–1922 | Crítica social, racismo e vida urbana. | Academia / arquivos | Verificar |
| Carolina Maria de Jesus | Literatura | 1914–1977 | Escritora, diarista e voz das periferias. | IMS | Verificada |
| Abdias do Nascimento | Artes/política/ativismo | 1914–2011 | Teatro Experimental do Negro, quilombismo e direitos. | IPEAFRO / Itaú Cultural | Verificada |
| Lélia Gonzalez | Pensamento/ativismo | 1935–1994 | Intelectual, feminista negra e ativista. | Academia | Verificar |
| Milton Santos | Geografia/ciência | 1926–2001 | Geógrafo de projeção internacional; crítica do território e da desigualdade. | Academia | Verificar |
| Juliano Moreira | Medicina/ciência | 1873–1933 | Psiquiatra negro; crítica ao racismo científico. | SciELO / Fiocruz | Verificada |
| Sueli Carneiro | Filosofia/ativismo | 1950– | Filósofa, feminista negra e ativista. | Academia / Geledés | Verificar |
| Conceição Evaristo | Literatura | 1946– | Escritora e intelectual; literatura afro-brasileira. | Academia / editoras | Verificar |
| Elza Soares | Música | 1930–2022 | Cantora e intérprete; trajetória e resistência. | Academia / imprensa cultural | Verificar |
| Gilberto Gil | Música/política | 1942– | Músico, compositor e gestor cultural. | Academia / instituições | Verificar |
| Pelé | Esporte | 1940–2022 | Futebol e projeção internacional; representação e limites. | Museus / academia | Verificar |
| Rebeca Andrade | Esporte | 1999– | Ginástica artística; representatividade e conquistas. | Comitê Olímpico / imprensa | Verificar |
| Djamila Ribeiro | Filosofia/ativismo | 1980– | Filosofia política, feminismo negro e divulgação. | Academia / editoras | Verificar |
| Sônia Guimarães | Ciência | 1957– | Física; primeira professora negra do ITA (verificar). | Academia / imprensa científica | Verificar com cautela |
| Enedina Alves Marques | Engenharia | 1913–1981 | Primeira engenheira negra do Paraná (verificar). | Academia / arquivos | Verificar com cautela |
| João Cândido | Resistência/marinha | 1880–1969 | Liderança da Revolta da Chibata. | Academia / arquivos | Verificar |

**Critérios de seleção final:**

- Pelo menos uma fonte institucional ou acadêmica confiável por nome.
- Diversidade de áreas: literatura, música, ciência, política, artes, esporte, pensamento.
- Presença de mulheres negras.
- Contexto histórico, não apenas efeméride.
- Evitar nomes cuja presença seja simbólica sem documentação suficiente; se incluídos, explicar as lacunas.
- Não usar imagens sem licença; preferir prancha tipográfica quando não houver retrato adequado.

---

## 10. Direção visual e experiência

### 10.1 Conceito

**“Exposição editorial noturna.”** Uma experiência imersiva, mas legível: fundo escuro, tipografia editorial, dourado envelhecido e terracota, texturas sutis e muito espaço para o conteúdo. A sensação deve ser de entrar em uma exposição cultural contemporânea, não em um dashboard.

### 10.2 Paleta

| Token | Hex | Uso |
|---|---|---|
| `--ink` | `#0B0A08` | Fundo principal |
| `--charcoal` | `#16130F` | Superfícies e seções |
| `--brown` | `#2A1C12` | Blocos de destaque |
| `--brown-soft` | `#3B2618` | Bordas e hover |
| `--gold` | `#C9A227` | Títulos, linhas, ícones |
| `--gold-soft` | `#D6B25E` | Links e detalhes |
| `--terracotta` | `#B4552D` | Acentos e alertas |
| `--sand` | `#E8DCC8` | Texto secundário |
| `--cream` | `#F4EDE1` | Texto principal |
| `--muted` | `#A79A88` | Legendas e metadados |
| `--focus` | `#F2C94C` | Foco visível |

Contrastes serão verificados (WCAG 2.2 AA). Nenhuma informação dependerá apenas de cor.

### 10.3 Tipografia

- **Títulos:** serifada editorial com personalidade (ex.: Fraunces, Cormorant Garamond ou similar), auto-hospedada em WOFF2, licença OFL.
- **Texto:** sans-serif legível (ex.: Archivo, Inter ou Source Sans 3), auto-hospedada, licença OFL.
- **Fallback:** Georgia, `Times New Roman`, serif para títulos; `Segoe UI`, system-ui, sans-serif para texto.
- **Escala:** `clamp()` para títulos; corpo entre 1rem e 1.125rem; line-height 1.6–1.75; medida de 60–75 caracteres.
- **Licenças:** incluir `OFL.txt` e créditos na página de créditos.

### 10.4 Uso de Adinkra

- **Sankofa** será o símbolo central: pássaro com a cabeça voltada para trás, ovos/ovo no bico; variante de coração.
- No máximo **dois símbolos complementares**, com significado documentado e uso contextual (por exemplo, unidade na diversidade; força com humildade).
- Cada uso terá uma legenda curta: nome, origem Akan, significado e fonte.
- Não usar como padrão de fundo aleatório, nem como “ornamento étnico” genérico.
- Os desenhos vetoriais serão originais, inspirados nos símbolos tradicionais; o crédito indicará “desenho vetorial original, a partir de símbolo Adinkra do povo Akan”.

### 10.5 Layout e componentes

- **Header:** discreto, com marca tipográfica “SANKOFA 360” e navegação sempre visível.
- **Hero:** título grande, subtítulo, símbolo Sankofa em SVG, textura sutil, CTA.
- **Índice de jornadas:** lista editorial numerada (01–06), com títulos grandes, perguntas orientadoras e linhas horizontais; evitar grade genérica de cards.
- **Seções de conteúdo:** coluna de leitura confortável, títulos com numeral, blocos de contexto, citações e fontes expansíveis.
- **Linha do tempo:** espinha vertical dourada, anos em destaque, eventos com contexto expansível; em janelas estreitas, coluna única.
- **Personalidades:** galeria de “pranchas” com retrato ou iniciais, nome, datas e áreas; hover/focus discreto.
- **Referências:** bibliografia limpa, com badges de tipo e links.
- **Rodapé:** sobre, referências, créditos, acessibilidade, aviso de projeto educativo.

### 10.6 Movimento

- Transições de 180–320 ms.
- Revelação suave ao entrar na viewport (IntersectionObserver), com `prefers-reduced-motion: reduce` desativando animações.
- Sem parallax pesado, sem autoplay, sem carrossel automático.
- Foco visível e estável.

### 10.7 Imagens

- Priorizar: SVGs originais, padrões geométricos, mapas esquemáticos e pranchas tipográficas.
- Fotos históricas: somente com licença e contexto; legenda completa.
- Não usar imagens de IA para pessoas reais ou eventos históricos.
- Toda imagem terá `alt`, legenda, crédito, licença e link de origem.
- Imagens decorativas terão `alt=""` e não serão anunciadas por leitores de tela.

### 10.8 Wireframes

Os wireframes de baixa fidelidade estão em `docs/wireframes.html` e cobrem:

1. Início (desktop).
2. Jornada (desktop).
3. Linha do tempo (desktop).
4. Personalidades (desktop).
5. ~~Início e jornada (mobile).~~ Arquivado: fora de escopo pela diretriz desktop first.

Eles são um instrumento de aprovação, não o design final.

---

## 11. Acessibilidade e responsividade

### 11.1 Metas

- WCAG 2.2 nível AA, com atenção especial a:
  - contraste de texto e componentes;
  - navegação por teclado;
  - foco visível;
  - estrutura semântica e landmarks;
  - textos alternativos e legendas;
  - não depender de cor;
  - alvos de clique confortáveis para mouse e teclado;
  - zoom de 200% sem perda de conteúdo;
  - `prefers-reduced-motion`;
  - idioma `pt-BR`;
  - títulos hierárquicos;
  - links com texto significativo;
  - formulários/filtros com rótulos;
  - mensagens de estado com `aria-live`.

### 11.2 Estrutura técnica

- HTML semântico: `header`, `nav`, `main`, `section`, `article`, `aside`, `footer`.
- Skip link “Pular para o conteúdo”.
- Um `<h1>` por página.
- `aria-current="page"` na navegação.
- Navegação sem menu hambúrguer: todos os itens permanecem visíveis no header.
- Linha do tempo como lista ordenada (`<ol>`), com botões expansíveis e `aria-expanded`.
- Filtros como botões com `aria-pressed` ou grupos de checkbox com `fieldset`/`legend`.
- Galeria com links para páginas individuais; se houver lightbox, foco preso e fechamento com Esc.
- Tabelas de dados com `<caption>`, `<th scope>` e alternativa textual para gráficos.
- Imagens com `width`/`height` para evitar layout shift.
- Textos com no máximo ~75 caracteres por linha.

### 11.3 Responsividade

- Desktop first: layout pensado para 1366×768, 1920×1080 e projeção.
- Breakpoints de ajuste em 1024, 1280 e 1440 px. Abaixo de 1024 px o layout reorganiza colunas, sem interface mobile dedicada.
- Linha do tempo em duas colunas no desktop; coluna única em janelas estreitas.
- Índice de jornada sticky na lateral; recolhível em janelas estreitas.
- Tipografia fluida com `clamp()`.
- Nenhum scroll horizontal.
- Testes em 1024×768, 1366×768, 1440×900 e 1920×1080.

### 11.4 Testes manuais

- Navegação completa apenas com teclado.
- Foco visível em todos os elementos interativos.
- Leitura com leitor de tela (Narrator do Windows ou NVDA, se disponível).
- Zoom de 200% e 400%.
- Modo de alto contraste do Windows.
- `prefers-reduced-motion`.
- Impressão de uma jornada e da página de referências.
- Projeção simulada: leitura à distância em tela de 1366×768.

---

## 12. Plano de execução por fases

### Fase 0 — Pesquisa e planejamento (26–27/11/2026, ~4–5 h)

**Entregas:**

- Diagnóstico do ambiente.
- Catálogo de fontes (`docs/FONTES.md`).
- Plano de execução (este documento).
- Wireframes (`docs/wireframes.html`).
- Modelo de dados.
- Mapa de navegação.
- Aprovação do plano e da arquitetura.

**Critério de saída:** plano aprovado; nenhuma linha de código de produto escrita antes disso.

### Fase 1 — Fundação (28/11–02/12/2026, ~10–12 h)

**Entregas:**

- Estrutura de diretórios.
- Tokens de design, CSS base e componentes.
- Header, footer e navegação desktop.
- Página inicial com conteúdo real (não placeholder).
- Estrutura das seis jornadas (páginas e dados iniciais).
- Página do símbolo Sankofa.
- Script de build e validação.
- README inicial com instruções de execução.
- Teste de navegação e responsividade básica.

**Critério de saída:**

- Todas as rotas principais abrem.
- Navegação funciona em 1366×768, 1920×1080 e em projeção.
- Nenhum botão sem função.
- Build e validação executam sem erros.
- Layout inicial aprovado.

### Fase 2 — Conteúdo e experiência (03–12/12/2026, ~24–28 h)

**Entregas:**

- Conteúdo completo das seis jornadas.
- Linha do tempo com 25–30 eventos.
- 12–16 personalidades com biografia, contribuições e fontes.
- Página de referências.
- Página de créditos.
- Galeria e mídias licenciadas.
- Glossário (se o tempo permitir).
- Encerramento reflexivo.
- Revisão de fontes por seção.

**Critério de saída:**

- Conteúdo sem placeholders.
- Toda afirmação factual com fonte.
- Linha do tempo coerente e filtrável.
- Personalidades contextualizadas.
- Nenhuma funcionalidade falsa.
- Navegação completa entre jornadas, timeline e personalidades.

### Fase 3 — Consolidação (13–16/12/2026, ~8–10 h)

**Entregas:**

- Revisão histórica e editorial.
- Verificação de referências e créditos.
- Testes funcionais, de responsividade e acessibilidade.
- Correções.
- Documentação final (`README.md`, `docs/TESTES.md`, `docs/APRESENTACAO.md`).
- Preparação para demonstração escolar.
- Build final em `dist/`.

**Critério de saída:**

- Checklist de aceite completo.
- Testes executados e registrados.
- Aplicação inicia pelas instruções documentadas.
- Nenhum botão ou funcionalidade falsa.
- Demonstração ensaiada.

### Buffer (17/12/2026)

Reserva para imprevistos, ajustes de conteúdo e ensaio final.

### Resumo de esforço

| Fase | Dias | Horas estimadas |
|---|---|---|
| 0 — Planejamento | 2 | 4–5 h |
| 1 — Fundação | 5 | 10–12 h |
| 2 — Conteúdo e experiência | 10 | 24–28 h |
| 3 — Consolidação | 4 | 8–10 h |
| Buffer | 1 | 3–5 h |
| **Total** | **22** | **49–60 h** |

Dentro da disponibilidade de 2–3 h/dia, com margem para imprevistos.

---

## 13. Testes e verificação

### 13.1 Testes automatizados (build)

`python scripts/validate.py` verificará:

- integridade dos dados (IDs, FKs, slugs, ordem);
- presença de fontes em todo conteúdo factual;
- presença de créditos e licenças em todas as mídias;
- ausência de placeholders;
- links internos e âncoras;
- imagens referenciadas existentes;
- ausência de recursos externos obrigatórios;
- estrutura HTML básica (um `h1`, `lang`, `title`, `meta description`, `alt`).

`python scripts/build.py` falhará se a validação falhar. O build gera `dist/` de forma reproduzível.

### 13.2 Testes manuais

Registrar em `docs/TESTES.md`:

| Teste | Como | Critério |
|---|---|---|
| Navegação principal | Clicar em todos os links do header/footer | Nenhum link quebrado; página correta |
| Navegação em janela estreita | Reduzir a janela para 1024 px | Itens visíveis, sem sobreposição nem scroll horizontal |
| Jornadas | Percorrer as seis; usar índice e “próxima” | Conteúdo completo; links corretos |
| Linha do tempo | Filtrar por período/tema; expandir eventos; deep link | Filtros corretos; estado acessível |
| Personalidades | Filtrar; abrir cada perfil | Conteúdo e fontes presentes |
| Referências | Filtrar; abrir links | Links corretos; data de acesso |
| Imagens | Verificar legendas e créditos | Toda imagem creditada |
| Teclado | Navegar sem mouse | Todos os controles acessíveis |
| Leitor de tela | Narrator/NVDA, se disponível | Estrutura compreensível |
| Zoom 200% | Aumentar zoom | Sem perda de conteúdo |
| Reduced motion | Ativar preferência | Sem animações essenciais |
| Impressão | Imprimir jornada/referências | Legível, sem cortes |
| Offline | Desligar internet e abrir `dist/` | Funciona sem rede |

### 13.3 Testes de conteúdo

- Revisão afirmação → fonte → localização.
- Verificação de datas e números.
- Verificação de citações (texto exato e atribuição).
- Verificação de imagens (licença, crédito, contexto).
- Leitura crítica por pares, se possível.
- Nenhuma afirmação controversa apresentada como consenso.

### 13.4 Testes se a Opção B for escolhida

- `pytest` para rotas (200/404), renderização de templates, seed idempotente e integridade do banco.
- `httpx`/`TestClient` para respostas e cabeçalhos.
- Verificação de que o banco é somente leitura para o visitante.
- Teste de inicialização em pasta limpa.

> Nenhum teste será declarado aprovado sem execução e registro.

---

## 14. Riscos e mitigação

| Risco | Impacto | Mitigação |
|---|---|---|
| Conteúdo histórico insuficiente ou superficial | Alto | Meta de 5–7 seções por jornada; tabela de afirmações; revisão por fontes. |
| Erro histórico ou estatística sem contexto | Alto | Verificação dupla; citar ano, recorte e instituição; não generalizar. |
| Licença de imagem inadequada | Médio/Alto | Usar SVGs originais e acervos de licença clara; registrar tudo; na dúvida, não usar. |
| Prazo curto | Alto | Escopo fixo; cortar glossário/galeria antes de cortar profundidade; checkpoints semanais. |
| Excesso de funcionalidades | Médio | Lista de exclusões; revisão a cada fase. |
| Falha na demonstração escolar | Médio | Opção estática; testar em pasta limpa; `run.bat`; cópia local. |
| Acessibilidade precária | Médio | Checklist WCAG; testes de teclado, zoom e leitor de tela. |
| Fontes externas indisponíveis no dia | Baixo | Tudo auto-hospedado; nenhum recurso externo obrigatório. |
| Interpretações controversas | Médio | Atribuir posições; evitar consenso artificial; citar debates. |
| Estereótipos e exotização | Alto | Revisão editorial com critérios; foco em agência e contexto. |
| Conteúdo extenso demais para leitura escolar | Médio | Textos curtos, hierarquia clara, glossário, resumos. |
| Dependência de uma única fonte | Médio | Pelo menos duas fontes para afirmações centrais; fontes primárias quando possível. |

---

## 15. Fora de escopo

Não serão implementados:

- Quizzes, questionários, mito ou fato, exercícios, perguntas e respostas.
- Atividades avaliativas, pontuação, rankings, conquistas, gamificação.
- Progresso, desempenho, acompanhamento de aprendizagem, contas ou perfis.
- Formulários de respostas ou coleta de dados pessoais.
- Inteligência artificial.
- APIs externas como dependência de funcionamento.
- Backend/banco sem justificativa aprovada.
- React, TypeScript, Docker, PostgreSQL, Redis.
- Serviços pagos.
- Botões ou funcionalidades decorativas sem implementação real.

---

## 16. Critérios de aceite

O projeto será considerado concluído quando:

1. As seis jornadas estiverem implementadas e acessíveis.
2. Os conteúdos tiverem profundidade educativa adequada.
3. As afirmações históricas relevantes tiverem referências verificáveis.
4. A linha do tempo estiver funcional, coerente e filtrável.
5. As personalidades e contribuições estiverem apresentadas com contexto.
6. O encerramento conectar passado, presente e futuro, sem atividade avaliativa.
7. A navegação funcionar em computadores, notebooks e projeção.
8. A aplicação executar seguindo as instruções documentadas no Windows 11.
9. Os testes efetivamente executados forem aprovados e registrados.
10. Não existirem funcionalidades falsas ou incompletas apresentadas como prontas.
11. Todas as imagens tiverem licença, crédito e legenda.
12. A acessibilidade básica (WCAG 2.2 AA) tiver sido verificada.
13. O produto não contiver quizzes, gamificação, progresso, IA ou coleta de dados.
14. O conteúdo não reduzir a história da população negra à escravização.

---

## 17. Decisão necessária para iniciar a Fase 1

### 17.1 Arquitetura

- **Opção A (recomendada):** site estático com conteúdo JSON + build/validação em Python. Sem backend em execução.
- **Opção B:** FastAPI + SQLite com páginas renderizadas no servidor. Mantém a stack completa, com maior custo e risco.
- **Opção C:** híbrido. Não recomendado.

### 17.2 O que preciso saber

1. A avaliação escolar exige backend e banco de dados, ou o critério é a experiência educativa?
2. Há preferência por manter FastAPI + SQLite como demonstração técnica?
3. O público principal é Ensino Fundamental II, Ensino Médio ou ambos? (Assumirei ambos, com linguagem acessível, se não houver indicação.)
4. Há restrição de conteúdo, regionalização ou tema obrigatório adicional?

### 17.3 Após a aprovação

- Registrar a decisão em `docs/DECISOES.md`.
- Iniciar a Fase 1 pela estrutura, design system, página inicial e navegação.
- Manter o conteúdo em `data/` e validar antes de renderizar.
- Não avançar para a Fase 2 sem que a Fase 1 esteja funcional e verificável.

---

## 18. Anexos

- `docs/FONTES.md` — catálogo de fontes e critérios de verificação.
- `docs/wireframes.html` — wireframes de baixa fidelidade.
- `docs/PESQUISA.md` — a criar na Fase 2: tabela afirmação → fonte → status.
- `docs/CREDITOS-IMAGENS.md` — a criar na Fase 2: licenças e créditos.
- `docs/TESTES.md` — a criar na Fase 3: testes executados e resultados.
- `docs/APRESENTACAO.md` — a criar na Fase 3: roteiro de demonstração.

---

**Conclusão:** o plano prioriza conteúdo, precisão e confiabilidade. A arquitetura recomendada é a mais simples que atende ao escopo; a decisão final cabe à aprovação. Nenhuma implementação será iniciada antes disso.
