# ニュース理解力トレーナー

要件定義書・外部設計書・内部設計書を基にしたローカルMVPです。

## 公開版

GitHubへpushするとGitHub Pagesに自動公開されます。

公開後のURL：

`https://yuuki0405.github.io/news_app/`

## ローカル起動

Windowsで次を実行します。

```powershell
cd C:\Users\suigi\news_app
python -m http.server 8080
```

ブラウザで `http://localhost:8080` を開いてください。

## 実装範囲

- ニュース選択と分野フィルタ
- 読解時間の計測（タブ非表示中は停止）
- 5問クイズと制限時間
- 結果表示、自己申告、納得度
- 誤答分類診断と次の記事での課題
- 成長記録、AIアドバイザー、行動計画
- localStorageへの保存、JSONエクスポート、全削除
