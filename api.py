import logging
import requests

from utils import show_toast

BACKEND_URL = "http://127.0.0.1:8000/api/v1/"


async def create_collection(name: str):
    try:
        response = requests.post(BACKEND_URL + "collections/", json={"name": name})
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"创建 {name} 记录失败: {e}", False)
    return None


async def update_collection(uuid: str, name: str):
    try:
        response = requests.put(BACKEND_URL + "collections/" + uuid, json={"name": name})
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"修改 {name} 记录失败: {e}", False)
    return None


async def get_collection_by_id(uuid: str):
    try:
        response = requests.get(BACKEND_URL + "collections/" + uuid)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"获取 {uuid} 记录失败: {e}", False)
    return None


async def get_collections():
    try:
        response = requests.get(BACKEND_URL + "collections/")
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"获取记录失败: {e}", False)
    return None


async def delete_collection_by_id(uuid: str):
    try:
        response = requests.delete(BACKEND_URL + "collections/" + uuid)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"删除 {uuid} 记录失败: {e}", False)
    return None


async def get_files(collection_id: str = None):
    try:
        params = {"collection_id": collection_id} if collection_id else {}
        response = requests.get(BACKEND_URL + "files/", params=params)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"获取记录失败: {e}", False)
    return None


async def upload_file(collection_id: str, file_bytes: bytes, filename: str):
    try:
        response = requests.post(
            BACKEND_URL + "files/upload",
            data={"collection_id": collection_id},
            files={"file": (filename, file_bytes)},
        )
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"アップロード失敗: {e}", False)
    return None


async def delete_file(file_id: str):
    try:
        response = requests.delete(BACKEND_URL + "files/" + file_id)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"删除 {file_id} 记录失败: {e}", False)
    return None


async def get_chunks(file_id: str):
    try:
        response = requests.get(BACKEND_URL + "chunks/file/" + file_id)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"获取记录失败: {e}", False)
    return None


# ユーザーモジュール API
async def get_users():
    try:
        response = requests.get(BACKEND_URL + "user/")
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return []

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return []

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"获取用户列表失败: {e}", False)
    return []


# 設定モジュール API
async def get_dict(key: str, default_value: str = "") -> str:
    try:
        response = requests.get(BACKEND_URL + "dicts/" + key)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return default_value

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return default_value

        if result.get("code") == 200:
            data = result["data"]
            if data is None or data["value"] is None or data["value"].strip() == "":
                return default_value
            return data["value"]

    except Exception as e:
        show_toast(f"请求 {key} 失败: {e}", False)
    return default_value


# 大模型会話モジュール API
async def chat(user_id: str, message: str, collection_id: str = None):
    try:
        import logging
        logging.info(f"用户ID: {user_id}, collection_id:{collection_id},消息: {message}")
        data = {
            "user_id": user_id,
            "collection_id": collection_id,
            "message": message,
        }
        headers = {"Content-Type": "application/json"}
        response = requests.post(BACKEND_URL + "chat/", json=data, headers=headers)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return None

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return None

        if result.get("code") == 200:
            return result["data"]
    except Exception as e:
        show_toast(f"聊天失败: {e}", False)
    return None


async def batch_upsert_dicts(items: list[dict]) -> bool:
    try:
        response = requests.post(BACKEND_URL + "dicts/batch-upsert", json=items)
        if response.status_code != 200:
            show_toast(f"请求失败，状态码: {response.status_code}", False)
            return False

        try:
            result = response.json()
        except ValueError as e:
            show_toast(f"解析响应 JSON 失败: {e}", False)
            return False

        if result.get("code") == 200:
            return True
    except Exception as e:
        show_toast(f"设置失败: {e}", False)
    return False
