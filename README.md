# Bíblia em ordem cronológica

Plano de leitura da Bíblia em ordem cronológica em um ano, para usar no celular, tablet ou PC como aplicativo.

**Abrir:** https://texjunior.github.io/biblia-cronologica/

- 365 leituras (todos os dias) ou 260 (segunda a sexta), com quantidade parecida de versículos e sem cortar histórias.
- Marcação por trecho, por leitura e por capítulo; painel de livros completos, parciais e não lidos.
- Período histórico de cada texto e o que acontecia no mundo na mesma época.
- Leituras paralelas (Evangelhos, Reis/Crônicas, Salmos de Davi) e complementares (criação, profecias e cumprimento).
- Leituras para as datas do ano (Advento, Natal, Páscoa, Pentecostes, festas bíblicas).
- **Importar versão:** carregue um módulo de Bíblia do MyBible (.SQLite3) ou um arquivo JSON/XML (Zefania/OSIS) seu; o texto fica só no aparelho, em IndexedDB, e nunca é enviado.
- Modo diurno/noturno, tamanho da letra, funciona sem internet.

O progresso fica salvo no próprio aparelho (use *Copiar backup* / *Restaurar* em Ajustes para levar a outro).

## Instalar como aplicativo
- **Android (Chrome):** menu ⋮ › Instalar app.
- **iPhone/iPad (Safari):** Compartilhar › Adicionar à Tela de Início.
- **PC (Chrome/Edge):** ícone de instalar na barra de endereço.

## Gerar de novo
`python build.py` monta `docs/` (site do GitHub Pages). A ordem cronológica e os paralelos ficam em `build.py`; a tela em `app.html`.
A contagem de versículos por capítulo vem de [bkuhl/bible-verse-counts-per-chapter](https://github.com/bkuhl/bible-verse-counts-per-chapter) e é baixada na hora do build.

A leitura de módulos .SQLite3 usa a biblioteca [sql.js](https://github.com/sql-js/sql.js) (MIT), em `docs/vendor/`.
