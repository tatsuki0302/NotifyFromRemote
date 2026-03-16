# iCloud メール通知スクリプト

スクリプトの完了をiCloudメールで通知します(機能拡張を検討中)。メール通知機能が備わっていないリモートサーバー上で使用することを想定した簡易ツールです。

---

## 1. App用パスワードの取得

iCloudのSMTPにはApple IDの通常パスワードは使えません。**App用パスワード**を別途発行する必要があります。

1. ブラウザで [appleid.apple.com](https://appleid.apple.com) にアクセスしてサインイン
2. 「**サインインとセキュリティ**」→「**App用パスワード**」を開く
3. 「**+**」ボタンをクリック
4. ラベル名を入力（任意の名前でOK）して「作成」
5. 表示された `xxxx-xxxx-xxxx-xxxx` 形式のパスワードをメモ

---

## 2. 環境変数の設定（.bashrc への記載）

ターミナルで以下を実行して `.bashrc` に追記します。

```bash
cat >> ~/.bashrc << 'EOF'

# iCloud mail notification
export SMTP_USER="あなたのappleid@icloud.com"
export SMTP_PASS="xxxx-xxxx-xxxx-xxxx"   # 先ほど取得したApp用パスワード
export MAIL_FROM="あなたのappleid@icloud.com"
export MAIL_TO="通知を受け取りたいメールアドレス"
EOF
```

追記後、設定を反映させます。

```bash
source ~/.bashrc
```

設定を確認します。

```bash
echo $SMTP_USER
echo $MAIL_TO
```

正しく表示されれば設定完了です。

---

## 3. 動作確認

環境変数が設定されたら、以下で送信テストができます。

```bash
python /path/to/notify_icloud.py "テスト"
```

引数の文字列はメールの件名・本文に使われます。

- 件名: `テスト finished`
- 本文: `テスト is ended successfully.`

引数を省略した場合は `demo.sh` が使われます。

```bash
python /path/to/notify_icloud.py
```

`MAIL_TO` に設定したアドレスにメールが届けば成功です。

---

## 4. 実際の使い方

### 配置場所

スクリプトは任意の場所に置けます。どこからでも呼べるよう、共通の場所に置くと便利です。

```
例: ~/tools/notify_icloud.py
```

### シェルスクリプトからの呼び出し

スクリプトの末尾に1行追加するだけで完了通知を送れます。

```bash
#!/bin/bash

# メインの処理
python train.py --epochs 100

# 完了通知
python ~/tools/notify_icloud.py "train.py"
```

### Pythonスクリプトからの呼び出し

```python
import sys
sys.path.append("/path/to/EMAIL")
from notify_icloud import send_mail

# 処理
# ...

# 完了通知
send_mail("学習完了", "epoch=100 まで正常に終了しました。")
```

### 複数プロジェクトでの共有

`.bashrc` に環境変数を設定しておけば、どのプロジェクトからも同じスクリプトを呼び出せます。プロジェクトごとに設定ファイルを用意する必要はありません。


