# 🛒 Maersk E-Commerce Analytics Agent

A sophisticated GenAI-based agentic system that enables users to interact with Brazilian e-commerce data through natural language queries. Built with Google Gemini, this system provides intelligent data analysis, conversational memory, external knowledge integration, and smart utilities.

## ✨ Features

### Core Functionality
- **Natural Language Queries**: Ask questions in plain English about your e-commerce data
- **SQL Generation**: Automatically converts natural language to optimized SQL queries
- **Intelligent Responses**: Context-aware, human-readable answers with data insights
- **Conversational Memory**: Maintains context across multiple queries for richer interactions

### Advanced Features
- **External Knowledge Integration**: 
  - Product category insights and market trends
  - Business term definitions (AOV, CLV, CAC, etc.)
  - Seasonal patterns and industry context
  
- **Smart Utilities**:
  - Location lookups for Brazilian ZIP codes (CEP)
  - Category translations (English ↔ Portuguese)
  - Business term definitions
  - Currency and number formatting
  
- **Data Visualizations**:
  - Automatic chart generation based on query results
  - Interactive Plotly visualizations
  - Bar charts, line charts, pie charts, scatter plots
  - Time series analysis

- **Modern UI**:
  - Clean, intuitive Streamlit interface
  - Real-time chat interface
  - SQL query visibility toggle
  - Quick stats dashboard
  - Example queries for easy exploration

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────────┐
│                    Streamlit UI                         │
│              (User Interface Layer)                     │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                  ECommerceAgent                         │
│  (Natural Language → SQL → Results → Response)         │
└─────┬──────────────────────┬───────────────────┬────────┘
      │                      │                   │
┌─────▼──────┐    ┌─────────▼────────┐  ┌──────▼──────────┐
│ DataLoader │    │  KnowledgeBase   │  │  Visualizations │
│            │    │                  │  │                 │
│ - Load CSV │    │ - Product Info   │  │ - Auto Charts   │
│ - Create DB│    │ - Definitions    │  │ - Plotly        │
│ - Schema   │    │ - Market Trends  │  │ - Time Series   │
└────────────┘    └──────────────────┘  └─────────────────┘
      │
┌─────▼──────────┐
│ SQLite DB    │
│ (E-commerce  │
│  Data)       │
└──────────────┘
```

### Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **AI/ML**: Google Gemini Pro (via Google Generative AI)
- **Database**: SQLite (for structured data storage)
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Plotly
- **Utilities**: 
  - Geopy (location services)
  - PyCountry (country/state data)
  - BeautifulSoup (web scraping, if needed)

### Data Flow

1. **User Input**: Natural language query entered in chat interface
2. **Query Processing**: Agent uses Gemini to convert query to SQL
3. **SQL Execution**: Query executed against SQLite database
4. **Result Processing**: Results formatted and analyzed
5. **Response Generation**: Gemini generates human-readable response
6. **Knowledge Enhancement**: External knowledge added for context
7. **Visualization**: Automatic chart generation if applicable
8. **Memory Storage**: Conversation stored for context retention

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key (free from [Google AI Studio](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Maersk_Assignment
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```bash
   GEMINI_API_KEY=your_gemini_api_key_here
   
   # Optional: OpenRouter API key (for alternative models)
   # OPENROUTER_API_KEY=your_openrouter_api_key_here
   ```
   
   **Important**: Never commit your `.env` file to version control!
   
   **Note**: The system uses Google Gemini by default. OpenRouter is configured but not actively used in the current implementation. You can add it if you want to extend the system with alternative models.

5. **Download the dataset** (Optional)
   
   The system will create sample data automatically if the dataset is not found. To use the actual Brazilian E-commerce dataset:
   
   - Download from [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce/)
   - Extract CSV files to a `data/` directory
   - Update the `data_loader.py` to point to your CSV files

6. **Run the application**
   ```bash
   streamlit run app.py
   ```
   
   The app will open in your browser at `http://localhost:8501`

## 📖 Usage Examples

### Basic Queries

- "Which product category was the highest selling in the past 2 quarters?"
- "What is the average order value for items in the Electronics category?"
- "Show me the top 10 customers by total purchase amount"
- "What is the distribution of order statuses?"

### Advanced Queries

