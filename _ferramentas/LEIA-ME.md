# Ferramentas do site (uso interno — não é publicado como página)

O site é feito de páginas HTML simples. As páginas em português são **geradas** por `build.py`, e as versões em
inglês (`en/`) e espanhol (`es/`) são geradas a partir delas por `i18n.py`.

```
python3 _ferramentas/build.py   # gera as páginas em português + guia de imagens
python3 _ferramentas/i18n.py    # gera en/ e es/ (precisa do pacote beautifulsoup4)
```

- Textos em português: dentro de `build.py`.
- Traduções: `traducoes.json` (a chave é o texto em português; basta incluir `"en"` e `"es"`). Se um texto novo não
  tiver tradução, o `i18n.py` avisa no final.
- Menu, rodapé e avisos (que são montados pelo navegador): `js/layout.js`, bloco `JACB_I18N`.
- Nomes da equipe: lista `TEAM` em `build.py` e lista `NAMES` em `i18n.py`.

Quem pede alterações pelo chat do Claude não precisa rodar nada: o Claude roda estes comandos e envia o resultado.
