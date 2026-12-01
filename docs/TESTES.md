# Testes — Fases 1 e 2

Registro das verificações **efetivamente executadas** no Sankofa 360. Nenhum resultado abaixo foi presumido: todos vêm de comandos ou inspeções feitas no ambiente local.

- **Rodada final da Fase 2:** 28/11/2026
- **Sistema:** Windows 11
- **Python:** 3.13.17
- **Jinja2:** 3.1.6
- **Servidor:** `python -m http.server 8765 --bind 127.0.0.1 --directory dist`
- **Navegador:** Chromium integrado ao ambiente de desenvolvimento e Brave conectado via extensão, com viewport emulado
- **Site:** 30 páginas em `dist/`

A Fase 1 (20 páginas, 12 seções, 22 marcos, 6 perfis, 37 fontes) permaneceu como base. Os números abaixo refletem a expansão da Fase 2.

---

## 1. Validação de conteúdo

```bat
python scripts\validate.py
```

**Resultado:**

```text
validação concluída sem erros
```

Cobre: JSON válido, campos obrigatórios, IDs únicos, referências de fontes existentes, datas e períodos reconhecidos, tipos de bloco, listas não vazias, imagens com licença e ausência de placeholders (`TODO`, `lorem`, “inserir aqui”).

---

## 2. Build estático

```bat
python src\build.py
```

**Resultado:**

```text
build concluído: 30 páginas em D:\dowloads\Sankofa 360\dist
```

Páginas geradas:

- `index.html`
- `sankofa/index.html`
- `jornadas/index.html`
- `jornadas/raizes/index.html`
- `jornadas/memoria/index.html`
- `jornadas/abolicao/index.html`
- `jornadas/cultura/index.html`
- `jornadas/racismo/index.html`
- `jornadas/reflexao/index.html`
- `linha-do-tempo/index.html`
- `personalidades/index.html`
- 16 perfis em `personalidades/<slug>/index.html`
- `referencias/index.html`
- `sobre/index.html`
- `creditos/index.html`

O build também confirma o **gate de validação**: se `validate.py` falhar, nenhuma página é gravada.

---

## 3. Integridade do site construído

```bat
python scripts\check_site.py
```

**Resultado:**

```text
páginas: 30
links internos verificados: 789
assets verificados: 363
verificação concluída sem erros
```

O script percorre todas as páginas de `dist/` e verifica:

- `lang="pt-BR"` presente;
- `<title>` e `<meta name="description">` presentes;
- exatamente um `<h1>` por página;
- skip link presente;
- nenhum `<form>`;
- nenhum script externo;
- todos os links internos apontam para arquivos existentes;
- todas as âncoras (`#id`) existem no destino;
- todos os assets (`img`, `link`, `script`, `source`) existem.

### Varredura HTTP das rotas

As 30 rotas foram requisitadas por HTTP:

```text
rotas: 30
falhas: 0
```

Todas responderam `200` e continham `<h1>`.

---

## 4. Console do navegador

Páginas abertas no Chromium com o servidor local e inspecionadas via console:

| Página | Erros de console |
| --- | --- |
| Início | 0 |
| Jornada — Raízes | 0 |
| Linha do tempo | 0 |
| Personalidade — Beatriz Nascimento | 0 |
| Referências | 0 |

Também foram confirmados: fontes carregadas (`Archivo` aplicada ao `body`), imagens SVG com `naturalWidth > 0` e ausência de rolagem horizontal.

---

## 5. Navegação por teclado

Executado na página inicial com o viewport real de 1366×768:

1. `Pular para o conteúdo` é o primeiro elemento focalizável.
2. `Tab` seguinte leva à marca `Sankofa 360`.
3. A sequência segue para `Início`, `Sankofa`, `Jornadas`, `Linha do tempo`, `Personalidades`, `Referências`, `Sobre` e o CTA `Começar pelas raízes`.

**Ativação do skip link:** `Tab` até o link + `Enter` → foco em `main#conteudo`, hash `#conteudo`, sem erro de console.

**Filtro por teclado:** foco no botão `Brasil colonial` + `Enter` → `aria-pressed="true"`, 3 marcos visíveis, 25 ocultos e status “Mostrando 3 de 28 marcos.”

O foco visível usa `:focus-visible` com contorno de 3 px, sem depender apenas de cor.

---

## 6. Linha do tempo — filtros e âncoras

Com 28 marcos e 6 botões de filtro (`Todos` + 5 períodos):

| Verificação | Resultado |
| --- | --- |
| Filtro `Brasil colonial` | 3 de 28 marcos visíveis |
| `aria-pressed` | apenas o botão ativo com `true` |
| Status ao vivo | “Mostrando 3 de 28 marcos.” |
| Abertura de `<details>` | funciona por clique/teclado |
| URL `#ev-2023` | marco aberto automaticamente |
| Posição após abertura | topo do marco a 108 px, abaixo do header fixo |

A ordem cronológica de 2023 foi corrigida: `Lei nº 14.532/2023` (11/01) aparece antes de `20 de novembro torna-se feriado nacional` (21/12).

O filtro não usa armazenamento local nem envia dados: apenas alterna classes e `aria-pressed` no DOM.

---

## 7. Layout — 1366×768 real

Viewport emulado em 1366×768, sem iframe:

| Página | `scrollWidth` | `innerWidth` | Rolagem horizontal |
| --- | --- | --- | --- |
| Início | 1351 | 1366 | não |
| Jornada — Raízes | 1351 | 1366 | não |
| Linha do tempo | 1351 | 1366 | não |
| Personalidade — Beatriz | 1351 | 1366 | não |
| Referências | 1351 | 1366 | não |
| Jornadas (índice) | 1351 | 1366 | não |
| Personalidades (índice) | 1351 | 1366 | não |

