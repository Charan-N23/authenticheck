from flask import Flask, render_template, request
import os

# ----------------------------------------
# Flask App Setup
# ----------------------------------------

app = Flask(__name__)

# ----------------------------------------
# Upload Folder Setup
# ----------------------------------------

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Automatically create uploads folder
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ----------------------------------------
# Home Route
# ----------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ----------------------------------------
# Analyze Route
# ----------------------------------------

@app.route("/analyze", methods=["POST"])
def analyze():

    # --------------------------------
    # Get Form Data
    # --------------------------------

    product_name = request.form["product_name"]
    price = request.form["price"]
    category = request.form["category"]

    # --------------------------------
    # Get Uploaded Image
    # --------------------------------

    image = request.files["image"]

    # --------------------------------
    # Save Uploaded Image
    # --------------------------------

    image_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        image.filename
    )

    image.save(image_path)

    # --------------------------------
    # Gemini AI Integration (COMMENTED)
    # --------------------------------

    # from google import genai
    #
    # client = genai.Client(
    #     api_key="YOUR_API_KEY"
    # )
    #
    # prompt = f"""
    # Analyze this product carefully.
    #
    # Product Name: {product_name}
    # Price: {price}
    # Category: {category}
    #
    # Tell whether the product is:
    # - Original
    # - First Copy
    # - Second Copy
    # - Third Copy
    #
    # Also provide:
    # 1. Authenticity Score out of 100
    # 2. Product Classification
    # 3. Detailed Explanation
    # """
    #
    # response = client.models.generate_content(
    #     model="gemini-2.5-flash",
    #     contents=prompt
    # )
    #
    # ai_result = response.text

    # --------------------------------
    # Local Intelligent Analysis Logic
    # --------------------------------

    try:

        price_value = int(price)

        # --------------------------------
        # THIRD COPY
        # --------------------------------

        if price_value < 3000:

            badge = "Third Copy"
            badge_class = "fake-badge"

            ai_result = f"""
Authenticity Score: 25/100

Classification: Third Copy

Reason:
The price of {product_name} is extremely low for an original product in the {category} category.

This suggests the product is likely a low-quality counterfeit product.
"""

        # --------------------------------
        # FIRST COPY
        # --------------------------------

        elif price_value < 7000:

            badge = "First Copy"
            badge_class = "copy-badge"

            ai_result = f"""
Authenticity Score: 65/100

Classification: First Copy

Reason:
The price of {product_name} is moderately lower than expected market value.

The product may be a high-quality replica product.
"""

        # --------------------------------
        # ORIGINAL
        # --------------------------------

        else:

            badge = "Original"
            badge_class = "original-badge"

            ai_result = f"""
Authenticity Score: 90/100

Classification: Original

Reason:
The pricing appears consistent with genuine market pricing.

The product is likely authentic.
"""

    except:

        badge = "Invalid Input"
        badge_class = "fake-badge"

        ai_result = """
Invalid product price entered.
Please enter a valid numeric price.
"""

    # --------------------------------
    # Send Result To Frontend
    # --------------------------------

    return render_template(
        "result.html",
        ai_result=ai_result,
        image_name=image.filename,
        badge=badge,
        badge_class=badge_class
    )


# ----------------------------------------
# Run Flask App
# ----------------------------------------

if __name__ == "__main__":
    app.run(debug=True)