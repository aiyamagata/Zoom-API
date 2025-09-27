import requests
import base64
import time
from datetime import datetime, timedelta
import json

class ZoomMeetingCreator:
    def __init__(self, account_id, client_id, client_secret):
        """
        Zoom APIクライアントを初期化（Server-to-Server OAuth）
        
        Args:
            account_id (str): ZoomアカウントID
            client_id (str): OAuth AppのClient ID
            client_secret (str): OAuth AppのClient Secret
        """
        self.account_id = account_id
        self.client_id = client_id
        self.client_secret = client_secret
        self.base_url = "https://api.zoom.us/v2"
        self.access_token = None
        self.token_expires_at = 0
        
    def get_access_token(self):
        """
        Server-to-Server OAuthでアクセストークンを取得
        
        Returns:
            str: アクセストークン
        """
        # トークンがまだ有効な場合は既存のトークンを返す
        if self.access_token and time.time() < self.token_expires_at:
            return self.access_token
            
        # 認証情報をBase64エンコード
        credentials = f"{self.client_id}:{self.client_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        # トークン取得のリクエスト
        url = "https://zoom.us/oauth/token"
        headers = {
            'Authorization': f'Basic {encoded_credentials}',
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        data = {
            'grant_type': 'account_credentials',
            'account_id': self.account_id
        }
        
        try:
            response = requests.post(url, headers=headers, data=data)
            response.raise_for_status()
            
            token_data = response.json()
            self.access_token = token_data['access_token']
            # トークンの有効期限を設定（実際の有効期限より少し短く設定）
            self.token_expires_at = time.time() + token_data.get('expires_in', 3600) - 60
            
            print("✅ アクセストークンを正常に取得しました")
            return self.access_token
            
        except requests.exceptions.RequestException as e:
            print(f"❌ アクセストークンの取得に失敗しました: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"レスポンス内容: {e.response.text}")
            return None
    
    def get_headers(self):
        """
        APIリクエスト用のヘッダーを取得
        
        Returns:
            dict: ヘッダー辞書
        """
        token = self.get_access_token()
        if not token:
            return None
            
        return {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json'
        }
    
    def create_meeting(self, user_email=None):
        """
        新しいZoomミーティングを作成
        
        Args:
            user_email (str, optional): ミーティングを作成するユーザーのメールアドレス
                                      Server-to-Server OAuthでは通常不要
            
        Returns:
            dict: 作成されたミーティングの情報
        """
        # 現在時刻から30分後の開始時刻を設定
        start_time = datetime.now() + timedelta(minutes=30)
        
        # ミーティング作成のデータ
        meeting_data = {
            "topic": "新規ミーティング",
            "type": 2,  # スケジュールされたミーティング
            "start_time": start_time.strftime("%Y-%m-%dT%H:%M:%S"),
            "duration": 60,  # 60分間
            "timezone": "Asia/Tokyo",
            "settings": {
                "host_video": True,
                "participant_video": True,
                "join_before_host": False,
                "mute_upon_entry": True,
                "watermark": False,
                "use_pmi": False,
                "approval_type": 0,  # 自動承認
                "audio": "both",
                "auto_recording": "none"
            }
        }
        
        # Server-to-Server OAuthでは、まずユーザー情報を取得してからミーティングを作成
        headers = self.get_headers()
        if not headers:
            return None
            
        try:
            # まずユーザー情報を取得
            if user_email:
                # 特定のユーザーでミーティングを作成
                user_url = f"{self.base_url}/users/{user_email}"
                user_response = requests.get(user_url, headers=headers)
                if user_response.status_code != 200:
                    print(f"ユーザー情報の取得に失敗しました: {user_response.text}")
                    return None
                user_id = user_response.json().get('id')
            else:
                # 現在のユーザー（me）でミーティングを作成
                user_url = f"{self.base_url}/users/me"
                user_response = requests.get(user_url, headers=headers)
                if user_response.status_code != 200:
                    print(f"ユーザー情報の取得に失敗しました: {user_response.text}")
                    return None
                user_id = user_response.json().get('id')
            
            # ミーティング作成のAPIエンドポイント
            meeting_url = f"{self.base_url}/users/{user_id}/meetings"
            
            # ミーティング作成リクエスト
            response = requests.post(meeting_url, headers=headers, json=meeting_data)
            response.raise_for_status()
            
            meeting_info = response.json()
            return meeting_info
            
        except requests.exceptions.RequestException as e:
            print(f"エラーが発生しました: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"レスポンス内容: {e.response.text}")
            return None

def main():
    """
    メイン関数
    """
    # Zoom Server-to-Server OAuthの認証情報（実際の値に置き換えてください）
    ACCOUNT_ID = "your_account_id_here"  # ZoomアカウントID
    CLIENT_ID = "your_client_id_here"    # OAuth AppのClient ID
    CLIENT_SECRET = "your_client_secret_here"  # OAuth AppのClient Secret
    USER_EMAIL = "your_email@example.com"  # ミーティングを作成するユーザーのメール
    
    print("Zoom Server-to-Server OAuth APIを使用してミーティングを作成します...")
    print(f"開始時刻: {(datetime.now() + timedelta(minutes=30)).strftime('%Y-%m-%d %H:%M:%S')} (Asia/Tokyo)")
    print(f"所要時間: 60分")
    print("-" * 50)
    
    # ZoomMeetingCreatorのインスタンス作成
    zoom_client = ZoomMeetingCreator(ACCOUNT_ID, CLIENT_ID, CLIENT_SECRET)
    
    # ミーティング作成（Server-to-Server OAuthではユーザーメールは不要）
    meeting_info = zoom_client.create_meeting()
    
    if meeting_info:
        print("✅ ミーティングが正常に作成されました！")
        print()
        
        # 必要な情報を出力
        print("📋 ミーティング情報:")
        print(f"会議ID: {meeting_info.get('id', 'N/A')}")
        print(f"パスワード: {meeting_info.get('password', 'N/A')}")
        print(f"参加リンク: {meeting_info.get('join_url', 'N/A')}")
        print()
        
        # 追加情報
        print("📝 その他の情報:")
        print(f"タイトル: {meeting_info.get('topic', 'N/A')}")
        print(f"開始時刻: {meeting_info.get('start_time', 'N/A')}")
        print(f"所要時間: {meeting_info.get('duration', 'N/A')}分")
        print(f"タイムゾーン: {meeting_info.get('timezone', 'N/A')}")
        
    else:
        print("❌ ミーティングの作成に失敗しました。")
        print("Account ID、Client ID、Client Secret、ユーザーメールアドレスが正しいか確認してください。")

if __name__ == "__main__":
    main()
