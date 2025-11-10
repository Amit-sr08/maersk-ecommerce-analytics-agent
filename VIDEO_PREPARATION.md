# 🎥 Video Demo Preparation Guide (5-7 minutes)

## 📋 Pre-Recording Checklist

### ✅ Technical Setup
- [ ] **App is running smoothly** - Test all features before recording
- [ ] **API Key configured** - Ensure GEMINI_API_KEY is set in `.env`
- [ ] **Database loaded** - Data is loaded and accessible
- [ ] **Screen resolution** - Record in 1080p or higher
- [ ] **Audio quality** - Test microphone, ensure clear audio
- [ ] **Screen clean** - Close unnecessary apps, clear browser tabs
- [ ] **Internet stable** - For API calls during demo

### 📝 Content Preparation

#### 1. **Opening Pitch (1 minute)**
**Script:**
> "Hi, I'm Amit, and I've built a GenAI-powered analytics agent for Maersk that transforms how businesses interact with their e-commerce data. Instead of writing complex SQL queries, users can simply ask questions in plain English and get instant, intelligent insights with visualizations."

**What to show:**
- Clean UI interface
- Quick stats dashboard
- Professional appearance

---

#### 2. **Core Demo - Query Examples (2-3 minutes)**

**Example 1: Highest Selling Category (1 minute)**
- **Query:** "Which product category was the highest selling in the past 2 quarters?"
- **Actions:**
  1. Type the query
  2. Enable "Show SQL Queries" toggle
  3. Show the generated SQL
  4. Show the execution result
  5. Show the answer: "electronics"
  6. Show the visualization
- **Talking points:**
  - "The system automatically converts natural language to SQL"
  - "Notice it filters by delivered orders and uses revenue as the metric"
  - "The visualization is automatically generated"

**Example 2: Average Order Value (1 minute)**
- **Query:** "What is the average order value for items in the Electronics category?"
- **Actions:**
  1. Type the query
  2. Show the response with knowledge base enhancement
  3. Highlight the additional context provided
- **Talking points:**
  - "The system not only answers the question but adds business context"
  - "Knowledge base integration provides deeper insights"

**Example 3: Follow-up Question (30 seconds)**
- **Query:** "Which state has the most orders?"
- **Actions:**
  1. Show conversational memory working
  2. Show quick response
- **Talking points:**
  - "The system maintains conversation context"

---

#### 3. **Advanced Features (1-2 minutes)**

**Knowledge Base & Utilities:**
- **Location Lookup:** Show Brazilian ZIP code lookup
- **Translation:** Translate category name to Portuguese
- **Definitions:** Get business term definitions
- **Talking points:**
  - "Smart utilities enhance the user experience"
  - "External knowledge integration adds value"

**Visualizations:**
- Show different chart types (bar, line, pie)
- **Talking points:**
  - "Automatic visualization selection based on data type"

---

#### 4. **Technical Overview (1 minute)**

**Architecture Highlights:**
- **Modular Design:** Mention agent.py, data_loader.py, knowledge_base.py
- **Tech Stack:**
  - Google Gemini Pro for AI
  - Streamlit for UI
  - SQLite for data
  - Plotly for visualizations
- **Key Innovations:**
  - Conversational memory
  - Auto-visualization
  - Error recovery with retry logic
  - Knowledge integration

**Talking points:**
> "The architecture is modular and extensible. The agent uses Google Gemini for both SQL generation and response creation, with intelligent error recovery. The knowledge base adds external context, and the visualization layer automatically selects appropriate chart types."

---

#### 5. **Closing (30 seconds)**

**Summary:**
> "This system demonstrates not just technical capability, but a deep understanding of user needs. It's production-ready, well-documented, and designed for extensibility."

**Future Enhancements (optional):**
- Multi-language support
- Real-time data updates
- Advanced analytics
- Integration with more data sources

**Call to Action:**
> "Thank you for watching! The complete source code and documentation are available in the GitHub repository."

---

## 🎬 Recording Tips

### Software
- **Screen Recording:** OBS Studio, QuickTime (Mac), or ScreenRec
- **Audio:** Use a good microphone or headset
- **Editing:** iMovie, DaVinci Resolve, or Adobe Premiere (optional)

### Best Practices
1. **Practice first** - Run through the demo 2-3 times before recording
2. **Speak clearly** - Enunciate, don't rush
3. **Show, don't tell** - Let the product speak for itself
4. **Be natural** - Sound conversational, not scripted
5. **Highlight innovation** - Emphasize what makes this special
6. **Stay within time** - Aim for 5-7 minutes, max 8 minutes

