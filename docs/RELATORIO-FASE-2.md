# Relatório final — Fase 2

**Projeto:** Sankofa 360  
**Fase:** 2 — Expansão editorial  
**Data:** 30/11/2026  
**Status:** concluída; a Fase 3 **não** foi iniciada.

---

## 1. O que mudou

A Fase 1 permaneceu como base arquitetônica: HTML5, CSS3, JavaScript vanilla, build em Python + Jinja2, conteúdo em JSON, validação antes do build e saída estática em `dist/`. Não houve redesign, migração de framework, backend, banco de dados, serviço externo em tempo de execução, PWA ou trabalho mobile.

A Fase 2 ampliou a profundidade editorial:

- as seis jornadas passaram de 2 para 6 seções cada;
- a linha do tempo passou de 22 para 28 marcos;
- o catálogo de personalidades passou de 6 para 16 perfis;
- o catálogo de fontes passou de 37 para 57 fontes;
- uma fonte da Fase 1 foi corrigida (SciELO/Juliano Moreira);
- a ordem cronológica de 2023 na linha do tempo foi ajustada;
- README, `docs/TESTES.md` e `docs/FONTES.md` foram atualizados.

Nenhum quiz, questionário, exercício, avaliação, pontuação, ranking, gamificação, formulário, conta ou recurso de IA foi adicionado.

---

## 2. Contagens finais

| Item | Fase 1 | Fase 2 |
| --- | ---: | ---: |
| Jornadas | 6 | 6 |
| Seções editoriais | 12 | **36** (6 por jornada) |
| Marcos na linha do tempo | 22 | **28** |
| Personalidades | 6 | **16** |
| Fontes catalogadas | 37 | **57** |
| Páginas geradas | 20 | **30** |
| Imagens próprias | 2 | 2 (SVGs originais) |
| Links internos verificados | 512 | **789** |
| Assets verificados | 243 | **363** |

A linha do tempo tem 6 filtros: Todos, África, Brasil colonial, Império, República e Contemporâneo.

---

## 3. Conteúdo editorial adicionado

### 3.1 Seções por jornada

**Jornada 1 — Raízes e ancestralidade**

- Ifé: cidade, arte e realeza
- Timbuktu e o comércio do saber
- O Reino do Benim e os bronzes
- Como sabemos o que sabemos

**Jornada 2 — Memória, escravização e resistência**

- O cotidiano sob a escravização
- A Revolta dos Malês
- Quilombos: organização e memória
- Memória pública em disputa

**Jornada 3 — Abolição e luta por direitos**

- Luís Gama, advogado da liberdade
- Maria Firmina dos Reis, primeira romancista negra
- André Rebouças: engenharia e abolição
- A Frente Negra Brasileira

**Jornada 4 — Cultura, identidade e contribuições**

- Pixinguinha e o choro
- Clementina de Jesus: a voz da ancestralidade
- Grande Otelo: palco, cinema e comédia
- Samba de Roda: patrimônio do Recôncavo

**Jornada 5 — Racismo e sociedade contemporânea**

- O mito da democracia racial
- O Movimento Negro Unificado
- Interseccionalidade e feminismo negro
- Racismo é crime: a Lei nº 14.532/2023

**Jornada 6 — Reflexão e transformação**

- Beatriz Nascimento: quilombo como conceito
- Sueli Carneiro e o dispositivo de racialidade
- Antonieta de Barros: educação e política
- Reparação: o que está em jogo
- O que fica (seção de fechamento, mantida em último lugar)

### 3.2 Novos marcos

- Ifé: cidade e arte
- Revolta dos Malês (1835)
- Revolta da Chibata (1910)
- Frente Negra Brasileira (1931)
- Movimento Negro Unificado (1978)
- Lei nº 14.532/2023

### 3.3 Novos perfis

Luís Gama, Maria Firmina dos Reis, André Rebouças, Pixinguinha, Clementina de Jesus, Grande Otelo, Beatriz Nascimento, Sueli Carneiro, Antonieta de Barros e Pelé.

Os seis perfis da Fase 1 foram preservados: Zumbi dos Palmares, Carolina Maria de Jesus, Abdias do Nascimento, Juliano Moreira, Lélia Gonzalez e Milton Santos.

---

## 4. Fontes

### 4.1 Novas fontes (20)

