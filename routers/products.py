from fastapi import APIRouter, Query
from my_ecommerce_backend.database import collection

router = APIRouter()

@router.get("/products")
async def get_all_products(
    category: str = None,
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of items to return"),
    sort_by: str = Query("price", description="Field to sort by (e.g., price, discount)"),
    sort_order: str = Query("asc", description="Sort order: asc or desc"),
):
    query = {}

    # Main category mapping to actual DB categories
    category_map = {
        "men": ["tshirts", "shirts", "jeans", "jackets"],
        "women": ["dresses", "tops", "skirts", "handbags"],
        "kids": ["kid_tshirts", "kid_shorts", "kid_shoes", "kid_toys"]
    }

    if category:
        category_lower = category.lower()
        if category_lower in category_map:
            query["category"] = {"$in": category_map[category_lower]}
        else:
            # fallback to partial case-insensitive match
            query["category"] = {"$regex": category, "$options": "i"}

    sort_direction = 1 if sort_order.lower() == "asc" else -1

    #cursor = products_collection.find(query).sort(sort_by, sort_direction).skip(skip).limit(limit)

    products = list(
        collection.find(query)
        .sort([(sort_by, sort_direction)])
        .skip(skip)
        .limit(limit)
    )

    print("DEBUG: First product from DB:", products[0])
    

    for p in products:
        p["_id"] = str(p["_id"])
        

    
    

    return {"products": products}