A diferença de 15 px é a barra de rolagem vertical. Não houve rolagem horizontal.

## 8. Layout — 1920×1080 real

Viewport emulado em 1920×1080:

| Página | `scrollWidth` | `innerWidth` | Rolagem horizontal |
| --- | --- | --- | --- |
| Início | 1905 | 1920 | não |
| Jornada — Raízes | 1905 | 1920 | não |
| Linha do tempo | 1905 | 1920 | não |
| Personalidade — Beatriz | 1905 | 1920 | não |
| Referências | 1905 | 1920 | não |

A altura de 1080 px foi medida nesta rodada, corrigindo a limitação da Fase 1.

---

## 9. Lighthouse

Ferramenta: Lighthouse do navegador integrado. Ela audita **acessibilidade, boas práticas e SEO**; não executa benchmark de performance nem emula dispositivos.

Cinco rotas representativas foram auditadas:

| Rota | Acessibilidade | Boas práticas | SEO |
| --- | --- | --- | --- |
| Início | 1.0 | 1.0 | 1.0 |
| Jornada — Raízes | 1.0 | 1.0 | 1.0 |
| Linha do tempo | 1.0 | 1.0 | 1.0 |
| Personalidade — Beatriz Nascimento | 1.0 | 1.0 | 1.0 |
| Referências | 1.0 | 1.0 | 1.0 |

As seis jornadas e os 16 perfis usam o mesmo template; por isso a auditoria foi feita em uma amostra de cada tipo, além das páginas de índice.

### Problemas encontrados e corrigidos na Fase 2

| Problema | Correção |
| --- | --- |
| Metadados errados de `src-scielo-juliano` | Título, autoria, ano e URL corrigidos para Oda & Dalgalarrondo (2000) |
| Luís Gama descrito como “fundador” do `Diabo Coxo` | Corrigido para “editou o `Diabo Coxo` (1864) e participou da criação de `Cabrião` e `Radical Paulistano`” |
| Frase ambígua sobre os 494 territórios quilombolas | Reescrita para distinguir 1.327.802 pessoas quilombolas de 167.202 residentes em 494 territórios delimitados |
| Ordem de 2023 na linha do tempo | `Lei nº 14.532/2023` (janeiro) passou a vir antes do feriado nacional (dezembro) |
| Antonieta de Barros descrita de forma mais ampla que a fonte | Ajustada para “primeira deputada estadual negra do Brasil” |
| “Entre os séculos XV e XIX” para os bronzes do Benim | Ajustado para “a partir do século XVI”, conforme a produção das placas |
| Datas de atualização das fontes Itaú Cultural | Preenchidas com as datas completas exibidas nas páginas |

Após as correções, validação, build, checagem e Lighthouse voltaram a passar sem falhas.

---

## 10. Conteúdo e fontes

- **36 seções** de jornada, 6 por jornada.
- **28 marcos** na linha do tempo, com período, temas, contexto e fontes.
- **16 perfis** com trajetória, contribuições, contexto e fontes.
- **57 fontes** catalogadas, com instituição, autoria, data de publicação e data de acesso.
- **2 imagens**, ambas SVGs originais, com autor, licença, legenda e texto alternativo em `data/media.json`.

### Auditoria de URLs

```bat
python scripts\check_links.py
```

**Resultado:** 49 de 57 fontes acessíveis por automação.

As 8 fontes que bloquearam a automação foram:

- `src-unesco-gha` — conexão encerrada pelo host;
- `src-unesco-routes` — conexão encerrada pelo host;
- `src-smithsonian-nmafa` — HTTP 403;
- `src-ibge-censo2022` — HTTP 403;
- `src-ibge-educa-cor-raca` — HTTP 403;
- `src-ibge-quilombolas` — HTTP 403;
- `src-britishmuseum-benin` — HTTP 403;
- `src-britannica-pele` — HTTP 403.

Esses bloqueios são de automação, não necessariamente de acesso humano. As páginas do British Museum e da Britannica foram conferidas em cópias arquivadas (Wayback Machine); as demais foram conferidas por leitura manual ou por fonte institucional equivalente quando possível. A lista completa e a política de fontes estão em `docs/FONTES.md`.

---

## 11. O que **não** foi testado

Para evitar declarar cobertura inexistente:

- **Firefox, Safari e Edge** não foram abertos. A verificação de interface usou Chromium/Brave.
- **Leitor de tela real** (NVDA, JAWS, VoiceOver) não foi executado. A acessibilidade foi medida por Lighthouse, estrutura semântica e navegação por teclado.
- **`file://`** não foi aberto no navegador, porque a ferramenta de navegação aceita apenas HTTP/HTTPS. A compatibilidade é garantida por links explícitos para `index.html` e caminhos relativos, mas não foi inspecionada visualmente nesse modo.
- **Impressão em PDF** não foi gerada. As regras `@media print` existem, mas não foram conferidas em papel/PDF.
- **Performance** não foi benchmarkada: a ferramenta Lighthouse disponível não roda a categoria de performance.
- **Links externos** não foram validados de forma exaustiva por automação. Oito instituições bloquearam requisições; a conferência é manual e faz parte da revisão editorial.

---

## 12. Como repetir a verificação principal

```bat
python scripts\validate.py
python src\build.py
python scripts\check_site.py
```

Resultado esperado: validação sem erros, 30 páginas geradas e checagem sem links, âncoras ou assets quebrados.
