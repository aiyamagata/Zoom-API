"""
Zoom Server-to-Server OAuth 接続テスト用スクリプト
このスクリプトは認証情報が正しく設定されているかをテストします
"""

import requests
import base64
import time

def test_oauth_connection(account_id, client_id, client_secret):
    """
    Server-to-Server OAuthの接続をテスト
    
    Args:
        account_id (str): ZoomアカウントID
        client_id (str): OAuth AppのClient ID
        client_secret (str): OAuth AppのClient Secret
    
    Returns:
        bool: 接続成功の場合True、失敗の場合False
    """
    print("🔍 Zoom Server-to-Server OAuth接続テストを開始します...")
    print("-" * 50)
    
    # 認証情報をBase64エンコード
    credentials = f"{client_id}:{client_secret}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    # トークン取得のリクエスト
    url = "https://zoom.us/oauth/token"
    headers = {
        'Authorization': f'Basic {encoded_credentials}',
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    data = {
        'grant_type': 'account_credentials',
        'account_id': account_id
    }
    
    try:
        print("📡 アクセストークンを取得中...")
        response = requests.post(url, headers=headers, data=data)
        
        print(f"📊 レスポンスステータス: {response.status_code}")
        
        if response.status_code == 200:
            token_data = response.json()
            access_token = token_data.get('access_token', '')
            expires_in = token_data.get('expires_in', 0)
            
            print("✅ アクセストークンの取得に成功しました！")
            print(f"🔑 トークン: {access_token[:20]}...")
            print(f"⏰ 有効期限: {expires_in}秒")
            
            # ユーザー情報の取得テスト
            print("\n🔍 ユーザー情報の取得テスト...")
            user_url = "https://api.zoom.us/v2/users/me"
            user_headers = {
                'Authorization': f'Bearer {access_token}',
                'Content-Type': 'application/json'
            }
            
            user_response = requests.get(user_url, headers=user_headers)
            
            if user_response.status_code == 200:
                user_data = user_response.json()
                print("✅ ユーザー情報の取得に成功しました！")
                print(f"👤 ユーザー名: {user_data.get('first_name', 'N/A')} {user_data.get('last_name', 'N/A')}")
                print(f"📧 メールアドレス: {user_data.get('email', 'N/A')}")
                print(f"🏢 アカウントタイプ: {user_data.get('type', 'N/A')}")
                return True
            else:
                print(f"❌ ユーザー情報の取得に失敗しました (ステータス: {user_response.status_code})")
                print(f"エラー内容: {user_response.text}")
                return False
                
        else:
            print(f"❌ アクセストークンの取得に失敗しました (ステータス: {response.status_code})")
            print(f"エラー内容: {response.text}")
            
            # エラーの詳細分析
            if response.status_code == 401:
                print("\n💡 解決方法:")
                print("- Account ID、Client ID、Client Secretが正しいか確認してください")
                print("- コピー&ペースト時に余分なスペースが入っていないか確認してください")
            elif response.status_code == 400:
                print("\n💡 解決方法:")
                print("- Account IDが正しいか確認してください")
                print("- Zoom Marketplaceでアプリの設定を確認してください")
            
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ ネットワークエラーが発生しました: {e}")
        return False
    except Exception as e:
        print(f"❌ 予期しないエラーが発生しました: {e}")
        return False

def main():
    """
    メイン関数 - 認証情報を入力してテストを実行
    """
    print("🚀 Zoom Server-to-Server OAuth 接続テスト")
    print("=" * 50)
    
    # 認証情報の入力（実際の値に置き換えてください）
    ACCOUNT_ID = "your_account_id_here"        # ← ここにAccount IDを入力
    CLIENT_ID = "your_client_id_here"          # ← ここにClient IDを入力  
    CLIENT_SECRET = "your_client_secret_here"  # ← ここにClient Secretを入力
    
    print("📝 設定された認証情報:")
    print(f"Account ID: {ACCOUNT_ID[:10]}..." if len(ACCOUNT_ID) > 10 else f"Account ID: {ACCOUNT_ID}")
    print(f"Client ID: {CLIENT_ID[:10]}..." if len(CLIENT_ID) > 10 else f"Client ID: {CLIENT_ID}")
    print(f"Client Secret: {'*' * len(CLIENT_SECRET)}")
    print()
    
    # 接続テストの実行
    success = test_oauth_connection(ACCOUNT_ID, CLIENT_ID, CLIENT_SECRET)
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 接続テストが成功しました！")
        print("✅ これで zoom_meeting_creator.py を実行できます")
    else:
        print("❌ 接続テストが失敗しました")
        print("💡 設定手順_Server-to-Server_OAuth.md を確認してください")

if __name__ == "__main__":
    main()