- The Metropolitan Museum of Art — Ife
- The British Museum — Benin Bronzes
- UNESCO World Heritage Centre — Timbuktu
- UNESCO Intangible Cultural Heritage — Samba de Roda
- SciELO / Revista Brasileira de História — João José Reis (2023), malês
- SciELO / Tempo — Petrônio Domingues (2007), movimento negro e MNU
- SciELO / Revista Brasileira de Educação — Petrônio Domingues (2008), FNB
- SciELO / Novos Estudos CEBRAP — Rafael de Bivar Marquese (2006), escravidão
- Enciclopédia Itaú Cultural — Luiz Gama
- Enciclopédia Itaú Cultural — Maria Firmina dos Reis
- Enciclopédia Itaú Cultural — Beatriz Nascimento
- Enciclopédia Itaú Cultural — Pixinguinha
- Enciclopédia Itaú Cultural — Clementina de Jesus
- Enciclopédia Itaú Cultural — Grande Othelo
- UNICAMP — Sueli Carneiro
- Memória Política de Santa Catarina / ALESC — Antonieta de Barros
- Encyclopaedia Britannica — Pelé
- IDISABEL — André Rebouças
- Arquivo Nacional — Revolta da Chibata
- Presidência da República — Lei nº 14.532/2023

### 4.2 Correção de fonte

`src-scielo-juliano` estava com metadados errados. A referência correta é:

> Oda, A. M. G. R.; Dalgalarrondo, P. **Juliano Moreira: um psiquiatra negro frente ao racismo científico**. 2000.

URL corrigida: `https://www.scielo.br/j/rbp/a/wzF5QyZ7pVvVVF5VqRHwSHf/?lang=pt`.

### 4.3 Auditoria de URLs

- **49 de 57** fontes responderam à checagem automática.
- **8** bloquearam automação: `src-unesco-gha`, `src-unesco-routes`, `src-smithsonian-nmafa`, `src-ibge-censo2022`, `src-ibge-educa-cor-raca`, `src-ibge-quilombolas`, `src-britishmuseum-benin` e `src-britannica-pele`.
- British Museum e Britannica foram conferidas em cópias arquivadas (Wayback Machine).
- As demais fontes bloqueadas foram conferidas por leitura manual ou por fonte institucional equivalente quando possível.

A política de imagens foi mantida: nenhuma imagem de terceiros foi incorporada; os perfis usam placas tipográficas originais.

---

## 5. Arquivos modificados

**Conteúdo**

- `data/content_items.json` — 12 → 36 seções
- `data/timeline_events.json` — 22 → 28 marcos; ordem de 2023 ajustada
- `data/people.json` — 6 → 16 perfis
- `data/sources.json` — 37 → 57 fontes; correção da fonte Juliano Moreira

**Documentação**

- `README.md` — status, contagens, páginas, testes e limitações
- `docs/TESTES.md` — registro completo da Fase 2
- `docs/FONTES.md` — fontes incorporadas, correção e auditoria

**Saída gerada**

- `dist/` — 30 páginas regeradas pelo build

**Não modificados**

- `data/modules.json`
- `src/build.py`
- `src/templates/`
- `src/static/css/`
- `src/static/js/main.js`
- `data/media.json`

---

## 6. Testes executados

| Verificação | Comando / método | Resultado |
| --- | --- | --- |
| Validação de conteúdo | `python scripts\validate.py` | sem erros |
| Build estático | `python src\build.py` | 30 páginas |
| Integridade do site | `python scripts\check_site.py` | 789 links e 363 assets, sem erros |
| Varredura HTTP | requisição das 30 rotas | 30/30 com HTTP 200 e `<h1>` |
| Console | Chromium, 5 rotas representativas | 0 erros |
| Teclado — skip link | `Tab` + `Enter` | foco em `main#conteudo`, hash `#conteudo` |
| Teclado — filtro | foco + `Enter` em “Brasil colonial” | 3 de 28 marcos, `aria-pressed` correto |
| Linha do tempo — hash | abrir `#ev-2023` | marco aberto, topo a 108 px |
| Layout 1366×768 | viewport real emulado | `scrollWidth` 1351, sem rolagem horizontal |
| Layout 1920×1080 | viewport real emulado | `scrollWidth` 1905, sem rolagem horizontal |
| Lighthouse — Início | auditoria integrada | 1.0 / 1.0 / 1.0 |
| Lighthouse — Jornada | auditoria integrada | 1.0 / 1.0 / 1.0 |
| Lighthouse — Linha do tempo | auditoria integrada | 1.0 / 1.0 / 1.0 |
| Lighthouse — Personalidade | auditoria integrada | 1.0 / 1.0 / 1.0 |
| Lighthouse — Referências | auditoria integrada | 1.0 / 1.0 / 1.0 |
| Fontes externas | `python scripts\check_links.py` | 49/57 acessíveis por automação |

Em 1366×768 foram medidas sete rotas: Início, Jornada — Raízes, Linha do tempo, Personalidade — Beatriz Nascimento, Referências, Jornadas (índice) e Personalidades (índice). Em 1920×1080 foram medidas as cinco primeiras.

---

## 7. Problemas corrigidos

