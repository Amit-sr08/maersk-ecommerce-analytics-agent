# Quick Start Guide

Get up and running in 5 minutes!

## Step 1: Get Your API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

## Step 2: Set Up Environment

```bash
# Clone or navigate to the project directory
cd Maersk_Assignment

# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo "GEMINI_API_KEY=your_api_key_here" > .env
# Or manually create .env and add: GEMINI_API_KEY=your_api_key_here
```

## Step 3: Run the Application

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Step 4: Try It Out!

Ask questions like:
- "Which product category was the highest selling in the past 2 quarters?"
- "What is the average order value?"
- "Show me the top 10 customers"

## Troubleshooting

### "API Key Error"
- Make sure your `.env` file exists in the project root
- Verify the API key is correct (no extra spaces)
- Check that you've activated your virtual environment

### "Module not found"
- Run: `pip install -r requirements.txt`
- Make sure you're in the virtual environment

### "Database error"
- Delete `data/ecommerce.db` and restart the app
- The system will regenerate sample data

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [ARCHITECTURE.md](ARCHITECTURE.md) for system design
- Explore the example queries in the sidebar
- Try the utility features (location lookup, translations, definitions)

Happy querying! 🚀

