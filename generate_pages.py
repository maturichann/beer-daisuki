#!/usr/bin/env python3
"""Beer site page generator - 19 pages"""

import os

OUTPUT_DIR = "/Users/sakaitaichi/Desktop/beer-site"

HEADER = '''  <header class="header">
    <div class="header-top">日本全国のクラフトビール情報をお届けします</div>
    <div class="header-main">
      <a href="index.html" class="logo"><span class="logo-icon">🍺</span><div><div class="logo-text">地ビール大好き</div><div class="logo-sub">CRAFT BEER JAPAN</div></div></a>
      <nav class="nav"><a href="index.html#region">地域別検索</a><a href="index.html#events">イベント情報</a><a href="index.html#homebrew">手作りビール</a><a href="index.html#knowledge">ビールを学ぶ</a></nav>
      <button class="hamburger" onclick="document.querySelector('.mobile-nav').style.display=document.querySelector('.mobile-nav').style.display==='flex'?'none':'flex'">☰</button>
    </div>
    <div class="mobile-nav"><a href="index.html#region">地域別検索</a><a href="index.html#events">イベント情報</a><a href="index.html#homebrew">手作りビール</a></div>
  </header>'''

FOOTER = '''  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <h3>🍺 地ビール大好き</h3>
          <p>日本全国の地ビール（クラフトビール）情報サイト。<br>地域別で地ビールを紹介しています。</p>
        </div>
        <div>
          <h4>メニュー</h4>
          <ul class="footer-links">
            <li><a href="index.html">トップページ</a></li>
            <li><a href="index.html#region">地域別検索</a></li>
            <li><a href="index.html#events">イベント情報</a></li>
          </ul>
        </div>
        <div>
          <h4>ビールを学ぶ</h4>
          <ul class="footer-links">
            <li><a href="type.html">ビールの種類</a></li>
            <li><a href="brew.html">ビールの造り方</a></li>
            <li><a href="toku-beer.html">お得にビール</a></li>
            <li><a href="info.html">ご覧になる前に</a></li>
          </ul>
        </div>
        <div>
          <h4>地域から探す</h4>
          <ul class="footer-links">
            <li><a href="00.html">北海道</a></li>
            <li><a href="index.html#region">東北・関東</a></li>
            <li><a href="index.html#region">信越・東海</a></li>
            <li><a href="index.html#region">近畿・中国</a></li>
            <li><a href="index.html#region">四国・九州</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        &copy; 2012-2025 クラフトビール / CRAFT BEER All Rights Reserved.
      </div>
    </div>
  </footer>'''

SCRIPT = '''  <script>
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) { entry.target.classList.add('visible'); observer.unobserve(entry.target); }
      });
    }, { threshold: 0.1 });
    document.querySelectorAll('.anim').forEach(el => observer.observe(el));
  </script>'''


def make_page(title, body_content):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | 地ビール大好き</title>
  <link rel="stylesheet" href="common.css">
</head>
<body>
{HEADER}

{body_content}

