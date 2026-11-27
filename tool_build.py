"""ページの HTML を作る（共通の頭・足をそろえるため）。python3 tool_build.py で書き直す。

お問い合わせのメールアドレスは EMAIL の 1 か所で決める。
"""
from pathlib import Path

APP = "30daysプランクチャレンジ"
EMAIL = "30daysplank.support@gmail.com"
ENACTED = "2026年11月18日"


def email() -> str:
    if not EMAIL:
        return "（メールアドレスは準備中です）"
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


SITE = "https://morio77.github.io/30daysplank-site/"
IOS_URL = "https://apps.apple.com/jp/app/id1537974639"
ANDROID_URL = "https://play.google.com/store/apps/details?id=work.hondakenya.thirty_days_plank"


def page(path: str, title: str, description: str, body: str, root: str, head: str = "") -> None:
    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} - {APP}</title>
  <meta name="description" content="{description}">
  <link rel="stylesheet" href="{root}style.css">{head}
  <!-- tool_build.py で作るファイル。直すときは tool_build.py を直して作り直す -->
</head>
<body>
<main>
  <header><a href="{root}">{APP}</a></header>
{body}
  <footer>
    <nav>
      <a href="{root}">サポート</a>
      <a href="{root}terms/">利用規約</a>
      <a href="{root}privacy/">プライバシーポリシー</a>
      <a href="{root}tokushoho/">特定商取引法に基づく表記</a>
    </nav>
  </footer>
</main>
</body>
</html>
"""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


page("index.html", "サポート", f"{APP}のサポート・お問い合わせ", f"""
  <h1>サポート</h1>
  <p>「{APP}」は、30 日間、毎日決められた秒数のプランクをタイマーで行い、記録をつけるアプリです。</p>

  <h2>お問い合わせ</h2>
  <p>不具合のご報告・ご質問は、次のメールアドレスまでお送りください。アプリのバージョン（アプリの「設定」に表示）と、お使いの端末の機種を書いていただけると助かります。</p>
  <p>{email()}</p>

  <h2>よくある質問</h2>
  <h3>機種変更をしたら、プレミアムはどうなりますか？</h3>
  <p>新しい端末で、購入したときと同じ Apple ID（Android は Google アカウント）でストアにログインし、アプリの「設定」→「プレミアム」→「購入を復元」を押してください。</p>
  <h3>機種変更をしたら、記録は引き継げますか？</h3>
  <p>記録はお使いの端末の中だけに保存しているため、別の端末へは移せません。アプリを削除すると記録も消えます。</p>
  <h3>通知が届きません</h3>
  <p>端末の「設定」で、このアプリの通知が許可されているかご確認ください。アプリの「設定」でリマインドがオンになっているかもご確認ください。</p>
  <h3>返金してほしい</h3>
  <p>購入はストアのアプリ内課金で行われるため、返金はストアが受け付けます。App Store は <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>、Google Play は Google Play のヘルプからお申し出ください。</p>
