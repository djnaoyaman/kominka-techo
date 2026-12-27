# 古民家再生手帖

[本番サイト](https://kominka-techo.mossyelf3.chatgpt.site/)　｜　MINA

障子の一マスから、家の次の使い道まで。古民家の手入れと利活用を扱う専門誌です。

## 配信内容

このリポジトリでは公開用の静的ファイルを管理します。全81ページのうち、しおりの一覧を除いた80ページをサイトマップに掲載しています。404ページは別に用意しています。

- 記事の固定URLは `read/記事ID/` です。66記事と176件の参照資料を収録しています。
- `edition.json` が正規URLと各ページのタイトル、説明、共有カードをまとめた台帳です。
- `index.json` は検索としおりの表示に使います。現場手帖やしおりの入力値はブラウザに保存されます。
- 共通計測用の作品IDは `kominka_techo`、分類は `lifestyle` です。計測は対象ドメインと配信条件を満たし、閲覧者が許可した場合に限ります。

## 変更後の確認

Python 3.10以降で `python3 tools/check_release.py .` を実行します。配信後は `python3 tools/check_release.py . --live` で正規URLとカード画像、主要ファイル、存在しないページへの応答を調べます。HTTP検査はJavaScriptを実行しません。検索への登録状況やSNS側の表示更新は別に確認してください。

静的ファイルの更新だけでは別サービスへの自動デプロイは始まりません。配信先が変わる際にはファイル内の絶対URLとサイト内パスも変更してください。フォントの利用条件は同梱のライセンス文書をご覧ください。

## 原稿から組み直す

記事原稿は `tools/source/data/`、表紙と共通部分は同じ階層の `cover.py` と `build.py`、見た目と操作は `release/` で管理します。生成用ファイルは配信先に置く必要がありません。公開用ディレクトリの外に新しい出力先を指定してください。

- 現行版の再生成には `python3 tools/rebuild.py ../kominka-current` を使います。
- GitHub Pages用の試験版は `python3 tools/rebuild.py ../kominka-pages --pages` で作ります。配信は自動で始まりません。
- 見出しを変えたら `--cards` も指定して共有画像を作り直します。Node.js、sharp、Noto Serif CJK JP Bold、Liberation Sansが必要です。記事番号と改行位置は `tools/source/release/make-art.cjs` で管理します。
- `node tools/check-clipboard.cjs` で共有URLを検査できます。Pages試験版の計測は `node tools/measure-test.cjs ../kominka-pages/mina-measure.js` で外部送信せず検査できます。
- 公開時は `edition.json` と `sitemap.xml` に加え、配信先の正規URL、共有画像、404応答と計測対象ドメインの一致を確認します。記事追加時には新しい記事数を点検し、件数検査と見出しの割り付けを更新してください。

検査の記録は [RELEASE.md](RELEASE.md) にまとめています。
