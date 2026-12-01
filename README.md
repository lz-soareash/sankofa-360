# Sankofa 360

**Voltar ao passado para transformar o presente.**

Experiência digital educativa sobre ancestralidade, história e cultura afro-brasileira, identidade, resistência e combate ao racismo. O site é estático, roda localmente no Windows e não depende de internet depois de montado.

> **Fase 2 — Expansão editorial.** A estrutura, a identidade visual e a navegação da Fase 1 foram preservadas. O conteúdo foi ampliado para 6 seções por jornada, 16 personalidades, 28 marcos e 57 fontes. A Fase 3 ainda não foi iniciada.

---

## O que é

- Seis jornadas temáticas: raízes e ancestralidade; memória, escravização e resistência; abolição e luta por direitos; cultura, identidade e contribuições; racismo e sociedade contemporânea; reflexão e transformação.
- Trinta e seis seções editoriais, seis por jornada, com fontes específicas para cada afirmação factual.
- Uma linha do tempo com 28 marcos, filtros por período e contexto expansível.
- Dezesseis perfis de personalidades, com fontes e placa tipográfica no lugar de retrato.
- Catálogo de 57 fontes verificáveis, com instituição, autoria, data de publicação e data de acesso.
- Página sobre o símbolo Sankofa, com nome, origem Akan e uso responsável.
- Dois desenhos vetoriais originais: o pássaro Sankofa e a variante em coração.

## O que não é

- Não tem quiz, questionário, exercício, avaliação, pontuação, ranking ou gamificação.
- Não tem cadastro, login, perfil, formulário ou coleta de dados.
- Não usa analytics, cookies, `localStorage` ou APIs externas em tempo de execução.
- Não é um aplicativo mobile, PWA ou interface otimizada para 360 px. O desenho é **desktop first**, para 1366×768 e 1920×1080.
- Não substitui aulas, livros ou pesquisa acadêmica.

---

## Requisitos

| Item | Versão |
| --- | --- |
| Sistema | Windows 11 (também funciona em Linux/macOS com os comandos manuais) |
| Python | 3.13 |
| Jinja2 | 3.1.6 (apenas no build) |
| Navegador | Chromium, Firefox ou Edge atualizado |

Nenhum Node.js, React, TypeScript, Docker, banco de dados ou serviço pago é usado.

## Como executar

### Modo recomendado: `run.bat`

1. Dê dois cliques em `run.bat` (ou execute pelo terminal).
2. O script verifica Python e Jinja2, roda o build e inicia o servidor em `http://127.0.0.1:8765/`.
3. O navegador padrão abre automaticamente. Para encerrar, feche a janela ou pressione `Ctrl+C`.

Na primeira vez, instale a dependência de build:

```bat
python -m pip install -r requirements.txt
```

### Modo manual

```bat
python -m pip install -r requirements.txt
python src\build.py
python -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Depois abra `http://127.0.0.1:8765/`.

### Abrir sem servidor

O site também foi construído para funcionar a partir de `dist/index.html` via `file://`: os links internos apontam explicitamente para `index.html` e os assets usam caminhos relativos. O servidor local continua sendo o modo recomendado, porque reproduz o ambiente de publicação e evita restrições do navegador.

---

## Estrutura do projeto

```text
Sankofa 360/
├─ data/                     conteúdo editorial em JSON
├─ docs/                     plano, decisões, fontes e testes
├─ scripts/                  validação, checagem de links e utilitários
├─ src/
│  ├─ build.py               gerador estático (Python + Jinja2)
│  ├─ templates/             páginas e parciais Jinja2
│  └─ static/                CSS, JS, fontes e SVGs
├─ dist/                     site gerado — não editar à mão
├─ run.bat                   build + servidor local
├─ requirements.txt
└─ README.md
```

### O que editar

| Quero mudar… | Edite |
| --- | --- |
| Texto de uma jornada | `data/modules.json` e `data/content_items.json` |
| Marco da linha do tempo | `data/timeline_events.json` |
| Perfil de personalidade | `data/people.json` |
| Fonte ou referência | `data/sources.json` |
| Navegação, rodapé, metadados | `data/site.json` |
| Imagem e crédito | `data/media.json` + arquivo em `src/static/img/` |
| Layout, cores, tipografia | `src/static/css/` |
| Comportamento | `src/static/js/main.js` |
| Estrutura das páginas | `src/templates/` |

**Nunca edite `dist/`**: ele é apagado e regerado a cada build.

---

## Como o conteúdo é montado

```text
data/*.json
   ↓
scripts/validate.py      validação de integridade (bloqueia o build)
   ↓
src/build.py             enriquecimento + renderização Jinja2
   ↓
dist/                    HTML estático + assets
   ↓
scripts/check_site.py    links, âncoras, assets e estrutura
```

O build falha de propósito quando a validação encontra erro. Isso evita publicar referência quebrada, campo vazio, data inválida, imagem sem licença ou texto com marcador de placeholder.

### Dados

| Arquivo | Conteúdo | Fase 2 |
| --- | --- | --- |
| `site.json` | título, descrição, navegação e rodapé | — |
| `modules.json` | as seis jornadas | 6 |
| `content_items.json` | seções de cada jornada | 36 |
| `timeline_events.json` | marcos históricos | 28 |
| `people.json` | perfis de personalidades | 16 |
| `sources.json` | catálogo de fontes | 57 |
| `media.json` | imagens próprias e créditos | 2 |

Cada afirmação factual deve apontar para uma fonte em `source_refs`. Cada imagem precisa de autor, licença, legenda e texto alternativo. O validador rejeita placeholders como `TODO`, `lorem` ou “inserir aqui”.

---

## Páginas

