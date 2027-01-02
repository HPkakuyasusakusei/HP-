import io
cr=[("kakiage.jpg","Crispy golden tempura vegetable fritters, lightly seasoned and served fresh on a ceramic plate","Uttkrista Chhetri","CC0 1.0","https://wordpress.org/photos/photo/649697305a/","撮影地不明"),
("kisu.jpg","KISU no TEMPURA or Sillaginidae Sand Borer Tempura 2021","ウィロ太郎(WikiTaro)","CC0 1.0","https://commons.wikimedia.org/w/index.php?curid=110646258","日本とされる(詳細不明)"),
("saury-rice.jpg","Saury broiled with soy sauce and furikake atop sticky rice - Massachusetts","Daderot","CC0 1.0","https://commons.wikimedia.org/w/index.php?curid=115879273","米国"),
("grilled.jpg","Plated grilled fish (cropped)","pompi","CC0 1.0","https://commons.wikimedia.org/w/index.php?curid=77591625","撮影地不明"),
("misoshiru.jpg","Miso Soup 001","Ocdp","CC0 1.0","https://commons.wikimedia.org/wiki/File:Miso_Soup_001.jpg","撮影地不明"),
("gohan.jpg","A bowl of rice","Douglas Perkins","CC0 1.0","https://commons.wikimedia.org/wiki/File:A_bowl_of_rice.jpg","撮影地不明"),
("tea.jpg","Cup of tea at the Gorreana tea factory","Kritzolina","CC BY-SA 4.0","https://commons.wikimedia.org/wiki/File:Cup_of_tea_at_the_Gorreana_tea_factory.jpg","ポルトガル(アゾレス諸島)"),
("kaki.jpg","bull heart persimmons (Nov 2025)","Retired electrician","CC0 1.0","https://commons.wikimedia.org/wiki/Category:Persimmons","撮影地不明"),
("bamboo.jpg","2021 Sagano Bamboo forest in Arashiyama, Kyoto, Japan","Naokijp","CC BY-SA 4.0","https://commons.wikimedia.org/wiki/File:2021_Sagano_Bamboo_forest_in_Arashiyama,_Kyoto,_Japan.jpg","京都"),
("moriawase.jpg","A large platter of assorted sashimi (salmon, octopus, and other types of fish)","Alina Kakshapati","CC0 1.0","https://wordpress.org/photos/photo/31368aaf3d/","撮影地不明"),
("tatami.jpg","Nukata Center Japanese-style room","Asturio Cantabrio","CC BY-SA 4.0","https://commons.wikimedia.org/wiki/File:Nukata_Center_Japanese-style_room_ac.jpg","愛知県岡崎市(額田)"),
("sashimi-close.jpg","sashimi","sayo-ts","CC0 1.0","https://www.flickr.com/photos/(出典はFlickr、Commons経由)","撮影地不明"),
("sashimi-board.jpg","Sashimi 002","Ocdp","CC0 1.0","https://commons.wikimedia.org/wiki/File:Sashimi_002.jpg","撮影地不明")]
def lic(l): return "https://creativecommons.org/publicdomain/zero/1.0/" if l.startswith("CC0") else "https://creativecommons.org/licenses/by-sa/4.0/"
li="".join(f'<li>{t} / {a} / <a href="{lic(l)}" target="_blank" rel="noopener">{l}</a>(撮影地: {p})/ <a href="{u}" target="_blank" rel="noopener">出典</a></li>' for f,t,a,l,u,p in cr)
ADDR="新潟県新発田市諏訪町1丁目9-29 新発田ニューホテルプラザ 1階"
IG="https://www.instagram.com/wasousai.ichi"
import urllib.parse
mp="https://www.google.com/maps?q="+urllib.parse.quote("新潟県新発田市諏訪町1丁目9-29 ニュープラザホテル 1階")+"&output=embed"
P='<span class="pending">準備中</span>'
html=f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>和創彩いち|新発田駅近くの創作和食</title>
<meta name="description" content="新潟県新発田市諏訪町の創作和食「和創彩いち」のご案内。伝統の和食に、彩りをひとさじ。営業時間・メニュー・価格は準備中。">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;700&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<style id="hp-sample-badge-style">
.hp-sample-badge{{position:fixed;top:0;right:0;z-index:1000;width:110px;height:110px;overflow:hidden;pointer-events:none}}
.hp-sample-badge::before{{content:"SAMPLE";position:absolute;top:22px;right:-34px;width:150px;padding:4px 0;background:#d62828;color:#fff;font:700 12px/1.4 Arial,sans-serif;letter-spacing:.18em;text-align:center;transform:rotate(45deg);box-shadow:0 2px 6px rgba(0,0,0,.35)}}
</style>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Restaurant","name":"和創彩いち","servesCuisine":"創作和食","address":{{"@type":"PostalAddress","addressCountry":"JP","postalCode":"957-0055","addressRegion":"新潟県","addressLocality":"新発田市","streetAddress":"諏訪町1丁目9-29 新発田ニューホテルプラザ 1階"}},"sameAs":["{IG}"]}}
</script>
<script id="hp-ga4" async src="https://www.googletagmanager.com/gtag/js?id=G-3LCSC9T3TY"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-3LCSC9T3TY');</script>
</head>
<body id="top">
<div class="hp-sample-badge" aria-hidden="true"></div>
<header class="top"><a class="logo" href="#top" aria-label="和創彩いち トップ"><b>和創彩いち</b><span>新発田駅近くの創作和食</span></a>
<nav aria-label="メインメニュー"><ul><li><a href="#top">トップ</a></li><li><a href="#menu">お料理</a></li><li><a href="#voice">口コミ</a></li><li><a href="#about">お店のこと</a></li><li><a href="#access">アクセス</a></li></ul></nav></header>
<main>
<section class="hero"><div class="txt"><p class="k">新潟県新発田市・創作和食</p><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><h1>伝統の和に、<br>彩りをひとさじ。</h1><p class="lead">和創彩いちは、伝統的な和食に彩り豊かな感性を加えた料理をいただける、新発田駅近くの創作和食のお店です。</p></div>
<div class="pic"><img src="images/moriawase.jpg" alt="器に盛られたお造りの盛り合わせ(イメージ)"></div></section>

<section class="sec" id="about"><div class="in"><div class="two"><div><p class="eyebrow"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>ABOUT</p><h2>和を創り、彩る。<br>お店の想い。</h2>
<p>新発田駅から歩いて3分ほど、新発田ニューホテルプラザの1階にある創作和食のお店です。駅前という場所にありながら、落ち着いた空間で、旬の食材を使った料理をゆっくり味わえます。</p>
<p style="margin-top:12px">2024年1月に新発田市中央町で開店し、同年11月に現在の場所へ移転しました。ランチは彩りのよいプレートで、ご家族のお祝いやご会食にはコース料理でと、ふだんの食事から特別な日まで寄り添います。</p></div>
<img src="images/tatami.jpg" alt="畳敷きの和室(イメージ)" loading="lazy"></div>
<div class="strip"><img src="images/bamboo.jpg" alt="竹林の小道(イメージ)" loading="lazy"><img src="images/kaki.jpg" alt="熟した柿(イメージ)" loading="lazy"><img src="images/tea.jpg" alt="木のテーブルに置かれた白いカップのお茶(イメージ)" loading="lazy"><img src="images/gohan.jpg" alt="白いお椀に盛ったご飯(イメージ)" loading="lazy"></div></div></section>

<section class="sec alt" id="menu"><div class="in"><p class="eyebrow"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>MENU</p><h2>お料理のご案内</h2>
<p>ランチからコース料理まで、旬の食材を彩りよく仕立てた和食をご用意しています。</p>
<div class="menu">
<div class="dish"><img src="images/kakiage.jpg" alt="揚げ物の一皿(イメージ)" loading="lazy"><h3>いちランチプレート</h3><p>昼の定番プレート。デザートとコーヒーが付きます。</p><span class="price">価格 準備中</span></div>
<div class="dish"><img src="images/sashimi-board.jpg" alt="木の台に盛ったお造り(イメージ)" loading="lazy"><h3>旬を味わうコース料理</h3><p>お造り、焼き物、鍋物など。新潟ブランド牛も焼き物・鍋物でお楽しみいただけます。</p><span class="price">価格 準備中</span></div>
<div class="dish"><img src="images/misoshiru.jpg" alt="お味噌汁(イメージ)" loading="lazy"><h3>お祝い・ご会食</h3><p>お食い初めや記念日、各種ご宴会にご利用いただけます。</p><span class="price">価格 準備中</span></div></div>
<div class="strip"><img src="images/kisu.jpg" alt="白い皿に盛った天ぷら(イメージ)" loading="lazy"><img src="images/grilled.jpg" alt="皿に盛った焼き魚(イメージ)" loading="lazy"><img src="images/saury-rice.jpg" alt="ご飯の上にのった焼き魚(イメージ)" loading="lazy"><img src="images/sashimi-close.jpg" alt="お造りのアップ(イメージ)" loading="lazy"></div>
<p class="note">メニューの詳細・価格は準備中です。写真はフリー素材のイメージで、お店の料理そのものではありません。</p></div></section>

<section class="sec dk" id="voice"><div class="in"><p class="eyebrow"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>VOICE</p><h2>お客様の声(イメージ例)</h2>
<div class="voices">
<div class="voice"><span class="voice-sample-tag">イメージ例</span><p>お昼にプレートをいただきました。小鉢まで彩りがよく、最後のデザートとコーヒーまで楽しめました。</p></div>
<div class="voice"><span class="voice-sample-tag">イメージ例</span><p>家族のお祝いで利用しました。落ち着いた雰囲気で、ゆっくり会話しながら食事ができました。</p></div>
<div class="voice"><span class="voice-sample-tag">イメージ例</span><p>駅から歩いて行けるので、出張の合間にも立ち寄りやすく、和食でほっとできました。</p></div></div>
<p class="note">上記はホームページ案内用に作成したイメージ例で、実際のお客様の声ではありません。</p></div></section>

<section class="sec" id="access"><div class="in"><p class="eyebrow"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>ACCESS</p><h2>アクセス・ご案内</h2>
<table class="tt"><tr><th>所在地</th><td>〒957-0055<br>{ADDR}</td></tr><tr><th>最寄り駅</th><td>JR新発田駅から徒歩3分ほど</td></tr><tr><th>電話</th><td>{P}</td></tr><tr><th>営業時間</th><td>{P}</td></tr><tr><th>定休日</th><td>{P}</td></tr><tr><th>ご予約</th><td>{P}</td></tr><tr><th>SNS</th><td><a href="{IG}" target="_blank" rel="noopener">Instagram @wasousai.ichi</a></td></tr></table>
<div class="map"><iframe title="和創彩いちの地図" src="{mp}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="margin-top:18px"><a class="ig" href="{IG}" target="_blank" rel="noopener">Instagramで最新情報を見る</a></p>
<p class="note">営業時間・メニュー・価格は変更されることがあるため、掲載せず「準備中」としています。</p></div></section>
</main>
<footer class="foot"><div class="fn">和創彩いち</div>
<p>〒957-0055 {ADDR}<br>電話: 準備中<br>営業時間・定休日: 準備中<br><a href="{IG}" target="_blank" rel="noopener">Instagramを見る</a></p>
<div class="credits"><p>写真はフリー素材のイメージで、国内外・撮影地不明のものが混在します。実際のお店・料理の写真ではありません。縮小・切り抜きなどの加工をしています。</p><ul>{li}</ul><p>ライセンスの詳細は <a href="https://creativecommons.org/" target="_blank" rel="noopener">creativecommons.org</a> をご覧ください。</p></div>
<p style="margin-top:18px">このサイトは制作側が作成した試作サンプルです。</p></footer>
<div class="hp-photo-note">一部の写真はフリー素材のイメージです。実際の店内・料理写真は貴店ご提供のものに差し替えます</div>
<p class="hp-ga-note">このページは、閲覧状況の確認のためGoogleアナリティクス(Cookie)を使っています。</p>
</body></html>'''
open("index.html","w",encoding="utf-8").write(html)