- "Compare sales between Q1 and Q2 of 2017"
- "Which state has the highest customer lifetime value?"
- "What is the correlation between product weight and freight cost?"
- "Show me monthly revenue trends with seasonality analysis"

### Utility Features

- **Location Lookup**: Enter a Brazilian ZIP code (CEP) to get location information
- **Translations**: Translate product categories between English and Portuguese
- **Definitions**: Get definitions of business terms (AOV, CLV, CAC, etc.)

## 🎯 Design Decisions

### 1. **Modular Architecture**
   - Separated concerns into distinct modules (agent, data_loader, knowledge_base, utilities, visualizations)
   - Easy to extend and maintain
   - Each component can be tested independently

### 2. **Conversational Memory**
   - Stores last N conversations for context
   - Enables follow-up questions and references
   - Improves query understanding over time

### 3. **SQL Generation with Retries**
   - Automatic SQL error detection and correction
   - Up to 3 retry attempts with error feedback
   - Ensures robust query execution

### 4. **External Knowledge Integration**
   - Pre-populated knowledge base for common queries
   - Extensible to API-based knowledge sources
   - Caching for performance

### 5. **Auto-Visualization**
   - Intelligent chart type selection based on data
   - Automatic formatting and styling
   - User-friendly visual insights

### 6. **Sample Data Generation**
   - System works out-of-the-box without dataset
   - Realistic sample data matching actual schema
   - Easy to test and demonstrate

## 🔒 Security & Best Practices

- **API Keys**: Never commit API keys to version control
- **Environment Variables**: Use `.env` file for sensitive configuration
- **SQL Injection**: All SQL is generated by the LLM, not user input
- **Error Handling**: Comprehensive error handling and user feedback
- **Data Privacy**: All data processing happens locally

## 📊 Dataset Schema

The system works with the Brazilian E-commerce dataset structure:

- **orders**: Order information and status
- **customers**: Customer demographics and location
- **products**: Product details and categories
- **order_items**: Order line items with pricing
- **payments**: Payment methods and installments
- **reviews**: Customer reviews and ratings

## 🚧 Future Enhancements

If given more time, here's what I would add:

### 1. **Enhanced AI Capabilities**
   - Multi-agent system for complex queries
   - Query planning and optimization
   - Confidence scoring for responses
   - Query suggestions based on data schema

### 2. **Advanced Analytics**
   - Predictive analytics (sales forecasting)
   - Anomaly detection
   - Customer segmentation
   - Recommendation engine

### 3. **Data Integration**
   - Real-time data updates
   - Multiple data source support
   - Data quality monitoring
   - Automated data validation

### 4. **User Experience**
   - Query history and favorites
   - Export results (CSV, PDF, Excel)
   - Custom dashboard creation
   - Scheduled reports

### 5. **Performance Optimization**
   - Query result caching
   - Database indexing optimization
   - Async query processing
   - Response streaming

### 6. **Enterprise Features**
   - User authentication and authorization
   - Role-based access control
   - Audit logging
   - API endpoints for integration

### 7. **Advanced Visualizations**
   - Custom chart builder
   - Interactive dashboards
   - Geographic visualizations (maps)
   - Real-time data streaming charts

### 8. **Knowledge Base Expansion**
   - Integration with external APIs (Wikipedia, product databases)
   - Machine learning for knowledge extraction
   - User-contributed knowledge
   - Knowledge graph construction

## 🐛 Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure `.env` file exists with `GEMINI_API_KEY`
   - Verify the API key is valid and has quota remaining

2. **Database Errors**
   - Delete `data/ecommerce.db` and restart the app
   - Check file permissions in the `data/` directory

3. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version (3.8+)

4. **Visualization Errors**
   - Some queries may not generate visualizations automatically
   - Check that results contain numeric data for charts

## 📝 License

This project is created for the Maersk internship assignment.

## 👤 Author

Created as part of the Maersk AI/ML Internship application process.

## 🙏 Acknowledgments

- Google Gemini for the AI capabilities
- Streamlit for the excellent UI framework
- Olist for the Brazilian E-commerce dataset
- The open-source community for amazing tools and libraries

---

**Note**: This is a demonstration project. For production use, additional security, scalability, and error handling measures should be implemented.

