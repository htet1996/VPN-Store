import requests
import json
from config import OUTLINE_API_URL, OUTLINE_CERT_SHA256

# Disable SSL warnings for self-signed certificate
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def create_outline_key(plan_name: str, key_name: str):
    """
    Create a new Outline VPN key
    
    Args:
        plan_name: "20GB", "50GB", "100GB", "Unlimited"
        key_name: Order number or unique identifier
    
    Returns:
        (access_url, key_id) or (None, None) if failed
    """
    
    # Data limit in bytes based on plan
    limits = {
        "20GB": 21474836480,      # 20 GB
        "50GB": 53687091200,      # 50 GB
        "100GB": 107374182400,    # 100 GB
        "Unlimited": None          # No limit
    }
    
    data_limit = limits.get(plan_name)
    
    # Prepare request data
    if data_limit:
        data = {
            "name": f"key_{key_name}",
            "limit": {"bytes": data_limit}
        }
    else:
        # For Unlimited, don't send limit field at all
        data = {
            "name": f"key_{key_name}"
        }
    
    print(f"📡 Creating Outline key: {plan_name} for order {key_name}")
    print(f"📡 Request data: {data}")
    
    try:
        # Make API request to create key
        response = requests.post(
            f"{OUTLINE_API_URL}access-keys",
            json=data,
            verify=False,
            timeout=30
        )
        
        print(f"📡 Response status: {response.status_code}")
        
        if response.status_code == 201:
            result = response.json()
            access_url = result.get('accessUrl')
            key_id = result.get('id')
            print(f"✅ Outline key created successfully! Key ID: {key_id}")
            return access_url, key_id
        else:
            print(f"❌ Outline API error: {response.status_code} - {response.text}")
            # Try without any limit field for Unlimited
            if data_limit is None:
                print("🔄 Trying again with empty limit object...")
                data2 = {
                    "name": f"key_{key_name}",
                    "limit": {}
                }
                response2 = requests.post(
                    f"{OUTLINE_API_URL}access-keys",
                    json=data2,
                    verify=False,
                    timeout=30
                )
                if response2.status_code == 201:
                    result = response2.json()
                    access_url = result.get('accessUrl')
                    key_id = result.get('id')
                    print(f"✅ Outline key created successfully with empty limit! Key ID: {key_id}")
                    return access_url, key_id
            return None, None
            
    except requests.exceptions.Timeout:
        print("❌ Outline API timeout - server not responding")
        return None, None
    except requests.exceptions.ConnectionError as e:
        print(f"❌ Outline API connection error: {e}")
        return None, None
    except Exception as e:
        print(f"❌ Outline API exception: {e}")
        return None, None

def delete_outline_key(key_id: str):
    """Delete an Outline VPN key"""
    try:
        response = requests.delete(
            f"{OUTLINE_API_URL}access-keys/{key_id}",
            verify=False,
            timeout=30
        )
        if response.status_code == 204:
            print(f"✅ Outline key {key_id} deleted successfully")
            return True
        else:
            print(f"❌ Failed to delete key: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Delete key error: {e}")
        return False

def list_outline_keys():
    """List all Outline VPN keys"""
    try:
        response = requests.get(
            f"{OUTLINE_API_URL}access-keys",
            verify=False,
            timeout=30
        )
        if response.status_code == 200:
            result = response.json()
            keys = result.get('accessKeys', [])
            print(f"📡 Found {len(keys)} Outline keys")
            return keys
        else:
            print(f"❌ Failed to list keys: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ List keys error: {e}")
        return None

def test_outline_api():
    """Test Outline API connection"""
    print("🔍 Testing Outline API connection...")
    print(f"📡 API URL: {OUTLINE_API_URL}")
    
    try:
        response = requests.get(
            f"{OUTLINE_API_URL}access-keys",
            verify=False,
            timeout=10
        )
        print(f"📡 Response: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            keys = data.get('accessKeys', [])
            print(f"✅ Outline API is working! Found {len(keys)} keys.")
            if keys:
                print(f"📋 Sample key: {keys[0].get('name', 'N/A')}")
            return True
        else:
            print(f"❌ Outline API returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to Outline API: {e}")
        return False

if __name__ == "__main__":
    test_outline_api()