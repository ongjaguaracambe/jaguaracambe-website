# Site Jaguaracambé

Site estático (HTML + CSS + JavaScript puro) — não precisa de instalação, build ou servidor especial.
Funciona no GitHub Pages, Netlify, Cloudflare Pages ou em qualquer hospedagem comum.

- **Títulos:** Bicyclette (Adobe Fonts / Typekit) · **Textos:** Inter (Google Fonts)
- Layout fluido: se adapta a qualquer largura de janela, do celular à TV.

## Estrutura

```
index.html                  Página inicial
educacao-ambiental.html     Projetos
sou-eu-pequi.html
avaliacao-sanitaria.html
monitoramento.html
canideos.html  felideos.html  mefitideos.html  mustelideos.html  procionideos.html   Espécies
verificar-imagens.html      Mostra quais imagens já foram colocadas (não aparece no menu)

css/style.css               Todo o visual (cores, tamanhos, espaçamentos)
js/layout.js                Menu, faixa do topo, rodapé e redes sociais (muda aqui = muda em todas as páginas)
js/site.js                  Comportamentos (menu no celular, carrossel, ampliar fotos, copiar Pix)
js/imagens.js               Lista de imagens esperadas (usada por verificar-imagens.html)

assets/img/                 AS IMAGENS (veja GUIA-DE-IMAGENS.md)
documentos/                 PDFs dos botões (termo de fomento, acordo, plano de trabalho)
```

## Colocar as imagens

Leia o **GUIA-DE-IMAGENS.md**. Resumo: cada imagem tem um nome e uma pasta fixos; é só salvar o arquivo lá,
com o nome certo, em `assets/img/`. Abra `verificar-imagens.html` para ver o que falta.

## Alterar textos, links e cores

| Quero mudar… | Onde |
|---|---|
| Itens do menu, redes sociais, chave Pix, texto da faixa do topo, texto do rodapé | `js/layout.js` |
| Um texto de uma página | o `.html` da página (abra num editor de texto e procure o trecho) |
| Links dos botões do Pequi (audiência, trailer, livro) | `sou-eu-pequi.html` — procure `data-link-pendente` e troque `href="#"` pelo endereço |
| Cores da marca | começo do `css/style.css` (bloco `:root`) |

## Ver o site no seu computador

Dê dois cliques em `index.html`. (As fontes só carregam com internet.)

## Publicar de graça no GitHub Pages

1. Crie um repositório no GitHub e envie todos os arquivos desta pasta (o conteúdo, não o .zip).
2. No repositório: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save**.
3. Em ~1 minuto o site fica em `https://SEU-USUARIO.github.io/NOME-DO-REPOSITORIO/`.
4. Domínio próprio (opcional): no mesmo menu, campo **Custom domain**.

> Se a fonte Bicyclette não aparecer depois de publicar, adicione o endereço do site (por exemplo `seu-usuario.github.io`)
> à lista de domínios do projeto de fontes no Adobe Fonts.

## Vídeos da Pequi
Coloque os vídeos em `assets/video/` com os nomes `pequi-01.mp4` e `pequi-02.mp4` (formato MP4, de preferência abaixo de 30 MB cada). Eles aparecem sozinhos na seção "Pequi em imagens" da página Sou eu, Pequi.

## Equipe
Nomes e cargos ficam no arquivo gerador (lista `TEAM`); peça a alteração aqui no chat. A foto de cada pessoa é `assets/img/home/equipe-01.jpg`, `equipe-02.jpg`… na ordem do carrossel.


## Idiomas (português, inglês e espanhol)

- Português: páginas na raiz (`index.html`, ...). Inglês: pasta `en/`. Espanhol: pasta `es/`.
- O seletor **PT | EN | ES** fica no cabeçalho; a escolha é lembrada no navegador.
- Visitantes com o navegador em inglês ou espanhol, na primeira visita à página inicial, são levados à versão do idioma deles.
- Como regenerar as páginas: veja `_ferramentas/LEIA-ME.md`.

## Publicação (Vercel)

O `vercel.json` já diz ao Vercel que isto é um site estático (sem build). Cada branch do GitHub ganha um endereço de teste.