### Screen Setup
- **Resolution:** 1920x1080 or higher
- **Frame rate:** 30fps minimum
- **Window size:** Make Streamlit window large and clear
- **Zoom:** Use browser zoom if needed for clarity

---

## 📊 Key Metrics to Highlight

### Functional Excellence
- ✅ Natural language query processing
- ✅ SQL generation and execution
- ✅ Intelligent response generation
- ✅ Automatic visualizations
- ✅ Conversational memory
- ✅ Knowledge base integration
- ✅ Smart utilities

### Technical Excellence
- ✅ Modular architecture
- ✅ Error handling and retry logic
- ✅ Thread-safe database connections
- ✅ Comprehensive documentation
- ✅ Clean, maintainable code

---

## 🎯 Demo Flow Summary

```
1. Introduction (1 min)
   └─ Problem → Solution → Value

2. Core Demo (2-3 min)
   ├─ Query 1: Highest selling category
   ├─ Query 2: Average order value
   └─ Query 3: Follow-up question

3. Advanced Features (1-2 min)
   ├─ Knowledge Base
   ├─ Utilities
   └─ Visualizations

4. Technical Overview (1 min)
   ├─ Architecture
   ├─ Tech Stack
   └─ Innovations

5. Closing (30 sec)
   └─ Summary + Future
```

---

## 💡 Pro Tips

1. **Start strong** - Hook viewers in the first 10 seconds
2. **Show SQL** - Demonstrates technical capability
3. **Show results** - Proves it actually works
4. **Be confident** - You built this, own it!
5. **Time yourself** - Practice with a timer
6. **Have backup** - Prepare alternative queries if one fails
7. **Test everything** - Run each query before recording

---

## 📁 Files to Keep in Repo

### Essential Files
- ✅ `README.md` - Main documentation
- ✅ `requirements.txt` - Dependencies
- ✅ `ARCHITECTURE.md` - Technical documentation
- ✅ `PROJECT_SUMMARY.md` - Project overview
- ✅ `VIDEO_DEMO_GUIDE.md` - Demo guide
- ✅ `QUICKSTART.md` - Setup instructions
- ✅ All `.py` files - Source code
- ✅ `data/` folder - Database and CSVs

### Optional Files
- `TEST_PROMPTS.md` - Can keep for reference
- `.gitignore` - For version control


---

## 🚀 Final Checklist Before Recording

- [ ] All features tested and working
- [ ] Example queries prepared and tested
- [ ] SQL toggle enabled for demo
- [ ] Screen recording software ready
- [ ] Audio tested and clear
- [ ] Screen is clean and professional
- [ ] Internet connection stable
- [ ] Script/talking points reviewed
- [ ] Timer ready (aim for 5-7 minutes)
- [ ] Backup queries prepared

**Good luck with your demo! 🎥✨**

---

## 🏗️ Architecture & Flow Diagrams

### System Architecture Diagram

```mermaid
graph TB
    User[👤 User] -->|Natural Language Query| UI[Streamlit UI<br/>app.py]
    UI -->|Query| Agent[ECommerceAgent<br/>agent.py]
    
    Agent -->|Generate SQL| LLM[Google Gemini Pro<br/>LLM]
    LLM -->|SQL Query| Agent
    
    Agent -->|Execute SQL| DB[(SQLite Database<br/>data/ecommerce.db)]
    DB -->|Query Results| Agent
    
    Agent -->|Enhance Response| KB[Knowledge Base<br/>knowledge_base.py]
    KB -->|Context| Agent
    
    Agent -->|Format Response| Viz[Visualizations<br/>visualizations.py]
    Viz -->|Charts| UI
    
    Agent -->|Response| UI
    UI -->|Display Results| User
    
    DataLoader[Data Loader<br/>data_loader.py] -->|Load Data| DB
    Utilities[Utilities<br/>utilities.py] -->|Helper Functions| UI
    
    style User fill:#e1f5ff
    style UI fill:#fff4e1
    style Agent fill:#ffe1f5
    style LLM fill:#e1ffe1
    style DB fill:#ffe1e1
    style KB fill:#f5e1ff
    style Viz fill:#e1f5e1
```

### Data Flow Diagram