{FOOTER}
{SCRIPT}
</body>
</html>'''


def brewery_page(name, company, pref, pref_html, pref_label, address, tel, website_html, visit, pub, description, images, beer_types):
    """Generate a brewery detail page."""
    # Build images HTML
    imgs = ""
    for img_src, img_alt in images:
        imgs += f'        <img src="{img_src}" alt="{img_alt}">\n'

    # Build beer types HTML
    beers = ""
    if beer_types:
        beers = '        <div class="beer-types">\n          <h3>ビールの種類</h3>\n'
        for bname, bdesc in beer_types:
            if bdesc.strip():
                beers += f'          <div class="beer-item"><dt>{bname}</dt><dd>{bdesc}</dd></div>\n'
            else:
                beers += f'          <div class="beer-item"><dt>{bname}</dt></div>\n'
        beers += '        </div>\n'

    body = f'''  <div class="page-header">
    <p class="section-label">BREWERY</p>
    <h1>{name}</h1>
    <p>{pref_label}のクラフトビール</p>
  </div>

  <div class="container"><div class="breadcrumb"><a href="index.html">トップ</a> ＞ <a href="{pref_html}">{pref_label}</a> ＞ {name}</div></div>

  <section>
    <div class="container">
      <div class="brewery-detail anim">
        <div class="brewery-detail-header">
          <h2>{name}</h2>
          <p class="sub">{company}</p>
        </div>
        <div class="brewery-detail-body">
          <div class="info-grid">
            <span class="info-label">住所</span><span class="info-value">{address}</span>
            <span class="info-label">電話番号</span><span class="info-value">{tel}</span>
            <span class="info-label">Webサイト</span><span class="info-value">{website_html}</span>
            <span class="info-label">醸造所見学</span><span class="info-value">{visit}</span>
            <span class="info-label">ブルワリーパブ</span><span class="info-value">{pub}</span>
          </div>
          <div class="description">
            <p>{description}</p>
          </div>
{beers}        </div>
        <div class="brewery-gallery">
{imgs}        </div>
      </div>
    </div>
  </section>'''
    return make_page(name, body)


def content_page(title, label, breadcrumb_name, body_html):
    body = f'''  <div class="page-header">
    <p class="section-label">{label}</p>
    <h1>{title}</h1>
  </div>

  <div class="container"><div class="breadcrumb"><a href="index.html">トップ</a> ＞ {breadcrumb_name}</div></div>

  <section>
    <div class="container">
      <div class="content-page anim">
{body_html}
      </div>
    </div>
  </section>'''
    return make_page(title, body)


# ============ BREWERY DATA ============

breweries = {
    "244.html": {
        "name": "PARADISE BEER FACTORY（パラダイスビアファクトリー）",
        "company": "paradise beer factory（鹿嶋パラダイス）",
        "pref": "茨城", "pref_html": "24.html", "pref_label": "茨城",
        "address": "〒314-0031 茨城県鹿嶋市宮中1-5-1",
        "tel": "0299-77-8745",
        "website_html": '<a href="https://paradisebeer.jp/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ）",
        "description": "鹿嶋パラダイスビールは、約2,000年の歴史のある鹿嶋神社の御神水を仕込み水に使用した地ビールです。運営母体である鹿嶋パラダイスは、無肥料・無農薬の自然栽培で育てた安心野菜・加工品を作り出しています。完全自家栽培原料ビールを目指して日々奮闘中です。",
        "images": [
            ("images/24/244.jpg", "パラダイスビアファクトリー"),
            ("images/24/244-a.jpg", "パラダイスビアファクトリーの地ビール各種"),
            ("images/24/244-b.jpg", "パラダイスビアファクトリーのグラスビール"),
            ("images/24/244-c.jpg", "パラダイスビアファクトリーの盛り合わせ"),
            ("images/24/244-d.jpg", "パラダイスビアファクトリーのピザ"),
        ],
        "beer_types": [],
    },
    "501.html": {
        "name": "道頓堀地ビール",
        "company": "道頓堀麦酒醸造株式会社",
        "pref": "大阪", "pref_html": "50.html", "pref_label": "大阪",
        "address": "〒542-0071 大阪府大阪市中央区道頓堀1-9-19（松竹座）地下2階<br>四季自然喰処たちばな 道頓堀本店",
        "tel": "06-6211-5828",
        "website_html": '<a href="http://www.tcbn.co.jp/beer/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ）",
        "description": "大阪ミナミ・道頓堀「松竹座」の地下2階に居酒屋兼醸造所があります。松竹座の建物の両サイドからエレベーターで地下へ降りることが出来ます。店内に入るとすぐ横にガラスを隔ててタンクがあり、存在感たっぷりです。夕方までであれば電気がついており、仕込みの様子などが見えるそうです。道頓堀ビールは道頓堀本店以外にもロビンフッドなど同じ系列の居酒屋さんでもいただけます。",
        "images": [
            ("images/50/501.jpg", "道頓堀地ビール"),
            ("images/50/501-a.jpg", "道頓堀ビール"),
            ("images/50/501-b.jpg", "道頓堀ビール"),
            ("images/50/501-c.jpg", "道頓堀ビール"),
            ("images/50/501-d.jpg", "道頓堀ビール"),
            ("images/50/501-e.jpg", "道頓堀ビール"),
            ("images/50/501-f.jpg", "道頓堀ビール"),
        ],
        "beer_types": [
            ("ケルシュ", "麦芽100％の和食にあうビールを！をテーマにドイツ・ケルン地方のビール製法で製造されています。ゴールドで綺麗な色合いで、フルーティーな香り、スッキリ飲めるビールです。"),
            ("アルト", "ドイツのデュッセルドルフ地方のビール製法で造られたビールです。少し赤みがあり、まろやかな口当たり、苦みの少し効いた濃口なビールです。"),
            ("限定ビール", "季節限定ビールあり。HPで確認して下さい。"),
        ],
    },
    "506.html": {
        "name": "マルカ（MARCA）",
        "company": "合同会社Marca（マルカ）",
        "pref": "大阪", "pref_html": "50.html", "pref_label": "大阪",
        "address": "〒550-0014 大阪市西区北堀江3-7-28 1F",
        "tel": "06-6710-9487",
        "website_html": '<a href="http://beermarca.com/" target="_blank">Marca Cafe &amp; Beer Factory</a>',
        "visit": "−",
        "pub": "醸造所に同じ",
        "description": "",
        "images": [
            ("images/50/506.jpg", "マルカ"),
            ("images/50/506-a.jpg", "マルカビール 外観"),
            ("images/50/506-b.jpg", "マルカビール 店内"),
            ("images/50/506-c.jpg", "マルカビール ビールタンク"),
        ],
        "beer_types": [
            ("ペールエール", ""), ("セゾン", ""), ("IPA", ""),
            ("ブラウンエール", ""), ("ブラックIPA", ""), ("ベルジャンホワイト", ""),
        ],
    },
    "507.html": {
        "name": "Brewpub Tetard Vallee（テタールヴァレ）",
        "company": "テタールヴァレ",
        "pref": "大阪", "pref_html": "50.html", "pref_label": "大阪",
        "address": "〒540-0021 大阪市中央区大手通1-1-2",
        "tel": "06-6809-5229",
        "website_html": '<a href="http://brewpubtv.com/" target="_blank">公式サイト</a>',
        "visit": "店内から見えています",
        "pub": "有り（醸造所と同じ）",
        "description": "木目調の雰囲気ある店内の奥にはビールの醸造タンクが存在感をだしています。各線「天満橋」駅、「谷町四丁目」駅から数分です。",
        "images": [
            ("images/50/507.jpg", "テタールヴァレ"),
            ("images/50/507-a.jpg", "テタールヴァレの外観"),
            ("images/50/507-b.jpg", "テタールヴァレのテーブル"),
            ("images/50/507-c.jpg", "テタールヴァレのカウンター"),
            ("images/50/507-d.jpg", "テタールヴァレの丸テーブル"),
        ],
        "beer_types": [
            ("チョコレートポーター", ""), ("イングリッシュペールエール", ""),
            ("セゾンドホップ", ""), ("ベルンシュタインヴァイツェン", ""),
        ],
    },
    "514.html": {
        "name": "あわぢびーる",
        "company": "あわぢびーる工房",
        "pref": "兵庫", "pref_html": "51.html", "pref_label": "兵庫",
        "address": "〒656-2131 兵庫県淡路市浦1022-2",
        "tel": "0799-74-0339",
        "website_html": '<a href="http://awajibrewery.com/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "",
        "description": "平成29年8月6日から新デザインパッケージで発売開始！",
        "images": [
            ("images/51/514-a.jpg", "あわじびーる"),
            ("images/51/514.jpg", "あわじびーるの種類"),
            ("images/51/514-b.jpg", "あわじびーる グラスで"),
            ("images/51/514-c.jpg", "あわじびーる 周年記念ラベル"),
        ],
        "beer_types": [
            ("ピルスナー", "最もポピュラーで飲みやすいビール！喉ごし爽快にいただけます。"),
            ("ヴァイツェン", "小麦麦芽を使用し専用酵母でフルーティーな香りを強調したビールです。2種類のアロマホップで清涼感のあり、白みのある仕上がりです。"),
            ("レッドエール", "柑橘系のホップを使用しカラメル麦芽をじっくり煮込み、コクと香りを引き出したエールです。爽やかな柑橘の香りはキリッとシャープで、アルコール度数はやや高め。"),
            ("アルト", "カラメル麦芽を大量に使用して製造されたビールです。フレンチやイタリアンとの相性良し。香ばしさとコク、苦みを楽しめます。"),
            ("淡路米仕込みピルスナー", "温暖で太陽の恵みをふんだんに浴びた淡路島産「キヌヒカリ」を使用した自信作です。ほのかなお米の香りと甘みを感じられる、苦みの少ないライトなのどごし。平成25年度の五つ星ひょうごに選定。"),
            ("島レモン", "フレーバービアスタイル。「ヴァイツェン」をベースとし、淡路島平岡農園産の『アレンユーレカレモン』の香りの良いレモンピールのみを使用。レモンの酸味、ヴァイツェン特有のフルーティーな口当たりが特徴。平成28年度「五つ星ひょうご」選定。"),
        ],
    },
    "521.html": {
        "name": "丹後クラフトビール（丹後地ビール）",
        "company": "道の駅 丹後王国「食のみやこ」",
        "pref": "京都", "pref_html": "52.html", "pref_label": "京都",
        "address": "〒627-0133 京都府京丹後市弥栄町鳥取123",
        "tel": "0772-65-4193",
        "website_html": '<a href="https://tango-kingdom.com/" target="_blank">丹後王国「食のみやこ」</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ「七姫殿」）",
        "description": "丹後クラフトビールは、西日本でも大規模な道の駅「丹後王国食のみやこ」内で醸造されているクラフトビールです。甲子園約8個分もの敷地では、海産物が楽しいマルシェスペース、石釜ピザなどが注目のイタリアンレストラン、ZIPLINE（ジップライン）、季節のイベントなど盛りだくさんです。ビールを飲むなら海鮮料理や自家製ソーセージと一緒にいただきましょう。TAPで飲むなら「七姫殿」で、お土産・持ち帰り用ビールは「丹後匠庵」で7種のボトル丹後クラフトビールを販売しています。",
        "images": [
            ("images/52/521.jpg", "丹後クラフトビール"),
            ("images/52/521-a.jpg", "丹後クラフトビール瓶7種"),
            ("images/52/521-b.jpg", "丹後クラフトビールの味の分布図"),
        ],
        "beer_types": [
            ("スモーク ラオホタイプ", "心地よい苦みとスモーキーな香り。5種類の麦芽をブレンドし、心地よい苦みとスモーキーな香りが口の中に広がります。"),
            ("ピルスナー", "ホップの上品な香と爽快な味わい。香り高いチェコのホップを使用したボヘミアンスタイルです。苦みもやや控えめで香りとまろやかさが特徴。"),
            ("アンバーエール", "芳醇・濃厚な味わいと香。オリジナルブレンドで、モルトの香が強いのが特徴です。口当たりもまろやか。"),
            ("ロンドンエール", "軽快な苦みとフルーティな香り。英国産の麦芽とホップを使用したペールエール。和食に合うビールです。"),
            ("マイスター", "副原料で丹後産コシヒカリを使用。まろやかな口当たりとすっきりクリアな味わい。最初の一杯におすすめ。"),
            ("ヴァイツェン", "さわやかな香とフルーティな香り。苦味が少ないので苦味が苦手な方でも美味しく飲めます。"),
            ("メルツェン", "ドイツ語で3月の意味。丹後クラフトビールのメルツェンはモルトの香ばしさとすっきりさが味わえます。"),
        ],
    },
    "530.html": {
        "name": "長浜浪漫ビール",
        "company": "長浜浪漫ビール",
        "pref": "滋賀", "pref_html": "53.html", "pref_label": "滋賀",
        "address": "〒526-0056 滋賀県長浜市朝日町14-1",
        "tel": "0749-63-4300",
        "website_html": '<a href="http://www.romanbeer.com/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ）",
        "description": "",
        "images": [
            ("images/53/530.jpg", "長浜浪漫ビール飲みくらべ"),
            ("images/53/530-a.jpg", "長浜浪漫ビール"),
            ("images/53/530-b.jpg", "長浜浪漫ビール"),
            ("images/53/530-c.jpg", "長浜浪漫ビール"),
            ("images/53/530-d.jpg", "長浜浪漫ビール"),
            ("images/53/530-e.jpg", "長浜浪漫ビール"),
            ("images/53/530-f.jpg", "長浜浪漫ビール"),
        ],
        "beer_types": [
            ("長浜エール", "創業以来、1番人気のビール。ホップの苦みとフルーティーな香りがマッチしてます。"),
            ("淡海ピルスナー", "チェコのビルゼン発祥のビール。黄金色で雪のようなきめ細かい泡が特徴です。"),
            ("伊吹バイツェン", "ドイツで親しまれているビール。小麦を使用しているのでやわらかい酸味が美味い。"),
            ("黒壁スタウト", "真っ黒な黒いビール。芳醇でスモーキーな香りを楽しめます。"),
            ("長浜IPAスペシャル", "グレープフルーツとシトラスの香りとホップの鮮烈な苦味が楽しめます。"),
        ],
    },
    "551.html": {
        "name": "ナギサビール",
        "company": "ナギサビール",
        "pref": "和歌山", "pref_html": "55.html", "pref_label": "和歌山",
        "address": "〒649-2211 和歌山県西牟婁郡白浜町2927-220",
        "tel": "050-3820-8958",
        "website_html": '<a href="http://www.nagisa.co.jp/" target="_blank">公式サイト</a>',
        "visit": "可能",
        "pub": "有り（Webサイト参照）",
        "description": "ナギサビールは、2015年11月18日新工場に移転しています。旧工場と比べ約3倍年間200klが製造可能となっています。定番ビールの他、新スタイル、季節限定ビール、和歌山ならではのビールの製造を順次リリースしていくそうです。新工場では持ち帰りはもちろん、注ぎたてビールがいただけます。近くにはナギサビール直営店「BARLEY（バーリィ）」もあり、食事と地ビールが楽しめます。",
        "images": [
            ("images/55/551-a.jpg", "ナギサビール 外観"),
            ("images/55/551-b.jpg", "ナギサビール カウンター"),
            ("images/55/551-c.jpg", "ナギサビール ビール販売"),
            ("images/55/551-d.jpg", "ナギサビール ビールタンク1"),
            ("images/55/551-e.jpg", "ナギサビール ビールタンク2"),
            ("images/55/551-f.jpg", "ナギサビール 樽と麦芽"),
            ("images/55/551-z.jpg", "ナギサビール"),
        ],
        "beer_types": [
            ("アメリカンウィート", "世界最高級のアロマホップ、チェコのザーツを使用した小麦麦芽を少し入れたスパイシーな仕上がりのビール。海に合います。"),
            ("ペールエール", "フローラルな香りのするアメリカンペールエール。5種類の麦芽と4種類のホップをバランスよく配合した、飲みごたえ、コクのある贅沢ビールです。"),
            ("限定ビール", "Webサイトでご確認下さい。"),
        ],
    },
    "554.html": {
        "name": "Voyager Brewing（ボイジャーブルーイング）",
        "company": "Voyager Brewing（ボイジャーブルーイング）",
        "pref": "和歌山", "pref_html": "55.html", "pref_label": "和歌山",
        "address": "〒646-0061 和歌山県田辺市上の山1丁目9-20",
        "tel": "0739-34-3305",
        "website_html": '<a href="http://www.voyagerbrewing.co.jp/" target="_blank">公式サイト</a>',
        "visit": "可能",
        "pub": "有り",
        "description": "",
        "images": [
            ("images/55/554.jpg", "ボイジャーブルーイング"),
            ("images/55/554-a.jpg", "ボイジャーブルーイングのビール工場"),
            ("images/55/554-b.jpg", "ボイジャーブルーイングのビールタンク"),
            ("images/55/554-c.jpg", "ボイジャーブルーイングのビールタンク2"),
            ("images/55/554-d.jpg", "ボイジャーブルーイングの瓶つめ"),
            ("images/55/554-e.jpg", "ボイジャーブルーイングのカウンター1"),
            ("images/55/554-f.jpg", "ボイジャーブルーイングのカウンター2"),
            ("images/55/554-g.jpg", "ボイジャーブルーイングの店内"),
            ("images/55/554-h.jpg", "ボイジャーブルーイングのカウンター3"),
        ],
        "beer_types": [
            ("COPPER（コパー）", ""),
            ("GOLD（ゴールド）", ""),
            ("IPA（アイピーエー）", ""),
        ],
    },
    "611.html": {
        "name": "石見麦酒",
        "company": "株式会社石見麦酒",
        "pref": "島根", "pref_html": "61.html", "pref_label": "島根",
        "address": "島根県江津市黒松町1069-114",
        "tel": "0855-25-5740",
        "website_html": '<a href="http://www.iwami-bakushu.com/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "",
        "description": "",
        "images": [
            ("images/61/611.jpg", "石見麦酒"),
        ],
        "beer_types": [
            ("ベルジャンホワイト301", "江津市桜江町で自然栽培された大麦と創業100年以上の老舗麹屋が作る麹を丸ごと仕込み、香りづけには柚子の皮を使っています。白く濁った麦酒は、自然のままの無濾過の証。爽やかな香りとまろやかな口あたりを愉しむビールです。"),
            ("ベルジャンホワイト307", "自然栽培された大麦と、創業100年以上の老舗の糀屋がつくる糀をまるごと仕込み、香り付けには有機栽培のレモンの皮と山椒を使っています。"),
            ("アメリカンペールエール520", "コクを意識してブレンドした麦芽にレモンピールとホップを数回に分けて加えることで、爽やかな苦味とコクがある飲みごたえのある味に仕上げています。一口飲むと柑橘系の華やかな香りが口の中に広がります。"),
            ("セゾン744", "厳選してブレンドした3種類の麦芽に米を加えることですっきりとした味わいに仕上げています。柚子の皮を香りづけに使うことで、華やかな香りとキレがうまれます。"),
            ("747", "厳選してブレンドした麦芽に米を加えることで、すっきりとした味わいに仕上げています。有機栽培のレモンの皮を香り付けに使うことで、華やかな香りとキレが生まれます。"),
            ("セッションIPA151", "津和野産のシークワーサーと萩産の夏みかんの皮とアロマホップをふんだんに使った、しっかりとした苦みのあるお酒です。爽やかな柑橘や華やかな南国のフルーツのような香りが口の中に広がります。"),
            ("スタウト960", "麦芽と、自然栽培された大麦をブレンドし、ドライで飲みやすいスタウトに仕上げました。低温で抽出したコーヒーを加えることで、フルーティーな香りとすっきりとした後味を演出します。"),
        ],
    },
    "621.html": {
        "name": "吉備土手下麦酒",
        "company": "吉備土手下麦酒醸造所",
        "pref": "岡山", "pref_html": "62.html", "pref_label": "岡山",
        "address": "〒700-0803 岡山県岡山市北方4-2-18",
        "tel": "086-235-5712",
        "website_html": '<a href="http://kibidote.jp/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ）",
        "description": "",
        "images": [
            ("images/62/621.jpg", "吉備土手下麦酒 ビール"),
            ("images/62/621-a.jpg", "吉備土手下麦酒醸造所 外観1"),
            ("images/62/621-b.jpg", "吉備土手下麦酒醸造所 外観2"),
            ("images/62/621-c.jpg", "吉備土手下麦酒醸造所 店内1"),
            ("images/62/621-d.jpg", "吉備土手下麦酒醸造所 ビールタンク"),
            ("images/62/621-e.jpg", "吉備土手下麦酒醸造所 店内2"),
            ("images/62/621-f.jpg", "吉備土手下麦酒醸造所 地ビール"),
        ],
        "beer_types": [
            ("御崎ミディアム", "イングランドペールエール。味わいしっかりで甘みとうまみのバランスの良さが持ち味です。"),
            ("天計ヘヴィー", "ストロングエール。原料を惜しみなく使い、長期熟成でコクと旨味を表現しています。"),
            ("香りの麦", "カスケードホップを使用。ハーブのような爽やかな香りで飲めるビールです。"),
            ("ちゃいろのエール", "ブラウンエール。黒ビールの原料をブレンドすることで、ロースト香が加わり旨味を増しているビールです。"),
            ("縁", "苦みのビター。ラベルの「縁」は吉備土手下近隣の法龍寺の御住職が書いたそうです。"),
            ("吉備の烏", "スタウト。香ばしい香りのフレーバー黒麦酒です。"),
            ("北方村", "麦の糖質のみで果実酒のような甘味を表現。アルコール9％と高めの仕上がりです。"),
            ("小麦の麦酒", "ヴァイツェン。ほのかにバナナの香りを漂わせ、強めの泡が特徴のビールです。"),
            ("瀬戸の憂鬱", "瀬戸内海をイメージ。珍しい青色でクチナシで色づけ、フルーティーでさっぱりなビールです。"),
            ("真紅な恋心", "赤ワインによく使われるカベルネソーヴィニヨンの果実液を配合した麦酒です。"),
            ("生姜の麦酒", "岡山県津山産の生姜を手絞りで使用。ビールとジンジャーの本格的な融合！"),
            ("真っ黒な恋心", "リアルスタウトのストロングタイプ。モルトは「吉備の烏」の1.6倍使用、醸造・熟成に2か月、アルコール6％。"),
            ("蜜月の麦酒", "総社市中村養蜂場さんの「百花蜜」、備前市の吉村養蜂場さんの「百花蜜」を用いたコラボ麦酒。"),
            ("ヴァイスボック", "小麦の麦酒と天計を合わせたようなコクのある味わいが特徴です。"),
            ("加密列の風", "岡山市東区矢津の石村農園さんの2年熟成カモミールを使ったカモミール麦酒。"),
            ("白桃と麦", "岡山市富吉の清水白桃を、果汁も果肉も一緒に仕込んだ麦酒。甘くフルーティーな白桃の香りと酸味のある仕上がり。"),
            ("山手のすももの麦酒", "酸味と切れ味のよさが特徴的。"),
        ],
    },
    "630.html": {
        "name": "海軍さんの麦酒",
        "company": "呉ビール株式会社",
        "pref": "広島", "pref_html": "63.html", "pref_label": "広島",
        "address": "〒737-0046 広島県呉市中通1-1-2",
        "tel": "0823-26-9090",
        "website_html": '<a href="http://www.kurebeer.com/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（海軍さんの麦酒館）",
        "description": "呉の地ビール「海軍さんの麦酒」は、厳選されたドイツ産の麦芽、ホップ、酵母を使用し、呉の名水「灰が峰の湧水」で造られている地ビールです。生きた酵母を使用しているので、工場内の温度にも細心の注意を払い品質管理されています。海軍さんの麦酒館では、店内席、川沿いのテラス席があり、出来立てクラフトビールと季節のコース、各種パーティー、バーベキューなどが楽しめます。牡蠣を食べながらのビールは最高です。",
        "images": [
            ("images/63/630.jpg", "海軍さんの麦酒"),
            ("images/63/630-a.jpg", "海軍さんの麦酒 外観"),
            ("images/63/630-b.jpg", "海軍さんの麦酒 店内"),
            ("images/63/630-c.jpg", "海軍さんの麦酒 土産とビール"),
            ("images/63/630-d.jpg", "海軍さんの麦酒 タンク"),
            ("images/63/630-e.jpg", "海軍さんの麦酒 牡蠣小屋"),
            ("images/63/630-f.jpg", "海軍さんの麦酒 牡蠣盛り"),
        ],
        "beer_types": [
            ("ピルスナー", "苦みがありつつスカッと爽やかな仕上がりのビールです。"),
            ("ヴァイツェン", "小麦を使用したバナナのような香りとクローブの香りのフルーティーなビールです。"),
            ("アルト", "赤胴色で、香ばしい焙煎麦芽など5種の麦芽をブレンドした風味豊かなビールです。"),
            ("ケルシュ", "果実のような香りがあり、軽くすっきり飲みやすい女性に人気のビールです。"),
            ("呉吟醸ビール", "広島吟醸酵母で仕込まれた麦芽のコクとフルーティな吟醸香を楽しめるビールです。"),
            ("しまのわビール", "柑橘系の香りがするアロマホップを贅沢に使用し、瀬戸内の果物をイメージして仕込んだ香り高いプレミアムビールです。"),
            ("ペールエール", "2種類のアロマホップが織りなすパインやグレープフルーツを思わせる深い香りに、キリッとしたホップの苦みが心地良いエールビールです。"),
        ],
    },
    "700.html": {
        "name": "Awa新町川ブリュワリー",
        "company": "Awa新町川ブリュワリー",
        "pref": "徳島", "pref_html": "70.html", "pref_label": "徳島",
        "address": "〒770-0911 徳島市東船場町1丁目6番地 パルプラザビル1階",
        "tel": "088-653-2271",
        "website_html": '<a href="http://awa-mugishu.com/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ）",
        "description": "",
        "images": [
            ("images/70/700.JPG", "Awa新町川ブリュワリー"),
            ("images/70/700-a.jpg", "Awa新町川ブリュワリー"),
            ("images/70/700-b.jpg", "Awa新町川ブリュワリー"),
            ("images/70/700-c.jpg", "Awa新町川ブリュワリー"),
            ("images/70/700-d.jpg", "Awa新町川ブリュワリー"),
            ("images/70/700-e.jpg", "Awa新町川ブリュワリー"),
            ("images/70/700-f.jpg", "Awa新町川ブリュワリー"),
        ],
        "beer_types": [
            ("ペールエール", "イギリスのスタイルです。フルーティーでコクがあります。ペールとは淡いという意味です。"),
            ("クリスタルエール", "カスケードホップをふんだんに使った柑橘系のさわやかな香りが特徴です。"),
            ("スタウト", "焙煎麦芽を使用した黒いビールです。香ばしい香りとコクがあります。"),
            ("季節限定ビール", "要確認"),
        ],
    },
    "701.html": {
        "name": "RISE&WIN BREWING（ライズアンドウィンブルーイング）",
        "company": "RISE&WIN BREWING",
        "pref": "徳島", "pref_html": "70.html", "pref_label": "徳島",
        "address": "〒770-0911 徳島県勝浦郡上勝町大字正木平間237-2",
        "tel": "0885-45-0688",
        "website_html": '<a href="http://www.kamikatz.jp/" target="_blank">公式サイト</a>',
        "visit": "−",
        "pub": "有り（醸造所と同じ、BBQ可能）",
        "description": "RISE&WIN BREWING（ライズアンドウィン ブルーイング）は、徳島県勝浦郡上勝町にある自然豊かな町にあるブリュワリーです。ゼロ・ウェイストの理念で「リユース」「リデュース」「リサイクル」で手造り空間を造りあげています。また緑豊かな景色を楽しみながら本格的バーベキューと地ビールが楽しめます。",
        "images": [
            ("images/70/701.jpg", "ライズアンドウィン"),
            ("images/70/701-a.jpg", "ライズアンドウィン 外観"),
            ("images/70/701-b.jpg", "ライズアンドウィン タンク"),
            ("images/70/701-c.jpg", "ライズアンドウィン カウンター"),
            ("images/70/701-d.jpg", "ライズアンドウィン"),
            ("images/70/701-e.jpg", "ライズアンドウィン"),
        ],
        "beer_types": [
            ("KAMIKATZ LAGER", ""),
            ("RISE&WIN IPA", ""),
        ],
    },
}


# ============ SPECIAL PAGES ============

type_html_body = '''        <h2>ビールの発酵</h2>
        <h3>上面発酵ビール（エールビール）</h3>
        <img src="type.jpg" alt="COEDOビール瑠璃（ピルスナー）">
        <p>上面発酵ビールとは、表面に浮かぶ酵母で発酵・製造されたビールです。発酵温度は10〜20°C、紀元前からのビール造りのスタートとなった方法と言われています。</p>

        <h3>下面発酵ビール（ラガービール）</h3>
        <p>下面発酵ビールは、タンクの底に沈む酵母で発酵・製造されたビールです。発酵温度は10°C以下、15世紀からの製造方法です。</p>

        <h3>自然発酵ビール</h3>
        <p>自然発酵ビールとは、ビールの発酵に酵母を使わず、製造所内にある自然の酵母や微生物により発酵させるビールです。</p>

        <h2>ビールスタイル</h2>
        <h3>【上面発酵ビール】</h3>
        <p><strong>ケルシュ</strong> — 淡いゴールド色で、ドイツ、ケルン地方の特産。フルーティーな香りがあり、後味さっぱりで飲みやすいビール。</p>
        <p><strong>ヴァイツェン</strong> — バイエルン地方のビールで、小麦麦芽を使用。苦みは弱く、フルーティーで泡立ちが強い清涼感があります。</p>
        <p><strong>ペールエール</strong> — 琥珀色または銅色など濃い色の仕上がりが多いタイプです。苦みは強く、ホップの良い香りがしつつ風味も味わえるビールです。</p>
        <p><strong>アルト</strong> — 「デュッセルドルファー・アルトビア」と言い、ドイツで盛んな茶色いビール。モルトの芳ばしい香りと、強めな苦みが特徴です。</p>
        <p><strong>スタウト</strong> — アイルランド発の黒いビール。ローストモルトを使用しているので、香ばしさ、苦みがあるがまろやかさも楽しめるビール。日本ではギネスビールがお馴染みです。</p>
        <p><strong>エール</strong> — 上面発酵ビールの総称的な呼び方でも使われています。エールにはブラウン、ライト、ビターなど多種あります。</p>

        <h3>【下面発酵ビール】</h3>
        <p><strong>ピルスナー</strong> — チェコ、ピルゼンで生まれた世界で初のゴールドビール。まろやかな味とホップの香り、鮮度が重要なビールです。とてもポピュラーに飲まれているスタイルです。</p>
        <p><strong>へレス</strong> — ゴールド色の淡色ビール。ホップは控えめ、苦みも軽め、すっきり飲めるビールです。</p>
        <p><strong>ドゥンケル</strong> — ダークな色の香ばしいビール。ローストの香りがあり、苦みは控えめな仕上がりのビールです。</p>
        <p><strong>ボック</strong> — ドイツビールでアルコール度数の高いもの（6％〜）。甘味が強く、中には重厚な香りがするものもあります。ドッペルボックと呼ばれるものは、更に濃厚でアルコール度数10％を超えるものがあります。</p>
        <p><strong>ラオホ</strong> — 木を燃やした煙で麦芽に風味をつけて製造する燻製ビール。ラオホはドイツ語で「煙」の意味で、ブナの木が使用されています。スモーク香と、麦芽の香ばしさ、甘味もあり風味豊かなビールです。</p>
        <p><strong>ラガー</strong> — 世界中で一番よく飲まれているビール。ピルスナーを真似て、ホップの香りや苦みを調整し、飲みやすく製造されています。「下面発酵ビール」の一般総称で使われています。</p>

        <h3>【自然発酵ビール】</h3>
        <p><strong>ランビック</strong> — 自然発酵で製造される、ベルギーを代表するビール。製造期間は長く木樽で1年〜、中には2年など長期熟成させます。仕上がりは独特の酸味があります。</p>

        <h3>このページの写真</h3>
        <img src="type1.jpg" alt="COEDOビール伽羅">
        <p>ページ上部の写真は、COEDOビール瑠璃（ピルスナータイプ）。右の写真は、COEDOビール伽羅 — 非熱処理のオリジナルスタイルのビール。</p>'''

brew_html_body = '''        <h2>ビールの原料</h2>
        <p>ビール造りの原料となるのは、</p>
        <ul>
          <li>麦芽</li>
          <li>ホップ</li>
          <li>水</li>
          <li>酵母</li>
        </ul>
        <p>です。この4つ＋副原料（日本の酒税法上の原料）を使ってビールを造ることもできます。</p>

        <h3>【麦芽】</h3>
        <p>麦芽とは、麦に水分を加え発芽させ適度な状態で乾燥により成長を止めたものです。種類は、二条大麦、四条大麦、六条大麦などがあり、ビール造りの麦芽として使用されるものは「二条大麦」が主流です。二条大麦が良く使われる理由は、でんぷんやアミラーゼなどの栄養分が豊富で、ビール造りで不向きになるたんぱく質が少ないことが挙げられます。麦芽を乾燥させる温度で麦芽の色が変わり、ビールの味や色、風味など「麦芽」はビール造りのベースとしての重要な役割を持ちます。</p>

        <h3>【ホップ】</h3>
        <p>ホップは、ビール造りにおいて「苦み」「香り」「泡持ち」「保存性」という役割を持っています。クワ科の植物で、ヨーロッパ、アメリカ、他、もちろん日本（北海道、東北が栽培が盛ん）でも栽培されていて種類は豊富です。地ビールの製造所では、本場のビール造りに基いて輸入ホップを使用しているところも多くあります。</p>
        <p><strong>ホップの種類（他多数有）</strong></p>
        <ul>
          <li><strong>ケントゴールディングス</strong> — イギリス産で、エール向きのホップ</li>
          <li><strong>ハラタウ</strong> — ドイツ産でスパイシーな香り</li>
          <li><strong>ザーツ</strong> — チェコ産、高級アロマホップ。主にピルスナーに使用される</li>
          <li><strong>カスケード</strong> — アメリカ産でグレープフルーツのような香り</li>
        </ul>
        <p>＊ホップは薬？！ — ホップは、生薬としても健胃・鎮静効果があるとされており、ハーブの一種としてヨーロッパでは民間薬として使用されています。</p>

        <h3>【水】</h3>
        <p>おいしいビール造りには「水」は欠かせません。醸造所により、地域の水が使用されていることも多くあります。</p>

        <h3>【酵母】</h3>
        <p>麦汁に加えることで糖類をアルコールと炭酸ガスに分解する役割があります。ビール酵母は、高温で上面発酵させるエール酵母、低温で下面発酵させるラガー酵母に大別されます。</p>
        <p>上面発酵：約15〜22°（エール）<br>下面発酵：約5〜10°（ラガー）</p>
        <p>酵母は温度が高いと果実に似た香りを出すので、エールにはフルーティーな香りが定着します。</p>

        <h2>製造工程</h2>
        <p>COMING SOON</p>'''

toku_html_body = '''        <h2>お得にビールを楽しむ方法</h2>
        <p>地ビール好きにとって、日々のビール代はバカになりません。ちょっとの工夫でお得に安くビールが楽しめる方法のご紹介です。</p>

        <h3>1. ポイントサイトを経由して地ビールを購入</h3>
        <p>この方法は、ネット通販で地ビールを購入する場合に、ポイントサイトを経由して、各通販サイト等でビールを購入する場合にポイントが貯まる方法です。購入額に応じて％でポイントが貯まるので、実質割引きして購入していることになります。他の商品の購入や登録などについても同様の方法でポイントが貯まります。</p>
        <p>貯まったポイントは、<strong>通販サイトで使ったり、現金化できる</strong>ので、塵も積もれば・・・です。知っておいて損は無いかと思います。</p>
        <img src="images/hapitas/hapitas-point.jpg" alt="ポイント履歴イメージ">

        <h3>登録するには？</h3>
        <p>メールアドレスと電話番号（携帯番号、又は固定電話番号）が必要になります。＊身分証明などは必要ありません。</p>

        <h3>登録手順</h3>
        <p><strong>【1】会員情報登録</strong> — メールアドレス、パスワード、ニックネームの登録</p>
        <p><strong>【2】属性情報入力</strong> — 性別、都道府県、生年月日、携帯番号、メールマガジン希望の有無など</p>
        <p><strong>【3】入力確認</strong> — 基本情報に間違いが無いか確認しましょう。</p>
        <p><strong>【4】メール送信</strong> — 仮登録のお知らせが届きます。メール本文のURLをクリックして下さい。</p>
        <p><strong>【5】電話番号認証</strong> — 認証コードを入れる画面に進みます。数字4桁の認証コードを入力して送信。</p>

        <h3>ポイントの貯め方</h3>
        <ol>
          <li>ポイントサイトへログインする</li>
          <li>サイト内にある通販サイトのリンク「ポイントをためる」をクリックして購入したい通販サイトへ移動する</li>
          <li>通常の購入手順で購入する</li>
        </ol>
        <img src="images/hapitas/hapitas-point-banner.jpg" alt="ポイントをためるバナー">

        <h3>注意点</h3>
        <p>・購入の都度（1会計毎に）、ログインして「ポイントをためる」をクリックしてから通販サイト等に移動して買い物すること。</p>
        <p>・ポイント付与には条件が決まっている場合があるので、確認すること。</p>

        <h3>コメント</h3>
        <p>登録は数分で終わります。掲載されいるサイトもかなりの数あるので、買い物や何かの登録の都度経由していると知らない間に結構ポイントが貯まっています。そのポイントでまた買い物を楽しめますよ。</p>'''

info_html_body = '''        <h2>「日本全国地ビール図鑑／地ビール大好き」について</h2>

        <h3>地ビール大好きのホームページへようこそ</h3>
        <p>地ビール大好きでは、日本の地ビール（クラフトビール）を都道府県別に探すことができます。</p>
        <p>トップページの都道府県をクリックすると、その都道府県ではどのような醸造所があり、どんな特徴があるのかを一覧にしてます。そこで気になる醸造所があれば、更に各醸造所の詳細ページに進めます。醸造所毎に、どのようなビールがあるのか、住所、連絡先、見学は可能か、ブルワリーレストランはあるのか等、を紹介しています。</p>
        <p>また、ただ簡単にこんなビールがあるのか〜ではなく、ビールにも発酵の仕方や造り方によりタイプがたくさんあり、歴史ありです。</p>
        <p>一時期、地ビールの醸造所は規制緩和により増え、バラエティーに富んでいました。しかし現在、諸事情により閉鎖していく醸造所も少なくありません。ビール好きとしては個性があるビールが飲めなくなるのは寂しいです。</p>
        <p>安くて手ごろな発泡酒、市販のビールもいいですが、たまには地元のビールや近所の地ビールを楽しんでみてはいかがでしょうか？ビールに関して知りながら楽しんでもらえたら幸いです。</p>

        <p><strong>ご覧になる手順</strong><br>トップページ都道府県選択 → 都道府県別一覧 → 醸造所詳細・取扱いビール紹介</p>

        <h3>購入に関して</h3>
        <p>地ビール大好きは、日本の地ビールの醸造所や地ビール（クラフトビール）にどんなものがあるのか、等を「紹介」しているサイトです。</p>
        <p><strong>このサイトからの直接販売はしていません！</strong></p>
        <p>「この地ビールが欲しい！！」というのがありましたら各醸造所のサイトから直接購入、又は各ページに通販サイト（楽天、アマゾン）へのリンクを付けておりますので、そちらから直接ご注文下さい。</p>

        <h3>季節限定ビール・限定醸造ビール</h3>
        <p>「限定」この単語に弱いです。今買っとかないともう買えない！ってことで、ついついお試しで買っちゃいます。地ビールの醸造所はそれぞれ定番ビールがあるところがほとんどですが、その季節だけや、醸造数量を限定して醸造しているところもあります。長期熟成や、限定ホップ使用などビール好き魂をくすぐります。限定ビール情報は、やはりサイトをちょくちょく確認するのが大事です。また、地ビールイベントなどに参加されますと、各地の地ビールはもちろん、限定ビールに出会える確率も高いでしょう！</p>

        <h3>地ビールサイトを作ったきっかけ</h3>
        <p>元々お酒の中ではビールがかなり好きで、特に気にせずどのようなメーカーのものでも飲んでました。途中からエビスビールで落ち着きましたが、シリーズの期間限定ビールなどが販売されれば買ってみたり、見かけないビールがあれば飲んでみたり・・・程度。</p>
        <p>ある日、たまたま買った2本のビールが初めての味でとても美味しく、「今度見かけたら絶対買おう！」忘れてはいけないと思い、空き缶をずっと置いてました。長野県の<a href="300.html">ヤッホー・ブルイング</a>の「よなよなエール」と「オーガニックビール」です。よなよなエールのフルーティーな香りと味、オーガニックビールの飲みやすさにびっくりでした。</p>
        <p>それから、初めてのスーパーや、百貨店に行けば酒コーナーを確認！どこかへ旅行に行けば地ビール探し！と積極的に探しては飲んでました。好きなものを表現したいな〜と思いつつ年月は経ち、現在サイトを作れるようになったので、楽しみながら調べつつ紹介サイトを作ることにしました。</p>

        <h3>醸造所様へ</h3>
        <p>醸造所様を紹介するホームページ作成をしていますが、醸造所様へのご挨拶、掲載のお許しきちんといただけていない醸造所様もございます。出来るだけビアフェスなどで会えるときにご挨拶・お詫び申し上げています。もし、不愉快な思いをさせてしまっていましたら、対処しますので、申し訳ございませんがメールフォームよりご連絡よろしくお願いします。また、少しずつ作っておりましたので情報が古い等もありましたらご指示お願いします。</p>'''

beerfes_html_body = '''        <h2>おのみちBEERフェスタ2015</h2>

        <div class="info-grid" style="display:grid; grid-template-columns:120px 1fr; gap:12px 24px; margin-bottom:24px;">
          <span class="info-label" style="font-size:13px; color:#999; letter-spacing:2px;">主催</span><span>おのみちBEERフェスタ実行委員会</span>
          <span class="info-label" style="font-size:13px; color:#999; letter-spacing:2px;">開催場所</span><span>尾道駅前緑地帯（JR尾道駅を降りてすぐ）</span>
          <span class="info-label" style="font-size:13px; color:#999; letter-spacing:2px;">開催日時</span><span>10月17日（土）〜10月18日（日）11:00〜17:00</span>
          <span class="info-label" style="font-size:13px; color:#999; letter-spacing:2px;">出店ブルワリー</span><span>宮島ビール、ちょんまげビール、ビアへるん、吉備竹林麦酒醸造所、KONISHIビール、六甲ビール、梅錦ビール、RISE&amp;WIN BREWING、國乃長ビール、海外ビール、キリンビール</span>
        </div>

        <img src="onomichi2015a.JPG" alt="尾道駅前 緑地帯">
        <img src="onomichi2015.jpg" alt="おのみちビアフェス2015パンフレット">'''


# ============ GENERATE FILES ============

def main():
    count = 0

    # Brewery pages
    for filename, data in breweries.items():
        html = brewery_page(**data)
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
        count += 1
        print(f"  Generated: {filename}")

    # Special pages
    specials = [
        ("type.html", content_page("ビールの種類", "BEER TYPES", "ビールの種類", type_html_body)),
        ("brew.html", content_page("ビールの造り方", "HOW TO BREW", "ビールの造り方", brew_html_body)),
        ("toku-beer.html", content_page("お得にビール", "SAVINGS", "お得にビール", toku_html_body)),
        ("info.html", content_page("ご覧になる前に", "INFORMATION", "ご覧になる前に", info_html_body)),
        ("beerfes_onomichi2015.html", content_page("おのみちBEERフェスタ2015", "EVENT", "おのみちBEERフェスタ2015", beerfes_html_body)),
    ]

    for filename, html in specials:
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
        count += 1
        print(f"  Generated: {filename}")

    print(f"\nDone! {count} files generated.")


if __name__ == "__main__":
    main()