| Rota | Conteúdo |
| --- | --- |
| `index.html` | abertura, manifesto, jornadas, Sankofa, números, linha do tempo, personalidades e fechamento |
| `sankofa/index.html` | origem, significado e uso do símbolo Akan |
| `jornadas/index.html` | índice das seis jornadas |
| `jornadas/<slug>/index.html` | jornada completa, com seções, marcos, fontes e navegação |
| `linha-do-tempo/index.html` | 28 marcos com filtros por período |
| `personalidades/index.html` | índice de 16 perfis |
| `personalidades/<slug>/index.html` | trajetória, contribuições, contexto e fontes |
| `referencias/index.html` | catálogo completo de 57 fontes |
| `sobre/index.html` | princípios, público e ficha técnica |
| `creditos/index.html` | tipografia, ilustrações, código e política de imagens |

No total, o build gera **30 páginas**.

---

## Scripts

| Comando | Função |
| --- | --- |
| `python scripts/validate.py` | valida JSON, referências, datas, blocos e placeholders |
| `python src/build.py` | valida e gera o site em `dist/` |
| `python scripts/check_site.py` | confere links internos, âncoras, assets e estrutura das páginas |
| `python scripts/check_links.py` | verifica URLs externas do catálogo (revisão manual, fora do build) |
| `python scripts/fetch_fonts.py` | baixa e auto-hospeda Fraunces e Archivo (uso eventual) |

`check_links.py` não faz parte do build: o site publicado precisa funcionar offline, e o build não deve depender de rede. Alguns sites institucionais bloqueiam automação e podem retornar 403; nesses casos, a verificação é manual.

---

## Princípios editoriais

1. **Rigor com fontes.** Toda afirmação factual precisa ser rastreável. Datas, números e citações não são inventados para preencher lacunas.
2. **Contexto antes de símbolo.** Adinkra aparece com nome, origem e significado. Nada é usado como decoração étnica genérica.
3. **Imagem com licença.** Sem licença, autoria, legenda e contexto, não há imagem. Por isso os perfis usam placas tipográficas e não retratos gerados ou apropriados.
4. **Privacidade por padrão.** Sem coleta, sem cookies, sem analytics, sem armazenamento local, sem contas.
5. **Acessibilidade.** Estrutura semântica, navegação por teclado, foco visível, contraste, textos alternativos e respeito a `prefers-reduced-motion`.
6. **Desktop first.** Interface desenhada para computadores, notebooks e projetores. Sem app mobile e sem PWA.
7. **Sem gamificação.** Nenhuma avaliação, pontuação, progresso ou recompensa.

As decisões formais estão em [`docs/DECISOES.md`](docs/DECISOES.md), e o plano de fases em [`docs/PLANO-FASE-0.md`](docs/PLANO-FASE-0.md).

---

## Testes

A Fase 2 foi verificada com validação de conteúdo, build completo, checagem de links e âncoras, inspeção no navegador, testes de teclado, filtros da linha do tempo, medição real em 1366×768 e 1920×1080 e auditorias Lighthouse.

Resultados, comandos e limitações estão em [`docs/TESTES.md`](docs/TESTES.md). O balanço editorial completo está em [`docs/RELATORIO-FASE-2.md`](docs/RELATORIO-FASE-2.md). Resumo:

- 30 páginas geradas; 789 links internos e 363 assets sem erro.
- Todas as 30 rotas responderam HTTP 200 com `<h1>`.
- Lighthouse 1.0 em acessibilidade, boas práticas e SEO nas cinco rotas representativas testadas.
- Sem erros de console nas páginas verificadas.
- Sem rolagem horizontal em 1366×768 e 1920×1080 reais (emulação de viewport).

Para repetir a verificação principal:

```bat
python scripts\validate.py
python src\build.py
python scripts\check_site.py
```

---

## Créditos e licenças

- **Tipografia:** Fraunces e Archivo, auto-hospedadas, sob SIL Open Font License 1.1. Textos das licenças em `src/static/fonts/OFL-Fraunces.txt` e `OFL-Archivo.txt`.
- **Ilustrações:** `sankofa-passaro.svg` e `sankofa-coracao.svg`, desenhos vetoriais originais do projeto, inspirados na tradição Adinkra Akan. Não reproduzem um tecido histórico específico.
- **Imagens de terceiros:** nenhuma.
- **Código e textos:** produzidos para o Sankofa 360. O símbolo cultural Sankofa pertence à tradição Akan e é usado com nome, origem e significado.

Detalhes em [`creditos/index.html`](dist/creditos/index.html) (após o build) e em [`docs/FONTES.md`](docs/FONTES.md).

---

## Limitações conhecidas

- **Escopo editorial da Fase 2.** Seis seções por jornada, 16 personalidades e 28 marcos. A profundidade é introdutória e não substitui a bibliografia indicada.
- **Sem retratos.** Os perfis usam placas tipográficas por decisão de licença e contexto (D-004).
- **Cobertura de navegadores.** A verificação de interface foi feita no Chromium; Firefox, Safari e Edge não foram abertos.
- **Links externos.** 49 das 57 fontes responderam à checagem automática. Oito bloquearam automação (UNESCO, Smithsonian, IBGE, British Museum e Britannica) e foram conferidas por leitura manual ou por fontes institucionais equivalentes quando possível.
- **`file://`.** A compatibilidade é garantida por links explícitos e caminhos relativos, mas não foi inspecionada no navegador; o modo recomendado e testado é o servidor local.
- **Leitor de tela e impressão.** NVDA, JAWS, VoiceOver e a impressão em PDF não foram executados.

---

© 2026 Projeto Sankofa 360. Conteúdo educativo, sem fins comerciais.
