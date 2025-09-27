# Zoom API ミーティング作成ツール

このツールは、Zoom APIを使用して新しいミーティングを作成するPythonスクリプトです。JWT認証を使用してセキュアにAPIにアクセスします。

## 機能

- JWT認証を使用したZoom API認証
- 新しいミーティングの自動作成
- 会議ID、パスワード、参加リンクの表示
- カスタマイズ可能な時刻設定（デフォルト: 現在から30分後、60分間、Asia/Tokyo）

## 必要な環境

- Python 3.6以上
- Zoom APIアカウント（APIキーとAPIシークレット）

## インストール

1. 必要なライブラリをインストール:
```bash
pip install -r requirements.txt
```

## 設定方法

1. Zoom Marketplaceでアプリを作成し、APIキーとAPIシークレットを取得
2. `zoom_meeting_creator.py`の以下の部分を編集:
```python
API_KEY = "your_zoom_api_key_here"
API_SECRET = "your_zoom_api_secret_here"
USER_EMAIL = "your_email@example.com"
```

## 使用方法

```bash
python zoom_meeting_creator.py
```

## 出力例

```
Zoom APIを使用してミーティングを作成します...
開始時刻: 2024-01-15 14:30:00 (Asia/Tokyo)
所要時間: 60分
--------------------------------------------------
✅ ミーティングが正常に作成されました！

📋 ミーティング情報:
会議ID: 123456789
パスワード: abc123
参加リンク: https://zoom.us/j/123456789?pwd=abc123

📝 その他の情報:
タイトル: 新規ミーティング
開始時刻: 2024-01-15T14:30:00Z
所要時間: 60分
タイムゾーン: Asia/Tokyo
```

## 注意事項

- Zoom APIの利用制限にご注意ください
- JWTトークンは1時間で期限切れになります
- ユーザーメールアドレスは、ミーティングを作成する権限を持つZoomアカウントのメールアドレスである必要があります

## トラブルシューティング

### よくあるエラー

1. **401 Unauthorized**: APIキーまたはAPIシークレットが間違っています
2. **404 Not Found**: ユーザーメールアドレスが存在しないか、アクセス権限がありません
3. **400 Bad Request**: リクエストの形式に問題があります

### 解決方法

1. Zoom Marketplaceでアプリの設定を確認
2. APIキーとAPIシークレットが正しいか確認
3. ユーザーメールアドレスが有効なZoomアカウントか確認
