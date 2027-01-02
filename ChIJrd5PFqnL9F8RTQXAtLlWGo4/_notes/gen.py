import urllib.parse
ADDR="新潟県新潟市東区松島3丁目1-17"
MAP="https://www.google.com/maps?q="+urllib.parse.quote(ADDR)+"&output=embed"
IG="https://www.instagram.com/kuronekonoshippo2025.11/"
CC0=("CC0","https://creativecommons.org/publicdomain/zero/1.0/")
SA4=("CC BY-SA 4.0","https://creativecommons.org/licenses/by-sa/4.0/")
BY4=("CC BY 4.0","https://creativecommons.org/licenses/by/4.0/")
BY2=("CC BY 2.0","https://creativecommons.org/licenses/by/2.0/")
PD=("パブリックドメイン","https://creativecommons.org/publicdomain/mark/1.0/")
C=[
("Peachyeung316","A Plate of Croissants from The Haven of YMCA.jpg",SA4,"香港","https://commons.wikimedia.org/wiki/File:A_Plate_of_Croissants_from_The_Haven_of_YMCA.jpg"),
("Agelaia","Sourdough Bread Loaf.jpg",BY4,"不明","https://commons.wikimedia.org/wiki/File:Sourdough_Bread_Loaf.jpg"),
("Quer","Wheat stalks.jpg",CC0,"不明","https://commons.wikimedia.org/wiki/File:Wheat_stalks.jpg"),
("Magnussoder","Graham flour.jpg",SA4,"不明","https://commons.wikimedia.org/wiki/File:Graham_flour.jpg"),
("W.carter","Weatherworn top of wooden table.jpg",CC0,"スウェーデン","https://commons.wikimedia.org/wiki/File:Weatherworn_top_of_wooden_table.jpg"),
("Gageills","Risen bread dough",CC0,"不明","https://commons.wikimedia.org/wiki/File:Risen_bread_dough.jpg"),
("W.carter","One layer of cardamom buns on grate.jpg",CC0,"スウェーデン","https://commons.wikimedia.org/wiki/File:One_layer_of_cardamom_buns_on_grate.jpg"),
("sdnet01","Danish-butter-cookies-1032894.jpg",CC0,"不明","https://commons.wikimedia.org/wiki/File:Danish-butter-cookies-1032894.jpg"),
("Joy","milk bread",BY2,"アメリカ",None),
("Daniel Sone (NCI)","Basket of rolls",PD,"不明",None),
("Snufkin (StockSnap)","Cinnamon Roll",CC0,"不明",None),
("rawpixel","bread poppyseed",CC0,"不明",None),
("cocoparisienne","Baguette-246424",CC0,"不明",None),
("Foodie Girl (StockSnap)","Homemade Bread",CC0,"不明",None),
]
cl=""
for a,t,l,w,u in C:
    src=f' / <a href="{u}" target="_blank" rel="noopener">出典</a>' if u else ""
    cl+=f'<li>{a} / {t} / <a href="{l[1]}" target="_blank" rel="noopener">{l[0]}</a>(撮影地: {w}){src}</li>'
