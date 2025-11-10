"""
Setup script for the E-commerce Analytics Agent
"""
import os
import sys
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit',
        'pandas',
        'google-generativeai',
        'plotly',
        'python-dotenv'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing.append(package)
    
    if missing:
        print("❌ Missing required packages:")
        for pkg in missing:
            print(f"   - {pkg}")
        print("\nPlease install them using:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All required packages are installed")
    return True

def check_env_file():
    """Check if .env file exists"""
    env_path = Path(".env")
    
    if not env_path.exists():
        print("⚠️  .env file not found")
        print("Creating .env.example template...")
        
        example_content = """# Google Gemini API Key
# Get your free API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: OpenRouter API Key (for alternative models)
OPENROUTER_API_KEY=

# Optional: OpenAI API Key (if using OpenAI models)
OPENAI_API_KEY=
"""
        
        with open(".env.example", "w") as f:
            f.write(example_content)
        
        print("✅ Created .env.example")
        print("\nPlease create a .env file with your API keys:")
        print("   cp .env.example .env")
        print("   # Then edit .env and add your GEMINI_API_KEY")
        return False
    
    # Check if API key is set
    from dotenv import load_dotenv
    load_dotenv()
    
    if not os.getenv("GEMINI_API_KEY"):
        print("⚠️  GEMINI_API_KEY not set in .env file")
        print("Please add your API key to the .env file")
        return False
    
    print("✅ .env file found and GEMINI_API_KEY is set")
    return True

def create_directories():
    """Create necessary directories"""
    directories = ["data"]
    
    for dir_name in directories:
        Path(dir_name).mkdir(exist_ok=True)
    
    print("✅ Created necessary directories")

def main():
    """Main setup function"""
    print("🚀 Setting up Maersk E-Commerce Analytics Agent...\n")
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print()
    
    # Create directories
    create_directories()
    
    print()
    
    # Check environment
    env_ok = check_env_file()
    
    print("\n" + "="*50)
    if env_ok:
        print("✅ Setup complete! You can now run the app:")
        print("   streamlit run app.py")
    else:
        print("⚠️  Setup incomplete. Please configure your .env file first.")
    print("="*50)

if __name__ == "__main__":
    main()

