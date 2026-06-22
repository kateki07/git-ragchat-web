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