""", "./")


page("privacy/index.html", "プライバシーポリシー", f"{APP}のプライバシーポリシー", f"""
  <h1>プライバシーポリシー</h1>
  <p class="meta">制定: {ENACTED}　改定: 2026年11月27日</p>
  <p>プランクの記録アプリ「{APP}」（以下「本アプリ」）の運営者は、利用者の情報を次のとおり取り扱います。</p>

  <h2>運営者</h2>
  <p>{APP} 運営者（個人）。運営者の氏名・住所は、お問い合わせいただければ遅滞なくお知らせします。</p>

  <h2>端末の中だけに保存する情報</h2>
  <p>次の情報はお使いの端末の中だけに保存し、運営者のサーバーには送りません（本アプリには運営者のサーバーがありません）。運営者はこれらの情報を受け取らず、見ることもできません。</p>
  <ul>
    <li>チャレンジの記録（日ごとの達成、選んだコース、周回）</li>
    <li>設定（リマインドの時刻、日付の変わる時刻など）</li>
  </ul>
  <p>リマインドの通知は、端末の中で予約して表示します。本アプリを削除すると、これらの情報も消えます。</p>
  <p>本アプリは、広告、利用状況の分析（アクセス解析）、他社のアプリやウェブサイトをまたいだ追跡を行いません。</p>

  <h2>ヘルスケア・ヘルスコネクトへの記録</h2>
  <p>利用者が設定で「ヘルスケアに記録する」（Android は「ヘルスコネクトに記録する」）をオンにしたときだけ、プランクを済ませるたびに、その日時と秒数を 1 件のワークアウトとして、お使いの端末の Apple の「ヘルスケア」または Google の「ヘルスコネクト」に書き込みます。</p>
  <ul>
    <li>本アプリは、ヘルスケア・ヘルスコネクトのデータを読み込みません（書き込みだけを行います）</li>
    <li>書き込んだ情報を、運営者のサーバーや第三者に送りません。広告や販売、利用状況の分析にも使いません</li>
    <li>書き込みの許可は、ヘルスケア・ヘルスコネクトのアプリや OS の設定から、いつでも取り消せます。書き込んだ記録も、そこから消せます</li>
  </ul>

  <h2>プレミアム（アプリ内課金）の購入の確認</h2>
  <p>プレミアムの購入の確認と、購入の復元には、RevenueCat, Inc.（米国）のサービスを利用しています。本アプリの起動時、プレミアムの画面を開いたとき、購入や購入の復元をしたときに、次の情報が RevenueCat に送られます。</p>
  <ul>
    <li>本アプリが作る、利用者を特定しない識別子（氏名・メールアドレスなどとは結びつきません）</li>
    <li>App Store・Google Play での購入と取引の情報（購入した商品、購入日、取引の識別子、テストの購入かどうか）</li>
    <li>端末の情報（OS と本アプリのバージョン、言語・国の設定、IP アドレスなどの通信の情報）</li>
  </ul>
  <p>Apple ID・Google アカウントやお支払いの情報は受け取りません（お支払いは Apple・Google が扱います）。RevenueCat による情報の取り扱いは <a href="https://www.revenuecat.com/privacy">RevenueCat のプライバシーポリシー</a> をご覧ください。</p>

  <h2>OS・ストアの機能</h2>
  <p>本アプリは、次の場面で OS やストアの機能を使います。これらの情報は Apple・Google が各社のプライバシーポリシーに従って取り扱い、運営者は受け取りません。</p>
  <ul>
    <li>プランクの完了を共有するとき: OS の共有の画面で利用者が選んだアプリに、完了の画像と文章を渡します</li>
    <li>「アプリを評価する」を押したとき: ストアの本アプリのページを開きます</li>
    <li>アプリ内課金: 購入の手続きは App Store・Google Play が行います</li>
  </ul>

  <h2>お問い合わせいただいたとき</h2>
  <p>お問い合わせのメールアドレスと、メールに書かれた内容を受け取り、回答のためだけに使います。メールは Google LLC（米国）の Gmail で受け取ります。</p>

  <h2>利用目的</h2>
  <ul>
    <li>プレミアムの購入の確認と、購入の復元</li>
    <li>お問い合わせへの回答</li>
  </ul>

  <h2>第三者への提供</h2>
  <p>法令に基づく場合などを除き、ご本人の同意なく個人情報を第三者に提供しません。上の RevenueCat・Gmail には、本アプリの提供に必要な範囲で情報の取り扱いを任せています（委託）。</p>

  <h2>外国での取り扱い</h2>
  <p>次のとおり、米国の事業者に情報の取り扱いを任せています。米国の個人情報の保護に関する制度は、<a href="https://www.ppc.go.jp/personalinfo/legal/kaiseihogohou/#gaikoku">個人情報保護委員会の「外国における個人情報の保護に関する制度等の調査」</a>を確認したうえで、安全管理のための措置を講じています。措置の内容は、ご請求があれば遅滞なくお知らせします。</p>
  <div class="table-wrap">
  <table>
    <tr><th>委託先</th><th>所在国</th><th>内容</th></tr>
    <tr><td>RevenueCat, Inc.</td><td>米国</td><td>プレミアムの購入の確認</td></tr>
    <tr><td>Google LLC（Gmail）</td><td>米国</td><td>お問い合わせのメールの受信</td></tr>
  </table>
  </div>

  <h2>開示・訂正・削除の求め</h2>
  <p>ご自身の情報の開示・訂正・利用の停止・削除を希望される場合は、お問い合わせください。運営者は、端末の中の記録や、RevenueCat の識別子を利用者ご本人と結びつける情報を持っていないため、お問い合わせのメールとその内容を除き、ご本人の情報を特定できないことがあります。端末の中の記録は、本アプリを削除すると消えます。</p>

  <h2>改定</h2>
  <p>このポリシーを変えるときは、このページでお知らせします。</p>

  <h2>お問い合わせ</h2>
  <p>{email()}</p>
""", "../")


page("tokushoho/index.html", "特定商取引法に基づく表記", f"{APP}の特定商取引法に基づく表記", f"""
  <h1>特定商取引法に基づく表記</h1>
  <p class="meta">制定: {ENACTED}</p>
  <div class="table-wrap">
  <table class="spec">
    <tr><th>販売事業者</th><td>個人のため、氏名は請求があれば遅滞なく開示します。開示の請求はメールでお送りください。</td></tr>
    <tr><th>運営統括責任者</th><td>販売事業者と同じ（個人）</td></tr>
    <tr><th>所在地</th><td>請求があれば遅滞なく開示します。開示の請求はメールでお送りください。</td></tr>
    <tr><th>電話番号</th><td>請求があれば遅滞なく開示します。開示の請求はメールでお送りください。</td></tr>
    <tr><th>メールアドレス</th><td>{email()}</td></tr>
    <tr><th>販売価格</th><td>プレミアム（買い切り）: 480 円（税込）。購入の画面に、ストアでの値段が表示されます。</td></tr>
    <tr><th>商品代金以外の必要料金</th><td>インターネットの通信料はお客様のご負担です。</td></tr>
    <tr><th>支払方法</th><td>App Store・Google Play のアプリ内課金（ストアのアカウントに登録したお支払い方法）</td></tr>
    <tr><th>支払時期</th><td>購入が確定したときに、ストアのアカウントに請求されます。</td></tr>
    <tr><th>提供時期</th><td>決済が完了した後、すぐにご利用いただけます。</td></tr>
    <tr><th>契約期間と自動更新</th><td>買い切りのため、期間の定めはなく、自動更新・解約はありません。</td></tr>
    <tr><th>返品・返金</th><td>デジタルのコンテンツのため、購入後の返品はできません。返金はストアの定めに従い、ストアが受け付けます（App Store は <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>、Google Play は Google Play のヘルプからお申し出ください）。</td></tr>
    <tr><th>動作環境</th><td>iOS 15 以降の iPhone、Android 7.0 以降の端末</td></tr>
    <tr><th>販売する地域</th><td>日本のストアでのみ販売しています。</td></tr>
  </table>
  </div>
  <h2>開示の請求</h2>
  <p>販売事業者の氏名・所在地・電話番号の開示をご希望の方は、{email()} までメールでご請求ください。遅滞なくメールでお知らせします（費用はかかりません）。</p>
