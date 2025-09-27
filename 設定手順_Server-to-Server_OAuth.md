# Zoom Server-to-Server OAuth 設定手順

## 🎯 このガイドの目的
Server-to-Server OAuth Appを作成済みの方向けに、PythonコードでZoom APIを使用するまでの完全な手順を説明します。

## 📋 必要な情報
既に取得済みの情報：
- ✅ **Account ID** (アカウントID)
- ✅ **Client ID** (OAuth AppのClient ID)  
- ✅ **Client Secret** (OAuth AppのClient Secret)

## 🔧 ステップ1: 必要なライブラリのインストール

```bash
# ターミナルまたはコマンドプロンプトで実行
cd "/Users/yamagataai/Desktop/API連携実践課題/Zoom API"
pip install -r requirements.txt
```

## 🔧 ステップ2: コードの設定

`zoom_meeting_creator.py`ファイルを開いて、以下の部分を編集してください：

```python
# 142行目付近の以下の部分を編集
ACCOUNT_ID = "your_account_id_here"        # ← ここにAccount IDを入力
CLIENT_ID = "your_client_id_here"          # ← ここにClient IDを入力  
CLIENT_SECRET = "your_client_secret_here"  # ← ここにClient Secretを入力
USER_EMAIL = "your_email@example.com"      # ← ここにZoomアカウントのメールアドレスを入力
```

### 設定例：
```python
ACCOUNT_ID = "abc123def456ghi789"
CLIENT_ID = "xyz789uvw456rst123"  
CLIENT_SECRET = "secret123456789abcdef"
USER_EMAIL = "yourname@company.com"
```

## 🔧 ステップ3: 権限の確認

Zoom Marketplaceで以下の権限が有効になっているか確認してください：

### 必要な権限：
- ✅ **Meeting:Write** (ミーティングの作成・編集)
- ✅ **User:Read** (ユーザー情報の読み取り)

### 権限の確認方法：
1. [Zoom Marketplace](https://marketplace.zoom.us/) にログイン
2. 「Manage」→「Created Apps」をクリック
3. 作成したServer-to-Server OAuth Appをクリック
4. 「Scopes」タブで権限を確認

## 🔧 ステップ4: テスト実行

設定が完了したら、以下のコマンドでテスト実行してください：

```bash
python zoom_meeting_creator.py
```

## ✅ 成功時の出力例

```
Zoom Server-to-Server OAuth APIを使用してミーティングを作成します...
開始時刻: 2024-01-15 14:30:00 (Asia/Tokyo)
所要時間: 60分
--------------------------------------------------
✅ アクセストークンを正常に取得しました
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

## ❌ よくあるエラーと解決方法

### 1. 認証エラー (401 Unauthorized)
**原因**: Account ID、Client ID、Client Secretが間違っている
**解決方法**: 
- 各値を再確認
- コピー&ペースト時に余分なスペースが入っていないか確認

### 2. 権限エラー (403 Forbidden)
**原因**: 必要な権限が付与されていない
**解決方法**:
- Zoom Marketplaceで「Meeting:Write」権限を有効化
- アプリを再承認

### 3. ユーザーエラー (404 Not Found)
**原因**: USER_EMAILが存在しないか、アクセス権限がない
**解決方法**:
- 正しいZoomアカウントのメールアドレスを使用
- そのアカウントでZoomにログインできるか確認

### 4. アカウントエラー (400 Bad Request)
**原因**: Account IDが間違っている
**解決方法**:
- Zoom Marketplaceの「App Credentials」でAccount IDを再確認

## 🔍 デバッグのヒント

### 1. アクセストークンの確認
コードに以下を追加して、トークンが正しく取得できているか確認：

```python
# main()関数内の zoom_client = ZoomMeetingCreator(...) の後に追加
token = zoom_client.get_access_token()
if token:
    print(f"アクセストークン: {token[:20]}...")
else:
    print("トークン取得失敗")
```

### 2. 詳細なエラー情報の確認
エラーが発生した場合、レスポンスの詳細が表示されます。エラーメッセージを確認して問題を特定してください。

## 🎉 次のステップ

ミーティング作成が成功したら、以下のカスタマイズが可能です：

1. **ミーティングの設定変更** (パスワード、録画設定など)
2. **複数ミーティングの一括作成**
3. **スケジュール機能の追加**
4. **他のZoom API機能の実装** (参加者管理、録画管理など)

## 📞 サポート

問題が解決しない場合は、以下を確認してください：
- Zoom APIの制限に達していないか
- アカウントの状態が正常か
- ネットワーク接続が安定しているか
