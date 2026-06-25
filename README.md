# 🚀 Shopify Shipping Calculator

### A FastAPI-powered shipping calculator for Shopify stores

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [Shopify Integration](#-shopify-integration)
- [Testing](#-testing)
- [Troubleshooting](#-troubleshooting)
- [Project Status](#-project-status)
- [Quick Reference](#-quick-reference)
- [License](#-license)

---

## 📖 Overview

The **Shopify Shipping Calculator** is a custom application that adds location-based shipping price estimation to Shopify product pages. Customers can enter a ZIP code and instantly see the shipping price for that location, providing transparency and improving the shopping experience.

This project demonstrates:
- Custom Shopify theme integration
- FastAPI backend development
- Real-time API communication
- Dynamic pricing based on location

---

## ✨ Features

### Frontend Features
- ZIP code input field on product pages
- "Check Price" button with loading states
- Real-time price display
- Error handling for invalid ZIP codes
- Responsive design

### Backend Features
- FastAPI REST API
- CORS configured for Shopify
- Hardcoded pricing rules (extendable)
- Input validation
- Interactive API documentation (Swagger UI)
- Health check endpoint

### Integration Features
- Shopify Liquid templating
- JavaScript API integration
- ngrok tunneling for local development
- Product ID capture
- Dynamic price updates

---

## 🏗️ Architecture

### Data Flow

1. **Customer Interaction** — User enters ZIP code on product page
2. **Data Collection** — JavaScript captures product ID and ZIP code
3. **API Request** — POST request sent to ngrok URL
4. **Tunneling** — ngrok forwards to local FastAPI server
5. **Processing** — FastAPI validates input and applies pricing rules
6. **Response** — Price returned as JSON
7. **Display** — JavaScript updates UI with calculated price

### Request/Response Format

**Request:**
```json
POST /api/calculate-shipping
{
    "product_id": "123456789",
    "zip_code": "75028"
}
```

**Response:**
```json
{
    "price": 1499,
    "currency": "USD",
    "zip_code": "75028",
    "product_id": "123456789"
}
```

> **Note:** Prices are stored in cents for accuracy. The frontend converts to dollars (e.g., `1499` = `$14.99`).

---

## 🔧 Prerequisites

### Required Software

| Software | Version | Purpose |
|---|---|---|
| Python | 3.9+ | Backend development |
| Git | Latest | Version control |
| Shopify Partner Account | – | Development store |
| ngrok | Latest | Tunnel local server |
| VS Code | Latest | Code editing (recommended) |

### Required Accounts

**Shopify Partner Account**
- Sign up at: https://partners.shopify.com
- Free to create
- Allows development store creation

**ngrok Account** ⚠️ **IMPORTANT**
- Sign up at: https://ngrok.com
- Free account available
- **Authentication required** — you must authenticate ngrok before use
- After signing up, you'll receive an auth token, which is required for creating stable tunnels

---

## 📦 Installation

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd shopify-shipping-calculator
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Verify Installation
```bash
python --version
pip list | grep fastapi
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# .env
DEFAULT_PRICE=1999
CORS_ORIGINS=https://your-store.myshopify.com,https://*.ngrok.io
NGROK_AUTH_TOKEN=your_ngrok_auth_token
```

### Pricing Rules Configuration

Edit `main.py` to modify pricing rules:

```python
SHIPPING_PRICES = {
    "75028": 1499,  # $14.99 - Texas
    "10001": 1699,  # $16.99 - NYC
    "90210": 1799,  # $17.99 - California
    # Add more ZIP codes here
}
DEFAULT_PRICE = 1999  # $19.99
```

### CORS Configuration

Update allowed origins in `main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://*.myshopify.com",  # Your store
        "https://*.ngrok.io",       # ngrok tunnel
        "http://localhost:8000"     # Local testing
    ],
    # ...
)
```

---

## 🚀 Running the Application

### Step 1: Authenticate ngrok ⚠️

**IMPORTANT:** You must authenticate ngrok before use.

```bash
# Install ngrok (if not already installed)
# Download from: https://ngrok.com/download

# Authenticate with your auth token
ngrok config add-authtoken YOUR_AUTH_TOKEN

# Verify authentication
ngrok --version
```

> **Where to find your auth token:** Log in to ngrok.com → Dashboard → Your Authtoken

### Step 2: Start the FastAPI Server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output:**
```text
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345]
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 3: Start the ngrok Tunnel

Open a new terminal window:
```bash
ngrok http 8000
```

**Expected Output:**
```text
Session Status                online
Account                       Your Name (Plan: Free)
Version                       3.x.x
Region                        United States (us)
Web Interface                 http://127.0.0.1:4040
Forwarding                    https://your-app.ngrok.io -> http://localhost:8000
```

Copy the ngrok URL (e.g., `https://abc123.ngrok.io`).

### Step 4: Update Shopify Integration

Update the `API_URL` in your Shopify theme JavaScript with your ngrok URL:

```javascript
const API_URL = 'https://your-ngrok-url.ngrok.io';  // Replace with your URL
```

### Step 5: Verify Everything Works

**Test locally:**
```bash
curl http://localhost:8000
```
**Expected response:**
```json
{"message":"Shopify Shipping Calculator API","status":"running","version":"1.0.0"}
```

**Test via ngrok:**
```bash
curl https://your-ngrok-url.ngrok.io
```

**Test the endpoint:**
```bash
curl -X POST https://your-ngrok-url.ngrok.io/api/calculate-shipping \
  -H "Content-Type: application/json" \
  -d '{"product_id":"123","zip_code":"75028"}'
```
**Expected response:**
```json
{"price":1499,"currency":"USD","zip_code":"75028","product_id":"123"}
```

---

## 🛍️ Shopify Integration

### Step 1: Create a Development Store
1. Log in to Shopify Partners
2. Go to **Stores → Add Store → Development Store**
3. Fill in store details
4. Note your store URL: `your-store.myshopify.com`

### Step 2: Add a Sample Product
1. Go to your store admin
2. **Products → Add product**
3. Create a test product
4. Note the Product ID from the URL

### Step 3: Customize the Theme
1. **Online Store → Themes → Actions → Edit code**
2. Open `product.liquid` or `main-product.liquid`
3. Add the HTML for the shipping calculator (see below)
4. Add the JavaScript integration (see below)
5. Save changes

### Complete Integration Code

Add this to your `product.liquid` file:

```html
<!-- Shipping Calculator HTML -->
<div id="shipping-calculator" style="margin: 20px 0; padding: 15px; border: 1px solid #e1e1e1; border-radius: 4px;">
    <h4>Calculate Shipping</h4>
    <div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap;">
        <input
            type="text"
            id="zipCodeInput"
            placeholder="Enter ZIP code"
            maxlength="10"
            style="padding: 8px 12px; border: 1px solid #ccc; border-radius: 4px; width: 150px;"
        >
        <button
            id="checkPriceBtn"
            style="padding: 8px 20px; background: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer;"
        >
            Check Price
        </button>
        <div id="shippingResult" style="margin-left: 10px; font-weight: bold;"></div>
    </div>
    <div id="shippingError" style="color: red; margin-top: 5px; display: none;"></div>
</div>

<script>
document.addEventListener('DOMContentLoaded', function() {
    const zipInput = document.getElementById('zipCodeInput');
    const checkBtn = document.getElementById('checkPriceBtn');
    const resultDiv = document.getElementById('shippingResult');
    const errorDiv = document.getElementById('shippingError');

    // Get product ID from Shopify
    const productId = {{ product.id | json }};

    // IMPORTANT: Replace with your ngrok URL
    const API_URL = 'https://your-ngrok-url.ngrok.io';

    async function checkShippingPrice() {
        const zipCode = zipInput.value.trim();

        // Clear previous results
        resultDiv.innerHTML = '';
        errorDiv.style.display = 'none';
        errorDiv.innerHTML = '';

        // Validate ZIP code
        if (!zipCode || zipCode.length < 3) {
            errorDiv.textContent = 'Please enter a valid ZIP code';
            errorDiv.style.display = 'block';
            return;
        }

        // Show loading state
        checkBtn.disabled = true;
        checkBtn.textContent = 'Checking...';
        resultDiv.innerHTML = 'Calculating...';

        try {
            const response = await fetch(`${API_URL}/api/calculate-shipping`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    product_id: productId.toString(),
                    zip_code: zipCode
                })
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Failed to calculate shipping');
            }

            const data = await response.json();
            const priceInDollars = (data.price / 100).toFixed(2);

            resultDiv.innerHTML = `
                <span style="color: #28a745; font-size: 1.1em;">
                    Shipping: $${priceInDollars}
                </span>
                <span style="font-size: 0.8em; color: #666; display: block; margin-top: 5px;">
                    (ZIP: ${data.zip_code})
                </span>
            `;

        } catch (error) {
            errorDiv.textContent = error.message || 'Error calculating shipping. Please try again.';
            errorDiv.style.display = 'block';
            resultDiv.innerHTML = '';
        } finally {
            checkBtn.disabled = false;
            checkBtn.textContent = 'Check Price';
        }
    }

    // Event listeners
    checkBtn.addEventListener('click', checkShippingPrice);
    zipInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            checkShippingPrice();
        }
    });

    console.log('Shipping calculator ready!');
    console.log('Product ID:', productId);
});
</script>
```

---

## 🧪 Testing

### Test Cases

| Test Case | ZIP Code | Expected Price |
|---|---|---|
| Texas | 75028 | $14.99 |
| NYC | 10001 | $16.99 |
| California | 90210 | $17.99 |
| Default | 12345 | $19.99 |
| Invalid | abcde | Error |
| Empty | (blank) | Error |

### Manual Testing Steps

**Backend Testing**
```bash
# Health check
curl http://localhost:8000

# Test endpoint
curl -X POST http://localhost:8000/api/calculate-shipping \
  -H "Content-Type: application/json" \
  -d '{"product_id":"123","zip_code":"75028"}'
```

**API Documentation Testing**
- Open browser to: `http://localhost:8000/docs`
- Use Swagger UI to test the endpoint

**Frontend Testing**
- Open the Shopify product page
- Enter test ZIP codes
- Verify prices display correctly

### Automated Testing (Future Enhancement)

Add tests in `test_main.py`:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_calculate_shipping():
    response = client.post(
        "/api/calculate-shipping",
        json={"product_id": "123", "zip_code": "75028"}
    )
    assert response.status_code == 200
    assert response.json()["price"] == 1499
```

---

## 📁 Project Structure

```text
shopify-shipping-calculator/
│
├── main.py              # FastAPI application (backend)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (optional)
├── README.md            # Project documentation
└── venv/                # Virtual environment (not in git)
```

### requirements.txt
```text
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-dotenv==1.0.0
```

### main.py (Complete Backend)
```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re

app = FastAPI(title="Shopify Shipping Calculator")

# CORS for Shopify and ngrok
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://*.myshopify.com",
        "https://*.ngrok.io",
        "http://localhost:8000"
    ],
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

# Hardcoded pricing rules (as per demo requirements)
SHIPPING_PRICES = {
    "75028": 1499,  # $14.99
    "10001": 1699,  # $16.99
    "90210": 1799,  # $17.99
}
DEFAULT_PRICE = 1999  # $19.99

@app.get("/")
async def root():
    return {
        "message": "Shopify Shipping Calculator API",
        "status": "running",
        "version": "1.0.0"
    }

@app.post("/api/calculate-shipping", response_model=ShippingResponse)
async def calculate_shipping(request: ShippingRequest):
    # Validate ZIP code format
    if not re.match(r'^\d{5}(-\d{4})?$', request.zip_code):
        raise HTTPException(
            status_code=400,
            detail="Invalid ZIP code format. Please use 5-digit or ZIP+4 format."
        )

    # Get price from hardcoded rules or use default
    price = SHIPPING_PRICES.get(request.zip_code, DEFAULT_PRICE)

    return ShippingResponse(
        price=price,
        zip_code=request.zip_code,
        product_id=request.product_id
    )

@app.get("/api/shipping-rates")
async def get_shipping_rates():
    return {
        "exact_matches": SHIPPING_PRICES,
        "default_price": DEFAULT_PRICE
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---

## 🔧 Troubleshooting

### Issue: ngrok Authentication Required

**Error:**
```text
ERROR:  Authentication failed: You need to sign up for an ngrok account and authenticate first.
```

**Solution:**
```bash
# Sign up at https://ngrok.com
# Then authenticate
ngrok config add-authtoken YOUR_AUTH_TOKEN

# Verify
ngrok --version
```

### Issue: "Failed to fetch" Error

**Cause:**
- FastAPI server not running
- Wrong ngrok URL in JavaScript
- CORS not configured correctly

**Solution:**
- Verify FastAPI is running: `uvicorn main:app --reload`
- Check the ngrok URL is correct in JavaScript
- Ensure CORS allows `*.ngrok.io`

### Issue: CORS Error in Browser

**Cause:** CORS middleware not configured properly

**Solution:**
```python
# Add your store URL to CORS origins
allow_origins=[
    "https://your-store.myshopify.com",
    "https://*.ngrok.io"
]
```

### Issue: Price Not Displaying

**Cause:**
- JavaScript error
- Wrong element IDs

**Solution:**
- Check the browser console (F12)
- Verify element IDs match
- Add `console.log` statements for debugging

### Issue: 400 Bad Request

**Cause:** Invalid ZIP code format

**Solution:**
- Use 5-digit ZIP codes
- Validate input before sending

### Issue: ngrok URL Changes Every Session

**Cause:** Free ngrok plans assign a new URL on every restart

**Solution:**
- Update the JavaScript `API_URL` each time you restart ngrok
- Or upgrade to a paid ngrok plan for a static domain (~$8/month)

### Quick Diagnostic Commands

```bash
# Check FastAPI status
curl http://localhost:8000

# Check ngrok status
curl https://your-ngrok-url.ngrok.io

# Test endpoint
curl -X POST http://localhost:8000/api/calculate-shipping \
  -H "Content-Type: application/json" \
  -d '{"product_id":"123","zip_code":"75028"}'

# Check ngrok authentication
ngrok --version
```

---

## 📊 Project Status

### ✅ Completed Features
- FastAPI backend with hardcoded pricing
- Shopify theme integration
- ZIP code input and validation
- Price display with dynamic updates
- CORS configuration for Shopify
- Error handling
- Loading states
- ngrok tunneling
- Three test ZIP codes with different prices
- Default price for unlisted ZIP codes
- API documentation (Swagger UI)

### 🚀 Future Enhancements
- Database integration for pricing rules
- Weight-based shipping calculation
- Real shipping carrier APIs (UPS, FedEx)
- Admin interface for price management
- Caching for frequently requested ZIP codes
- Rate limiting
- Unit and integration tests
- CI/CD pipeline
- Monitoring and logging

---

## 📋 Quick Reference

### Quick Start Commands
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Authenticate ngrok
ngrok config add-authtoken YOUR_AUTH_TOKEN

# 3. Start FastAPI (Terminal 1)
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 4. Start ngrok (Terminal 2)
ngrok http 8000

# 5. Copy the ngrok URL and update the Shopify theme JavaScript
# 6. Test on the Shopify product page
```

### Checklist Before Demo
- [ ] FastAPI server running
- [ ] ngrok authenticated and running
- [ ] `API_URL` updated in Shopify theme
- [ ] All test ZIP codes work
- [ ] Product page shows calculator
- [ ] Network requests work
- [ ] Error handling works
- [ ] Swagger UI accessible

### Quick Links

| Resource | URL |
|---|---|
| Shopify Partners | https://partners.shopify.com |
| ngrok | https://ngrok.com |
| FastAPI Docs | https://fastapi.tiangolo.com |
| Python | https://python.org |

---

## 📝 License

This project is for demonstration purposes. All rights reserved.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com) — Modern Python web framework
- [Shopify](https://www.shopify.com) — E-commerce platform
- [ngrok](https://ngrok.com) — Public tunneling service
- [Uvicorn](https://www.uvicorn.org) — ASGI server

## 📞 Support

For issues or questions:
- Create an issue in the GitHub repository
- Refer to the [Troubleshooting](#-troubleshooting) section above
- Check the official documentation: [FastAPI Docs](https://fastapi.tiangolo.com) · [Shopify Dev Docs](https://shopify.dev) · [ngrok Docs](https://ngrok.com/docs)

## ScreenShots
<img width="1872" height="960" alt="image" src="https://github.com/user-attachments/assets/10b218e2-5c31-4b32-80a3-18c6e9dae55b" />
<img width="1912" height="909" alt="image" src="https://github.com/user-attachments/assets/835f9c66-a395-458c-8b1a-c087a3030a1e" />