def fig(i,alt,cls=""): return f'<img src="images/{i}.jpg" alt="{alt}(イメージ)" loading="lazy">'
html=f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>くろ猫屋 くろねこのしっぽ|新潟市東区松島の猫雑貨店とパン</title>
<meta name="description" content="新潟市東区松島の雑貨店「くろ猫屋」と、その店内のパン「くろねこのしっぽ」のご案内。営業時間などは準備中。">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Kaisei+Opti:wght@700&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<style id="hp-sample-badge-style">
.hp-sample-badge{{position:fixed;top:0;right:0;z-index:1000;width:110px;height:110px;overflow:hidden;pointer-events:none}}
.hp-sample-badge::before{{content:"SAMPLE";position:absolute;top:22px;right:-34px;width:150px;padding:4px 0;background:#d62828;color:#fff;font:700 12px/1.4 Arial,sans-serif;letter-spacing:.18em;text-align:center;transform:rotate(45deg);box-shadow:0 2px 6px rgba(0,0,0,.35)}}
</style>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Bakery","name":"くろ猫屋 くろねこのしっぽ","address":{{"@type":"PostalAddress","addressCountry":"JP","postalCode":"950-0064","addressRegion":"新潟県","addressLocality":"新潟市東区","streetAddress":"松島3丁目1-17"}},"sameAs":["{IG}"]}}
</script>
<script id="hp-ga4" async src="https://www.googletagmanager.com/gtag/js?id=G-3LCSC9T3TY"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-3LCSC9T3TY');</script>
</head>
<body id="top">
<div class="hp-sample-badge" aria-hidden="true"></div>
<header class="top"><a class="logo" href="#top" aria-label="くろ猫屋 くろねこのしっぽ トップ"><b>くろ猫屋 くろねこのしっぽ</b><span>新潟市東区松島</span></a>
<nav aria-label="メインメニュー"><ul><li><a href="#top">トップ</a></li><li><a href="#menu">パン・雑貨</a></li><li><a href="#voice">口コミ</a></li><li><a href="#about">お店のこと</a></li><li><a href="#access">アクセス</a></li></ul></nav></header>
<main>
<section class="hero"><img src="images/croissants.jpg" alt="トレーに並んだ焼きたてのクロワッサン(イメージ)"><div class="heroin"><p class="k">新潟市東区松島 ・ 猫雑貨店のパン</p><h1>あなたの朝に、<br>ちょっとだけ「モフッ」と。<span class="eyes" aria-hidden="true"><i></i><i></i></span></h1><p class="lead">黒猫のしっぽのように、そっとそばに寄り添うパンを。猫雑貨とアンパンマンのおもちゃの店「くろ猫屋」の店内に、猫モチーフのパン屋「くろねこのしっぽ」があります。</p></div></section>

<section id="about" class="cream"><div class="in two"><div><p class="k">お店の由来・想い</p><h2>雑貨店の一角に、<br>しっぽのようなパン屋さん。</h2>
<p>「くろ猫屋」は2024年に始まった雑貨店です。アンパンマンのおもちゃと猫雑貨を扱っています。</p>
<p>その店内に、2025年11月1日、パンの店「くろねこのしっぽ」が仲間入りしました。名前のとおり、パンは猫がモチーフ。肉球のかたちや、しっぽのように長いパンなど、見ているだけで頬がゆるむ顔ぶれです。</p>
<p>Instagramのプロフィールには「あなたの朝に、ちょっとだけ『モフッ』と…」。いつもの朝が少しやさしくなる、そんなパンを目指しています。</p></div>
{fig("dough","ふくらんだパン生地")}</div>
<div class="in"><p class="note" style="margin-top:30px">朝のパンづくりのイメージ</p><div class="gal">{fig("wheat","小麦の穂")}{fig("flour","ボウルに入った粉")}{fig("planks","古びた木の板")}{fig("rolls","かごに入ったロールパン")}</div></div></section>

<section id="menu" class="plum"><div class="in"><p class="k">パン・雑貨</p><h2>猫のかたちのパンと、猫とおもちゃの雑貨。</h2>
<p>くろねこのしっぽのパンは、猫をモチーフにしたものが日替わりで並びます。店内のくろ猫屋では、アンパンマンのおもちゃや猫雑貨も見られます。</p>
<div class="cards">
<div class="card">{fig("milkbread","ふんわりしたパン")}<div><h3>肉球のクリームパン</h3><p>猫モチーフのクリームパン。価格: <span class="pending">準備中</span></p></div></div>
<div class="card">{fig("baguette","細長いパン")}<div><h3>ロングロングニャンソー</h3><p>猫モチーフのパンの一品。価格: <span class="pending">準備中</span></p></div></div>
<div class="card">{fig("cinnamon","お皿にのった渦巻き状のパン")}<div><h3>ぶどうにゃんカスタード</h3><p>猫モチーフのカスタードパン。価格: <span class="pending">準備中</span></p></div></div>
</div>
<p class="note" style="margin-top:14px">写真はフリー素材のイメージで、実際の商品ではありません。日替わりのため、その日のラインナップはInstagramでご確認ください。</p>
<div class="gal">{fig("sourdough","丸いパン")}{fig("cookies","バタークッキー")}{fig("buns","網にのった小さなパン")}{fig("poppy","ケシの実がのったパン")}{fig("rustic","青い布の上のパン")}</div></div></section>

<section id="voice" class="cream"><div class="in"><p class="k">口コミ</p><h2>こんな声が聞こえてきそうなお店です。</h2>
<p class="note">以下は店舗の雰囲気を伝えるための創作の例で、実際の声ではありません。</p>
<div class="voices">
<div class="voice"><span class="voice-sample-tag">イメージ例</span><p>猫の形のパンは、選ぶだけで楽しい時間になりました。子どもと一緒に「どれにする?」と話しながら選べるのがうれしいです。</p></div>
<div class="voice"><span class="voice-sample-tag">イメージ例</span><p>雑貨を眺めてからパンを選ぶ、ゆっくりした週末の寄り道に。猫好きの友人にも教えたくなるお店です。</p></div>
<div class="voice"><span class="voice-sample-tag">イメージ例</span><p>朝ごはん用にいくつか買って帰りました。見た目のかわいさに、食卓が少し明るくなりました。</p></div>
</div></div></section>

<section id="access"><div class="in"><p class="k">アクセス・ご案内</p><h2>くろ猫屋の店内でお待ちしています。</h2>
<table><tr><th>所在地</th><td>〒950-0064<br>{ADDR}</td></tr><tr><th>電話</th><td><span class="pending">準備中</span></td></tr><tr><th>営業時間</th><td><span class="pending">準備中</span></td></tr><tr><th>定休日</th><td><span class="pending">準備中</span></td></tr><tr><th>SNS</th><td><a href="{IG}" target="_blank" rel="noopener">Instagram @kuronekonoshippo2025.11</a></td></tr></table>
<p class="note">パンは週末・祝日を中心に営業しています。営業日・時間は変わることがあるため、最新情報はInstagramをご覧ください。</p>
<iframe title="地図" src="{MAP}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
<p style="margin-top:22px"><a class="btn" href="{IG}" target="_blank" rel="noopener">Instagramを見る</a></p></div></section>
</main>
<footer class="foot"><div class="in">
<div class="fn">くろ猫屋 くろねこのしっぽ</div>
<p>〒950-0064 {ADDR}<br>電話: 準備中<br>営業時間・定休日: 準備中<br><a href="{IG}" target="_blank" rel="noopener">Instagramを見る</a></p>
<div class="credits"><p>写真はフリー素材のイメージで、国外または撮影地不明のものです。新潟市や実際のお店の写真ではありません。縮小・切り抜きなどの加工をしています。</p><ul>{cl}</ul>
<p>ライセンスの詳細は <a href="https://creativecommons.org/" target="_blank" rel="noopener">creativecommons.org</a> をご覧ください。</p></div>
<p class="design">このサイトは制作側が作成した試作サンプルです。</p></div></footer>
<p class="hp-photo-note">写真はフリー素材のイメージです。実際の店内・商品の様子ではありません。実際の写真は貴店ご提供のものに差し替えます</p>
<p class="hp-ga-note" style="margin:0;padding:8px 12px 72px;text-align:center;font-size:12px;line-height:1.6;color:#555;background:#fff">このページは、閲覧状況の確認のためGoogleアナリティクス(Cookie)を使っています。</p>
</body>
</html>
'''
open("index.html","w",encoding="utf-8").write(html)
