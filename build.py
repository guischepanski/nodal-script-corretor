"""Monta a pasta site/ (pronta para GitHub + Vercel) a partir de index.html."""
import os, shutil

DIR = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(DIR, "site")

src = open(os.path.join(DIR, "index.html")).read()
cut = src.index("</style>") + len("</style>")
head_extra = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#15181C">
<link rel="icon" type="image/svg+xml" href="assets/nodal-simbolo.svg">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="Script de vendas para corretores de imóveis · Nodal">
<meta property="og:description" content="Mais de 60 mensagens prontas para o WhatsApp. De R$ 47,99 por R$ 14,99 no lançamento.">
<meta property="og:image" content="/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}[hidden]{display:none!important}</style>
"""
doc = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n' + head_extra + src[:cut] + '\n</head>\n<body>\n' + src[cut:] + '\n</body>\n</html>\n')

os.makedirs(SITE, exist_ok=True)
open(os.path.join(SITE, "index.html"), "w").write(doc)
dst = os.path.join(SITE, "assets")
if os.path.exists(dst):
    shutil.rmtree(dst)
shutil.copytree(os.path.join(DIR, "assets"), dst)
open(os.path.join(SITE, "vercel.json"), "w").write('{\n  "cleanUrls": true,\n  "trailingSlash": false\n}\n')
print("site/ pronto")
