# Bíblia em ordem cronológica

Plano de leitura da Bíblia em ordem cronológica em um ano, para usar no celular, tablet ou PC como aplicativo.

**Abrir:** https://texjunior.github.io/biblia-cronologica/

- 365 leituras (todos os dias) ou 260 (segunda a sexta), com quantidade parecida de versículos e sem cortar histórias.
- Marcação por trecho, por leitura e por capítulo; painel de livros completos, parciais e não lidos.
- Período histórico de cada texto e o que acontecia no mundo na mesma época.
- Leituras paralelas (Evangelhos, Reis/Crônicas, Salmos de Davi) e complementares (criação, profecias e cumprimento).
- Leituras para as datas do ano (Advento, Natal, Páscoa, Pentecostes, festas bíblicas).
- Texto bíblico dentro do app, em 4 versões guardadas no aparelho para ler sem internet.
- **Importar versão:** carregue um arquivo de Bíblia seu (JSON ou XML Zefania/OSIS); o texto fica só no aparelho, em IndexedDB, e nunca é enviado.
- Modo diurno/noturno, tamanho da letra, funciona sem internet.

O progresso fica salvo no próprio aparelho (use *Copiar backup* / *Restaurar* em Ajustes para levar a outro).

## Instalar como aplicativo
- **Android (Chrome):** menu ⋮ › Instalar app.
- **iPhone/iPad (Safari):** Compartilhar › Adicionar à Tela de Início.
- **PC (Chrome/Edge):** ícone de instalar na barra de endereço.

## Gerar de novo
`python build.py` monta `docs/` (site do GitHub Pages). A ordem cronológica e os paralelos ficam em `build.py`; a tela em `app.html`.
A contagem de versículos por capítulo vem de [bkuhl/bible-verse-counts-per-chapter](https://github.com/bkuhl/bible-verse-counts-per-chapter) e é baixada na hora do build.

## Textos bíblicos (pasta `docs/biblia/`)
Obtidos em [eBible.org](https://ebible.org) e convertidos para JSON (um arquivo por livro), sem alterar o texto:
- **Bíblia Livre** (`blivre`) — © 2018 Diego Santos, Mario Sérgio e Marco Teles. [CC BY 3.0 BR](https://creativecommons.org/licenses/by/3.0/br/).
- **Bíblia Portuguesa Mundial** (`bpm`) — domínio público.
- **Almeida 1911** (`arc1911`) — domínio público; texto digitado por [RomuloCSR](https://github.com/RomuloCSR/biblia-digital-almeida-1911-linux), mantida a ortografia de 1911 (só a marcação foi convertida).
- **Biblica® Open Nova Bíblia Viva 2007** (`nbv`) — © 2007, 2010 Biblica, Inc. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); os arquivos derivados seguem a mesma licença.
