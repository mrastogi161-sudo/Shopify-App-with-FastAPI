from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Shopify Shipping Calculator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ShippingRequest(BaseModel):
    product_id: str
    zip_code: str


class ShippingResponse(BaseModel):
    price: int
    currency: str = "USD"
    zip_code: str
    product_id: str

SHIPPING_PRICES = {
    "75028": 1499,  
    "10001": 1699,  
    "90210": 1799,  
}

DEFAULT_PRICE = 1999 

@app.get("/")
async def root():
    return {
        "message": "Shopify Shipping Calculator API",
        "status": "running",
        "version": "1.0.0"
    }

@app.post("/api/calculate-shipping", response_model=ShippingResponse)
async def calculate_shipping(request: ShippingRequest):
    """
    Calculate shipping price based on product ID and ZIP code.
    
    - **product_id**: Shopify product ID
    - **zip_code**: Destination ZIP code
    """
  
    if not request.zip_code or len(request.zip_code) < 3:
        raise HTTPException(status_code=400, detail="Invalid ZIP code format")
    
    
    price = SHIPPING_PRICES.get(request.zip_code, DEFAULT_PRICE)
    
    return ShippingResponse(
        price=price,
        zip_code=request.zip_code,
        product_id=request.product_id
    )

@app.get("/api/shipping-rates")
async def get_shipping_rates():
    """
    Get all configured shipping rates (useful for debugging).
    """
    return {
        "rates": SHIPPING_PRICES,
        "default": DEFAULT_PRICE
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)