```mermaid
sequenceDiagram
    participant User
    participant UI as Streamlit UI
    participant Agent as ECommerceAgent
    participant LLM as Google Gemini
    participant DB as SQLite DB
    participant KB as Knowledge Base
    participant Viz as Visualizations
    
    User->>UI: "Which category was highest selling?"
    UI->>Agent: Process Query
    Agent->>Agent: Check Conversation History
    
    Agent->>LLM: Generate SQL (with context)
    LLM-->>Agent: SQL Query
    
    Agent->>DB: Execute SQL
    DB-->>Agent: Query Results
    
    Agent->>KB: Enhance with Knowledge
    KB-->>Agent: Enhanced Context
    
    Agent->>Viz: Generate Chart
    Viz-->>Agent: Plotly Figure
    
    Agent->>UI: Formatted Response + Results + Chart
    UI->>User: Display Complete Answer
```

### Component Interaction Flow

```mermaid
graph LR
    A[User Query] --> B{Query Type?}
    
    B -->|Data Query| C[Agent.generate_sql]
    B -->|Utility| D[Utilities Module]
    B -->|Definition| E[Knowledge Base]
    
    C --> F[Gemini LLM]
    F --> G[SQL Query]
    G --> H[Execute on DB]
    H --> I[Results DataFrame]
    
    I --> J{Need Viz?}
    J -->|Yes| K[Auto Visualize]
    J -->|No| L[Format Response]
    
    K --> L
    E --> L
    D --> L
    
    L --> M[Display to User]
    
    style A fill:#e1f5ff
    style F fill:#e1ffe1
    style H fill:#ffe1e1
    style M fill:#fff4e1
```

---

## 📊 Architecture Explanation Points

### 1. **User Interface Layer (Streamlit)**
- **File**: `app.py`
- **Responsibility**: User interaction, display, and UI components
- **Key Features**: Chat interface, sidebar, visualizations, utilities

### 2. **Agent Layer (Core Intelligence)**
- **File**: `agent.py`
- **Responsibility**: Query processing, SQL generation, response creation
- **Key Features**: 
  - Natural language understanding
  - SQL generation via Gemini
  - Error recovery with retry logic
  - Conversation memory management

### 3. **LLM Integration (Google Gemini)**
- **Model**: `gemini-2.0-flash`
- **Uses**: 
  - SQL query generation from natural language
  - Human-readable response generation
  - Context-aware understanding

### 4. **Data Layer**
- **File**: `data_loader.py`
- **Database**: SQLite (`ecommerce.db`)
- **Responsibility**: Data loading, schema management, database operations

### 5. **Knowledge Base**
- **File**: `knowledge_base.py`
- **Responsibility**: External knowledge integration
- **Features**: Product insights, definitions, market trends

### 6. **Visualization Layer**
- **File**: `visualizations.py`
- **Library**: Plotly
- **Responsibility**: Automatic chart generation based on data type

### 7. **Utilities**
- **File**: `utilities.py`
- **Features**: Location lookup, translations, formatting

---

## 🎯 How to Explain Architecture in Video

### Quick Explanation (30 seconds):
> "The architecture follows a modular, layered approach. The Streamlit UI handles user interaction, the ECommerceAgent processes queries using Google Gemini to generate SQL, executes it against the SQLite database, and enhances responses with knowledge base integration. Visualizations are automatically generated, and the system maintains conversational memory throughout."

### Detailed Explanation (1-2 minutes):

**Step 1: User Input**
> "When a user asks a question, it flows through the Streamlit UI to the ECommerceAgent."

**Step 2: SQL Generation**
> "The agent uses Google Gemini to convert the natural language query into SQL. It includes conversation history for context, ensuring follow-up questions are understood."

**Step 3: Query Execution**
> "The generated SQL is executed against the SQLite database, which contains the e-commerce data. The agent handles errors with retry logic, attempting to fix SQL issues automatically."

**Step 4: Response Enhancement**
> "Results are enhanced with knowledge base integration, adding business context, definitions, and insights to make the response more valuable."

**Step 5: Visualization**
> "The visualization layer automatically selects appropriate chart types based on the data structure and generates interactive Plotly charts."

**Step 6: Display**
> "Finally, the formatted response, data table, and visualization are displayed to the user through the Streamlit interface."

---

## 📝 ASCII Art Diagram (Backup - if Mermaid doesn't render)

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                     │
│                    (Streamlit - app.py)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Chat Input   │  │ Sidebar      │  │ Visualizations│      │
│  └──────┬───────┘  └──────────────┘  └──────┬───────┘      │
└─────────┼─────────────────────────────────────┼─────────────┘
          │                                     │
          │ Query                               │ Response
          ▼                                     │
