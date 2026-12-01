# Sankofa 360 — Registro de decisões

Este documento registra decisões técnicas e editoriais com impacto duradouro. Cada entrada tem data, contexto, decisão e consequência.

---

## D-001 — Arquitetura estática com build em Python

**Data:** 26/11/2026
**Status:** aprovada

### Contexto

O Sankofa 360 é uma experiência expositiva com conteúdo curado, finito e conhecido antes da publicação. Não há dados de visitantes, contas, atividades, respostas, pontuação, progresso ou conteúdo gerado pelo usuário. Não há transações nem necessidade de consulta em tempo real.

### Decisão

Adotar a **Opção A — site estático com conteúdo estruturado**:

- Frontend em HTML5, CSS3 e JavaScript puro.
- Conteúdo em arquivos JSON versionáveis em `data/`.
- Python 3.13 + Jinja2 usados **somente na etapa de build e validação**.
- Saída em `dist/`, com todos os recursos locais.
- Nenhum backend, banco de dados ou API em execução.
- `run.bat` inicia um servidor HTTP local simples para a demonstração.

### Justificativa

1. **Escopo:** não existe funcionalidade que exija servidor. Introduzir FastAPI e SQLite seria atender à forma, não à necessidade.
2. **Confiabilidade:** no dia da apresentação escolar não há ambiente virtual, instalação ou banco para inicializar. Basta abrir o site.
3. **Offline:** após o build, o produto funciona sem internet.
4. **Foco:** o tempo disponível (2–3 h/dia por três semanas) rende mais em pesquisa, redação e revisão do que em infraestrutura.
5. **Auditabilidade:** conteúdo e fontes ficam em arquivos legíveis, o que facilita a revisão histórica exigida pelo projeto.

### O que se abre mão

- Consultas dinâmicas em banco: não são necessárias para este volume de conteúdo.
- API pública: não é requisito do produto.

### Consequência

O modelo de dados definido no plano é usado como **contrato de validação**, não como schema relacional. `scripts/validate.py` garante integridade referencial (fontes existentes, mídias creditadas, ordem única, ausência de placeholders) antes de qualquer renderização.

---

## D-002 — Público: Ensino Fundamental II e Ensino Médio

**Data:** 26/11/2026
**Status:** aprovada

### Decisão

Escrever para **ambos os segmentos**, com linguagem acessível e profundidade progressiva:

- Frases curtas e vocabulário explicado no primeiro uso.
- Glossário curto para termos históricos e sociológicos.
- Blocos de contexto expansíveis para quem quiser aprofundar.
- Nenhuma simplificação que distorça o conteúdo.

### Consequência

Cada seção terá um parágrafo de entrada legível no Fundamental II e camadas adicionais (contexto, debate historiográfico, fontes) para o Ensino Médio.

---

## D-003 — Sem coleta de dados, sem estado persistente

**Data:** 26/11/2026
**Status:** aprovada

### Decisão

O produto não usa `localStorage`, cookies, analytics, formulários, contas ou qualquer mecanismo que registre o comportamento do visitante. Filtros e estados de interface existem apenas em memória, durante a sessão.

### Consequência

Não há tabela, campo ou script de progresso. A privacidade é garantida por ausência de coleta, não por política de uso.

---

## D-004 — Política de imagens

**Data:** 26/11/2026
**Status:** aprovada

### Decisão

1. Nenhuma imagem entra sem licença identificada, crédito e legenda contextualizada.
2. Não usar imagens geradas por IA para representar pessoas reais ou eventos históricos.
3. Quando não houver imagem adequada, usar **prancha tipográfica original** (nome, datas, iniciais, padrão geométrico), em vez de imagem descontextualizada.
4. Imagens de pessoas escravizadas só entram com contexto histórico explícito e sem exploração visual da violência.
5. Símbolos Adinkra são desenhados como SVG original e sempre acompanhados de nome, origem, significado e fonte.

### Consequência

`data/media.json` é obrigatório para toda imagem e `validate.py` falha se faltar `alt`, `caption`, `author`, `license` ou `source_url`.

---

## D-005 — Diretriz desktop first (revisa D-002 e o plano)

**Data:** 26/11/2026
**Status:** aprovada
**Substitui:** requisitos de responsividade mobile do plano original

### Contexto

O Sankofa 360 será usado em sala de aula e em apresentações escolares, com computador ou notebook conectado a projetor. O esforço de desenvolvimento é limitado (2–3 h/dia por três semanas) e o valor pedagógico está no conteúdo, não na adaptação a telas pequenas.

### Decisão

Desenvolver **exclusivamente para desktop, notebook e projeção**:

- Resoluções de referência: **1366×768** e **1920×1080**.
- Layout adaptável a monitores diferentes, sem interface mobile dedicada.
- Navegação sempre visível no header, sem menu hambúrguer.
- Sem PWA, sem aplicativo mobile, sem otimizações para telas pequenas.

### Fora de escopo

- Interface específica para smartphones.
- Menu mobile colapsável.
- Alvos de toque de 44 px.
- Testes em 360×640 e 390×844.
- Service worker e instalação em dispositivos.

### Consequência

O tempo economizado vai para profundidade de conteúdo, revisão histórica e qualidade da apresentação. Abaixo de 1024 px o layout apenas reorganiza colunas para não quebrar — não é uma experiência mobile projetada.

A acessibilidade por teclado, o zoom e o contraste continuam obrigatórios.