| Problema | Correção |
| --- | --- |
| Metadados errados de `src-scielo-juliano` | Título, autoria, ano e URL corrigidos para Oda & Dalgalarrondo (2000) |
| Luís Gama descrito como “fundador” do `Diabo Coxo` | Corrigido para “editou o `Diabo Coxo` (1864) e participou da criação de `Cabrião` e `Radical Paulistano`” |
| Frase ambígua sobre os 494 territórios quilombolas | Reescrita para distinguir 1.327.802 pessoas quilombolas de 167.202 residentes em 494 territórios delimitados |
| Ordem de 2023 na linha do tempo | `Lei nº 14.532/2023` (janeiro) passou a vir antes do feriado nacional (dezembro) |
| Antonieta de Barros descrita de forma mais ampla que a fonte | Ajustada para “primeira deputada estadual negra do Brasil” |
| “Entre os séculos XV e XIX” para os bronzes do Benim | Ajustado para “a partir do século XVI”, conforme a produção das placas |
| Datas de atualização das fontes Itaú Cultural | Preenchidas com as datas completas exibidas nas páginas |

---

## 8. Limitações restantes

- **Cobertura de navegadores:** a interface foi verificada em Chromium/Brave; Firefox, Safari e Edge não foram abertos.
- **Leitor de tela:** NVDA, JAWS e VoiceOver não foram executados. A acessibilidade foi medida por Lighthouse, estrutura semântica e teclado.
- **`file://`:** a compatibilidade é garantida por links explícitos e caminhos relativos, mas não foi inspecionada visualmente nesse modo.
- **Impressão:** as regras `@media print` existem, mas não foram conferidas em PDF/papel.
- **Performance:** a ferramenta Lighthouse disponível não executa a categoria de performance.
- **Links externos:** 8 fontes bloqueiam automação; a manutenção futura exige conferência manual periódica.
- **Profundidade:** o conteúdo é introdutório e não substitui a bibliografia indicada. Cada seção abre um tema, mas não o esgota.
- **Imagens:** não há retratos. A decisão preserva a licença e o contexto, mas limita a identificação visual das personalidades.

---

## 9. Pendências editoriais e históricas

1. **Datas e números com divergência entre fontes:** ano de nascimento de Maria Firmina (1822 em Itaú; há variantes), ano de nascimento de Clementina de Jesus (1902 em Itaú; há variantes), contagem de gols de Pelé (1.279 segundo Guinness/Britannica, com critérios distintos) e população de Palmares (tratada como “milhares”).
2. **Ifé e Benim:** aprofundar a história das cidades, das guildas e dos debates sobre restituição, evitando reduzir a arte africana à sua presença em museus europeus.
3. **Timbuktu:** ampliar a história dos manuscritos, das rotas transaarianas e das instituições de ensino, com atenção à preservação e aos conflitos recentes.
4. **Malês:** detalhar a composição social do levante, as lideranças e a repressão, com base em João José Reis e na historiografia específica.
5. **Frente Negra Brasileira e MNU:** explicitar debates internos, divisões e relações com o Estado, sem tratar nenhuma organização como bloco homogêneo.
6. **Interseccionalidade e feminismo negro:** distinguir a formulação de Kimberlé Crenshaw da apropriação brasileira e das elaborações de Lélia Gonzalez e Sueli Carneiro.
7. **Reparação:** apresentar os diferentes modelos (cotas, transferências, titulação, fundos, memória) e os argumentos contra e a favor, sem tratar o debate como consenso.
8. **Lei nº 14.532/2023:** acompanhar a aplicação judicial e os debates sobre efetividade da norma.
9. **Fontes bloqueadas:** registrar novas tentativas de acesso e, se possível, substituir por cópias institucionais estáveis ou DOI.
10. **Licenças de imagem:** se a Fase 3 previr retratos, mapear acervos com licença clara e metadados completos antes de qualquer uso.

---

## 10. Próximos passos propostos

1. **Revisão editorial externa** por historiador(a) e educador(a), com foco em precisão, linguagem e adequação ao público.
2. **Auditoria de acessibilidade com leitor de tela real** e testes em Firefox, Safari e Edge.
3. **Teste de impressão/PDF** das jornadas e da linha do tempo.
4. **Aprofundamento de dossiês** (Timbuktu, Malês, FNB, MNU, reparação) em uma eventual Fase 3.
5. **Política de imagens** para retratos licenciados, se houver aprovação editorial e orçamento.
6. **Manutenção de links** com revisão semestral das 57 fontes.
7. **Não iniciar a Fase 3 automaticamente.** Qualquer nova fase depende de aprovação explícita.

---

## 11. Conclusão

A Fase 2 cumpriu o objetivo de ampliar a profundidade sem reconstruir a base aprovada. O site passou de 20 para 30 páginas, de 12 para 36 seções, de 22 para 28 marcos, de 6 para 16 personalidades e de 37 para 57 fontes. A validação, o build, a checagem de integridade, a varredura HTTP, os testes de teclado, os filtros da linha do tempo, as medições em 1366×768 e 1920×1080 e as auditorias Lighthouse foram executados com sucesso.

As limitações e pendências acima são reais e devem orientar a próxima fase. A Fase 3 não foi iniciada.