""", "../")


page("terms/index.html", "利用規約", f"{APP}の利用規約", f"""
  <h1>利用規約</h1>
  <p class="meta">本アプリの中の「利用規約」と同じ内容です。</p>

  <h2>第１条（適用範囲）</h2>
  <ul>
    <li>この利用規約（以下「本規約」という）は、運営者が提供するアプリケーション（以下「本アプリ」という）を利用する際に適用されます。</li>
    <li>本規約は、利用者が本アプリを端末にインストールした時点から適用されます。</li>
  </ul>

  <h2>第２条（規約変更）</h2>
  <ul>
    <li>運営者は、利用者の了承なく、本規約を変更することがあります。変更後の本規約は、運営者が別途定める場合を除いて、本アプリ上に掲載された時点より効力を生じるものとし、利用者が効力発生後に本アプリを利用した場合は、当該変更に同意したものとみなされます。</li>
  </ul>

  <h2>第３条（有料機能）</h2>
  <ul>
    <li>本アプリには、一度の購入で使える有料機能（以下「プレミアム」という）があります。購入は App Store または Google Play（以下「ストア」という）のアプリ内課金で行い、代金はストアのアカウントに請求されます。</li>
    <li>プレミアムは買い切りで、自動更新・解約はありません。</li>
    <li>返金はストアの定めに従い、ストアに申し出てください。運営者は返金を受け付けません。</li>
    <li>機種変更などで端末が変わったときは、同じストアのアカウントで本アプリの「購入を復元」を行うと、プレミアムを引き続き使えます。</li>
    <li>購入の確認のため、外部のサービス（RevenueCat）を通じて購入の記録をストアに問い合わせます。氏名・メールアドレスなど利用者を特定する情報は送りません。</li>
  </ul>

  <h2>第４条（記録の保存）</h2>
  <ul>
    <li>チャレンジの記録と設定は利用者の端末の中だけに保存し、運営者のサーバーには送りません。</li>
    <li>本アプリを削除する、端末を初期化するなどすると記録は消え、運営者は復元できません。</li>
  </ul>

  <h2>第５条（免責事項）</h2>
  <ul>
    <li>運営者は、運営者の故意または重大な過失による場合を除き、本アプリのアップデート、提供停止および利用規約の変更、本アプリの機能により利用者に生じた損害について責任を負いません。</li>
    <li>プランクは体に負担のかかる運動です。体調に合わせて無理のない範囲で行ってください。</li>
  </ul>
""", "../")


# アプリの中の共有に入れるリンク。開いた端末の OS のストアへ移り、パソコンでは両方のストアを出す
page("app/index.html", "ダウンロード", "30 日間、毎日のプランクをタイマーで行い、○×の表で記録するアプリ。広告なし。", f"""
  <div class="download">
    <img src="./icon.png" alt="" width="96" height="96">
    <h1>{APP}</h1>
    <p>30 日間、毎日決められた秒数のプランクをタイマーで行い、○×の表で記録するアプリです。広告はありません。</p>
    <p class="stores">
      <a class="store" href="{IOS_URL}">App Store で見る（iPhone）</a>
      <a class="store" href="{ANDROID_URL}">Google Play で見る（Android）</a>
    </p>
  </div>
""", "../", head=f"""
  <meta property="og:type" content="website">
  <meta property="og:title" content="{APP}">
  <meta property="og:description" content="30 日間、毎日のプランクをタイマーで行い、○×の表で記録するアプリ。広告なし。">
  <meta property="og:url" content="{SITE}app/">
  <meta property="og:image" content="{SITE}app/icon.png">
  <meta name="twitter:card" content="summary">
  <script>
    // iPhone・iPad は App Store、Android は Google Play へ。ほか（パソコン）はこのページを出す
    (function () {{
      var ua = navigator.userAgent;
      var iPadOS = navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1;
      if (/iPhone|iPad|iPod/.test(ua) || iPadOS) location.replace("{IOS_URL}");
      else if (/Android/.test(ua)) location.replace("{ANDROID_URL}");
    }})();
  </script>""")
