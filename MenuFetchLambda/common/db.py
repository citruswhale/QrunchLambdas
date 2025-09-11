import os
from supabase import create_client

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_KEY = os.environ["SUPABASE_KEY"]

supabase_client = create_client(SUPABASE_URL, SUPABASE_KEY)

def fetch_menu_image(vendor_id):
    response = supabase_client.table("menu").select("image_url").eq("vendor_id", vendor_id).execute()
    if response.data:
        return response.data[0]["image_url"]
    return None