┌─────────────────────────────────────────────────────────────┐
│                  AGENT LAYER (agent.py)                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 1. Process Query                                     │  │
│  │ 2. Check Conversation History                       │  │
│  │ 3. Generate SQL (via Gemini)                        │  │
│  │ 4. Execute SQL                                      │  │
│  │ 5. Enhance Response (Knowledge Base)                │  │
│  │ 6. Generate Visualization                           │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────┬─────────────────────────────────────┬─────────────┘
          │                                     │
          │ SQL Generation                      │ Results
          ▼                                     │
┌─────────────────────────────────────────────────────────────┐
│              GOOGLE GEMINI PRO (LLM)                        │
│  • Natural Language → SQL Conversion                        │
│  • Response Generation                                      │
│  • Context Understanding                                    │
└─────────┬───────────────────────────────────────────────────┘
          │
          │ SQL Query
          ▼
┌─────────────────────────────────────────────────────────────┐
│              DATA LAYER (data_loader.py)                    │
│              SQLite Database (ecommerce.db)                  │
│  • Orders, Customers, Products, Order Items                 │
│  • Payments, Reviews                                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│           SUPPORTING MODULES                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Knowledge    │  │ Utilities    │  │Visualizations│      │
│  │ Base         │  │ (Location,   │  │ (Plotly)     │      │
│  │ (Context)    │  │ Translation)  │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

---

## 💬 FAQ: Why Streamlit?

### If Asked: "Why did you choose Streamlit?"

**Short Answer (30 seconds):**
> "I chose Streamlit because it allows rapid development of interactive data applications with minimal code. It's perfect for this use case because it provides built-in chat components, data visualization capabilities, and a clean UI out of the box. This let me focus on the core AI/ML functionality rather than spending time on frontend development."

**Detailed Answer (1-2 minutes):**

**1. Rapid Prototyping & Development**
- Streamlit enables building interactive web apps in Python without HTML/CSS/JavaScript
- Perfect for data science and ML applications
- Reduced development time from weeks to days

**2. Built-in Components for This Use Case**
- **Chat Interface**: `st.chat_message()` and `st.chat_input()` - perfect for conversational AI
- **Data Display**: `st.dataframe()` for showing query results
- **Visualizations**: Native Plotly integration for charts
- **Sidebar**: Easy navigation and settings panel
- **Metrics**: `st.metric()` for quick stats dashboard

**3. Python-First Approach**
- All code in Python - no context switching between languages
- Easy integration with pandas, numpy, and ML libraries
- Seamless connection to SQLite database

**4. User Experience**
- Clean, modern UI by default
- Responsive design
- Interactive widgets (buttons, inputs, toggles)
- Real-time updates without page refreshes

**5. Production Considerations**
- Easy deployment (Streamlit Cloud, Docker)
- Good performance for this scale
- Active community and documentation
- Free and open-source

**6. Alternative Considered**
- **Flask/FastAPI**: Would require more frontend work (HTML/CSS/JS)
- **Dash**: More complex, steeper learning curve
- **Gradio**: Good for ML demos but less flexible for complex UIs
- **Streamlit**: Best balance of simplicity and functionality

**Key Point:**
> "For a GenAI analytics agent, Streamlit was the ideal choice because it let me focus on the core innovation - the AI agent and SQL generation - rather than spending time on UI development. The built-in chat components and data visualization made it perfect for this conversational data analysis use case."

---

## 🎯 Other Potential Questions

### "Why Google Gemini instead of OpenAI?"
- **Answer:** "Gemini offers excellent performance for text generation and SQL tasks, with competitive pricing. It also provides good API reliability and was well-suited for this project's requirements. The system is designed to be model-agnostic, so it could easily be extended to support OpenAI or other models."

### "Why SQLite instead of PostgreSQL/MySQL?"
- **Answer:** "SQLite is perfect for this use case because it's lightweight, requires no server setup, and handles the dataset size efficiently. It's ideal for analytics workloads and makes the project easy to deploy and share. For production at scale, the architecture could easily be adapted to use PostgreSQL or other databases."

### "How does the conversational memory work?"
- **Answer:** "The agent maintains a conversation history list that stores previous queries and responses. When generating SQL, it includes relevant context from the conversation history in the prompt. This allows the system to understand follow-up questions and maintain context throughout the conversation."

### "What makes this different from ChatGPT with a database plugin?"
- **Answer:** "This is a specialized agent designed specifically for e-commerce analytics. It has domain-specific knowledge integration, automatic visualization generation, smart utilities for location and translation, and is optimized for SQL generation with error recovery. It's purpose-built for this use case rather than a general-purpose chatbot."

---
