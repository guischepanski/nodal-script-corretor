# Landing page · Script de vendas para corretores

A pasta `site/` é o site completo. Para publicar:

1. Crie um repositório no GitHub e envie o conteúdo de `site/` para a raiz dele.
2. Na Vercel, clique em Add New › Project, escolha o repositório e clique em Deploy (sem configurar nada: é um site estático).
3. Depois de publicado, troque `/assets/og.jpg` em `og:image` pelo endereço completo (ex.: `https://seudominio.com.br/assets/og.jpg`) para a prévia aparecer certinha no WhatsApp.

Contagem regressiva: no final do `index.html`, preencha `PROMO_END` com a data de fim do preço de lançamento, por exemplo `"2026-12-15T23:59:00-03:00"`. Vazio, a página mostra só "por tempo limitado".
