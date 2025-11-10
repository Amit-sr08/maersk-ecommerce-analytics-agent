"""
Main Streamlit Application
E-commerce GenAI Agent System
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import DataLoader
from agent import ECommerceAgent
from knowledge_base import KnowledgeBase
from utilities import Utilities
from visualizations import Visualizations
from config import APP_TITLE, APP_SUBTITLE

# Page configuration
st.set_page_config(
    page_title="Maersk E-Commerce Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)



@st.cache_resource
def initialize_system():
    """Initialize the system components"""
    try:
        # Load data
        loader = DataLoader()
        tables = loader.load_dataset()
        conn = loader.create_database()
        schema = loader.get_schema()
        db_path = loader.db_path  # Get the database path
        
        # Close the initial connection - we'll create new ones per query
        conn.close()
        
        # Initialize agent with database path instead of connection
        agent = ECommerceAgent(db_path, schema)
        
        # Initialize utilities
        knowledge_base = KnowledgeBase()
        utilities = Utilities()
        visualizations = Visualizations()
        
        return {
            'agent': agent,
            'knowledge_base': knowledge_base,
            'utilities': utilities,
            'visualizations': visualizations,
            'loader': loader,
            'schema': schema
        }
    except Exception as e:
        st.error(f"Error initializing system: {e}")
        return None


def main():
    """Main application function"""
    st.title(APP_TITLE)
    st.markdown(APP_SUBTITLE)
    
    # Initialize system
    if 'system' not in st.session_state:
        with st.spinner("Initializing system and loading data..."):
            st.session_state.system = initialize_system()
            st.session_state.conversation_history = []
            st.session_state.show_sql = False
    
    if st.session_state.system is None:
        st.error("Failed to initialize system. Please check your configuration and try again.")
        st.stop()
    
    system = st.session_state.system
    
    # Check API key configuration
    from config import GEMINI_API_KEY
    if not GEMINI_API_KEY:
        st.warning("⚠️ **API Key Not Configured**: Please set `GEMINI_API_KEY` in your `.env` file to use the AI features.")
        st.info("""
        **To fix this:**
        1. Create a `.env` file in the project root
        2. Add: `GEMINI_API_KEY=your_api_key_here`
        3. Get your free API key from: https://makersuite.google.com/app/apikey
        4. Restart the app
        """)
    
    agent = system['agent']
    knowledge_base = system['knowledge_base']
    utilities = system['utilities']
    visualizations = system['visualizations']
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Show SQL toggle
        st.session_state.show_sql = st.checkbox("Show SQL Queries", value=st.session_state.show_sql)
        
        # Reload data button
        if st.button("🔄 Reload Data", use_container_width=True, help="Reload the database with updated data"):
            # Clear cache to force reload
            initialize_system.clear()
            st.session_state.system = initialize_system()
            st.session_state.conversation_history = []
            st.success("✅ Data reloaded! System refreshed with updated data.")
            st.rerun()
        
        # Clear conversation
        if st.button("🗑️ Clear Conversation", use_container_width=True):
            agent.clear_history()
            st.session_state.conversation_history = []
            st.rerun()
        
        st.divider()
        
        # Example queries
        st.header("💡 Example Queries")
        example_queries = [
            "Which product category was the highest selling in the past 2 quarters?",
            "What is the average order value for items in the Electronics category?",
            "Show me the top 10 customers by total purchase amount",
            "What is the distribution of order statuses?",
            "Which state has the most orders?",
            "What is the average review score by product category?",
            "Show me monthly sales trends",
            "What payment methods are most popular?",
            "Which products have the highest freight costs?",
            "What is the customer retention rate?"
        ]
        
        for i, query in enumerate(example_queries):
            if st.button(f"📌 {query[:50]}...", key=f"example_{i}", use_container_width=True):
                st.session_state.user_query = query
                st.rerun()
        
        st.divider()
        
        # System info
        st.header("ℹ️ System Info")
        st.info("""
        **Features:**
        - Natural language queries
        - Conversational memory
        - External knowledge integration
        - Smart visualizations
        - Location lookups
        - Translations
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Chat interface
        st.header("💬 Chat with Your Data")
        
        # Display conversation history
        if st.session_state.conversation_history:
            for entry in st.session_state.conversation_history:
                with st.chat_message("user"):
                    st.write(entry['user_query'])
                
                with st.chat_message("assistant"):
                    st.write(entry['response'])
                    
                    # Show SQL if enabled
                    if st.session_state.show_sql and entry.get('sql'):
                        with st.expander("🔍 View SQL Query & Execution Result", expanded=False):
                            st.code(entry['sql'], language='sql')
                            
                            # Execute the SQL and show result
                            if entry.get('sql'):
                                try:
                                    import sqlite3
                                    db_path = system['loader'].db_path
                                    conn = sqlite3.connect(db_path, check_same_thread=False)
                                    
                                    # Execute the SQL
                                    exec_df = pd.read_sql_query(entry['sql'], conn)
                                    conn.close()
                                    
                                    st.markdown("**Query Execution Result:**")
                                    if not exec_df.empty:
                                        st.dataframe(exec_df, use_container_width=True)
                                        st.caption(f"✅ Query executed successfully - {len(exec_df)} row(s) returned")
                                    else:
                                        st.info("⚠️ Query executed but returned no results")
                                except Exception as e:
                                    st.error(f"❌ Error executing query: {str(e)}")
                    
                    # Show results table if available
                    results = entry.get('results')
                    if results is not None and not results.empty:
                        st.dataframe(results, use_container_width=True)
                        
                        # Auto-generate visualization
                        if len(results) > 0:
                            try:
                                fig = visualizations.auto_visualize(
                                    entry['results'], 
                                    title=f"Visualization: {entry['user_query'][:50]}"
                                )
                                if fig:
                                    st.plotly_chart(fig, use_container_width=True)
                            except Exception as e:
                                st.debug(f"Visualization error: {e}")
        
        # Query input
        user_query = st.chat_input("Ask a question about your e-commerce data...")
        
        if user_query or 'user_query' in st.session_state:
            if 'user_query' in st.session_state:
                user_query = st.session_state.user_query
                del st.session_state.user_query
            
            # Process query
            with st.chat_message("user"):
                st.write(user_query)
            
            with st.chat_message("assistant"):
                # Check if it's a greeting or casual conversation
                greeting_keywords = ['hi', 'hello', 'hey', 'hii', 'hiii', 'greetings', 'good morning', 
                                   'good afternoon', 'good evening', 'howdy', 'sup', 'whats up']
                is_greeting = any(user_query.lower().strip().startswith(keyword) for keyword in greeting_keywords)
                
                # Check if it's off-topic (not related to e-commerce data)
                off_topic_keywords = [
                    'weather', 'time', 'date', 'news', 'joke', 'jokes', 'funny', 'tell me a story',
                    'what is your name', 'who are you', 'how are you', 'what can you do',
                    'calculate', 'math', 'solve', 'equation', 'recipe', 'cooking', 'sports',
                    'movie', 'music', 'game', 'play', 'entertainment', 'trivia', 'random fact'
                ]
                
                # Data-related keywords that indicate it's on-topic
                data_keywords = [
                    'order', 'product', 'customer', 'sales', 'revenue', 'category', 'payment',
                    'delivery', 'shipping', 'review', 'purchase', 'price', 'quantity', 'status',
                    'state', 'city', 'zip', 'quarter', 'month', 'year', 'trend', 'average',
                    'total', 'count', 'sum', 'distribution', 'top', 'highest', 'lowest', 'compare',
                    'show', 'list', 'find', 'what is', 'how many', 'which', 'where'
                ]
                
                query_lower = user_query.lower()
                is_off_topic = (
                    any(keyword in query_lower for keyword in off_topic_keywords) and
                    not any(keyword in query_lower for keyword in data_keywords)
                )
                
                # Also check for very short queries that don't seem data-related
                if len(user_query.strip().split()) <= 2 and not any(keyword in query_lower for keyword in data_keywords):
                    is_off_topic = True
                
                if is_greeting:
                    greeting_responses = [
                        "Hello! 👋 I'm your E-commerce Analytics Assistant. I can help you analyze your Brazilian e-commerce data. Try asking me questions like:\n\n"
                        "• \"Which product category was the highest selling in the past 2 quarters?\"\n"
                        "• \"What is the average order value?\"\n"
                        "• \"Show me the top 10 customers\"\n"
                        "• \"What is the distribution of order statuses?\"\n\n"
                        "What would you like to know about your data?",
                        
                        "Hi there! 🛒 I'm here to help you explore your e-commerce data. You can ask me questions in plain English, and I'll convert them to SQL queries and provide insights.\n\n"
                        "Some example queries:\n"
                        "• \"Which state has the most orders?\"\n"
                        "• \"What payment methods are most popular?\"\n"
                        "• \"Show me monthly sales trends\"\n\n"
                        "What would you like to analyze?",
                        
                        "Hey! 👋 Welcome to the E-commerce Analytics Agent. I can help you understand your business data through natural language queries.\n\n"
                        "Feel free to ask me anything about:\n"
                        "• Sales and revenue\n"
                        "• Product categories\n"
                        "• Customer behavior\n"
                        "• Order patterns\n"
                        "• And much more!\n\n"
                        "What would you like to explore?"
                    ]
                    import random
                    response = random.choice(greeting_responses)
                    st.write(response)
                    
                    # Store in history
                    st.session_state.conversation_history.append({
                        'user_query': user_query,
                        'response': response,
                        'sql': None,
                        'results': None
                    })
                elif is_off_topic:
                    off_topic_responses = [
                        "I'm an E-commerce Analytics Assistant focused on helping you analyze your Brazilian e-commerce data. 📊\n\n"
                        "I can help you with questions about:\n"
                        "• Orders, products, and customers\n"
                        "• Sales trends and revenue analysis\n"
                        "• Product categories and distributions\n"
                        "• Payment methods and order statuses\n"
                        "• Geographic data and customer locations\n\n"
                        "Try asking something like:\n"
                        "• \"What is the average order value?\"\n"
                        "• \"Which product category sells the most?\"\n"
                        "• \"Show me the top 10 customers\"",
                        
                        "I specialize in analyzing e-commerce data! 🛒\n\n"
                        "I can answer questions about your business data, but I'm not designed for general conversation or other topics.\n\n"
                        "Here are some example queries I can help with:\n"
                        "• \"What is the distribution of order statuses?\"\n"
                        "• \"Which state has the most orders?\"\n"
                        "• \"What payment methods are most popular?\"\n"
                        "• \"Show me monthly sales trends\"\n\n"
                        "What would you like to know about your e-commerce data?",
                        
                        "I'm here to help you explore your e-commerce data! 📈\n\n"
                        "I focus on data analysis questions related to:\n"
                        "• Sales and revenue metrics\n"
                        "• Product performance\n"
                        "• Customer behavior\n"
                        "• Order patterns\n"
                        "• Geographic insights\n\n"
                        "Feel free to ask me anything about your business data. For example:\n"
                        "• \"What is the highest selling product category?\"\n"
                        "• \"What is the average review score?\"\n"
                        "• \"Which products have the highest freight costs?\""
                    ]
                    import random
                    response = random.choice(off_topic_responses)
                    st.write(response)
                    
                    # Store in history
                    st.session_state.conversation_history.append({
                        'user_query': user_query,
                        'response': response,
                        'sql': None,
                        'results': None
                    })
                else:
                    with st.spinner("Analyzing your query..."):
                        # Query agent
                        result = agent.query(user_query)
                    
                    if result['success']:
                        # Enhance with knowledge base
                        enhanced_response = knowledge_base.enhance_query_context(
                            user_query, 
                            result['response']
                        )
                        st.write(enhanced_response)
                        
                        # Show SQL if enabled
                        if st.session_state.show_sql and result.get('sql'):
                            with st.expander("🔍 View SQL Query & Execution Result", expanded=False):
                                st.code(result['sql'], language='sql')
                                
                                # Execute the SQL and show result
                                if result.get('sql'):
                                    try:
                                        import sqlite3
                                        db_path = system['loader'].db_path
                                        conn = sqlite3.connect(db_path, check_same_thread=False)
                                        
                                        # Execute the SQL
                                        exec_df = pd.read_sql_query(result['sql'], conn)
                                        conn.close()
                                        
                                        st.markdown("**Query Execution Result:**")
                                        if not exec_df.empty:
                                            st.dataframe(exec_df, use_container_width=True)
                                            st.caption(f"✅ Query executed successfully - {len(exec_df)} row(s) returned")
                                        else:
                                            st.info("⚠️ Query executed but returned no results")
                                    except Exception as e:
                                        st.error(f"❌ Error executing query: {str(e)}")
                        
                        # Display results
                        query_results = result.get('results')
                        if query_results is not None and not query_results.empty:
                            st.subheader("📊 Results")
                            st.dataframe(query_results, use_container_width=True)
                            
                            # Create visualization
                            try:
                                fig = visualizations.auto_visualize(
                                    query_results,
                                    title=f"Analysis: {user_query[:60]}"
                                )
                                if fig:
                                    st.plotly_chart(fig, use_container_width=True)
                            except Exception as e:
                                st.debug(f"Visualization error: {e}")
                        
                        # Store in history
                        st.session_state.conversation_history.append({
                            'user_query': user_query,
                            'response': enhanced_response,
                            'sql': result.get('sql'),
                            'results': result.get('results')
                        })
                    else:
                        error_msg = result.get('error', 'Unknown error')
                        
                        # Check if it's an API key issue
                        if not result.get('sql'):
                            st.error("❌ **API Error**: Could not generate SQL query.")
                            st.info("""
                            **Possible causes:**
                            - Gemini API key not set or invalid
                            - API quota exceeded
                            - Network connectivity issue
                            
                            **Solution:**
                            - Check your `.env` file has `GEMINI_API_KEY=your_key`
                            - Verify the API key at https://makersuite.google.com/app/apikey
                            - Restart the app after updating the API key
                            """)
                        else:
                            st.error(f"❌ **SQL Error**: {error_msg}")
                            st.write(result.get('response', 'Could not process your query.'))
                        
                        if st.session_state.show_sql and result.get('sql'):
                            with st.expander("🔍 View SQL Query & Execution Result", expanded=False):
                                st.code(result['sql'], language='sql')
                                
                                # Execute the SQL and show result
                                if result.get('sql'):
                                    try:
                                        import sqlite3
                                        db_path = system['loader'].db_path
                                        conn = sqlite3.connect(db_path, check_same_thread=False)
                                        
                                        # Execute the SQL
                                        exec_df = pd.read_sql_query(result['sql'], conn)
                                        conn.close()
                                        
                                        st.markdown("**Query Execution Result:**")
                                        if not exec_df.empty:
                                            st.dataframe(exec_df, use_container_width=True)
                                            st.caption(f"✅ Query executed successfully - {len(exec_df)} row(s) returned")
                                        else:
                                            st.info("⚠️ Query executed but returned no results")
                                    except Exception as e:
                                        st.error(f"❌ Error executing query: {str(e)}")
                        
                        st.session_state.conversation_history.append({
                            'user_query': user_query,
                            'response': result.get('response', 'Error occurred'),
                            'sql': result.get('sql'),
                            'error': error_msg
                        })
    
    with col2:
        # Quick stats
        st.header("📈 Quick Stats")
        
        try:
            # Get some quick statistics - create new connection for thread safety
            import sqlite3
            db_path = system['loader'].db_path
            conn = None
            try:
                conn = sqlite3.connect(db_path, check_same_thread=False)
                
                stats_queries = {
                    "Total Orders": "SELECT COUNT(*) as count FROM orders",
                    "Total Customers": "SELECT COUNT(DISTINCT customer_id) as count FROM customers",
                    "Total Products": "SELECT COUNT(*) as count FROM products",
                    "Total Revenue": """
                        SELECT COALESCE(SUM(oi.price), 0) as revenue 
                        FROM order_items oi
                        JOIN orders o ON oi.order_id = o.order_id
                        WHERE o.order_status = 'delivered'
                    """,
                    "Avg Order Value": """
                        SELECT COALESCE(AVG(total), 0) as avg_value
                        FROM (
                            SELECT oi.order_id, SUM(oi.price) as total
                            FROM order_items oi
                            JOIN orders o ON oi.order_id = o.order_id
                            WHERE o.order_status = 'delivered'
                            GROUP BY oi.order_id
                        )
                    """
                }
                
                for stat_name, query in stats_queries.items():
                    try:
                        df = pd.read_sql_query(query, conn)
                        value = df.iloc[0, 0]
                        
                        if 'Revenue' in stat_name or 'Value' in stat_name:
                            display_value = utilities.format_currency(float(value))
                        else:
                            display_value = utilities.format_number(float(value), 0)
                        
                        st.metric(stat_name, display_value)
                    except Exception as e:
                        st.metric(stat_name, "N/A")
            finally:
                if conn:
                    conn.close()
        except Exception as e:
            st.error("Could not load statistics")
        
        st.divider()
        
        # Knowledge base info
        st.header("🧠 Knowledge Base")
        st.info("""
        The system includes:
        - Product category insights
        - Business term definitions
        - Market trends information
        - Location data
        """)
        
        # Section 1: Location Lookup
        st.header("📍 Location Lookup")
        zip_code = st.text_input(
            "Enter Brazilian ZIP Code (CEP)", 
            placeholder="01310-100", 
            key="zip_input",
            help="Enter a Brazilian postal code (CEP) in format XXXXX-XXX or XXXXXXXX"
        )
        
        if st.button("🔍 Lookup Location", key="location_lookup", use_container_width=True):
            if zip_code:
                location = utilities.get_location_info(zip_code)
                if location:
                    st.json(location)
                else:
                    st.warning("Location not found")
            else:
                st.warning("Please enter a ZIP code")
        
        st.divider()
        
        # Section 2: Translate Category
        st.header("🌐 Translate Category")
        category = st.text_input(
            "Enter category name", 
            placeholder="electronics", 
            key="category_input",
            help="Enter an English product category name to translate to Portuguese"
        )
        
        if st.button("🌐 Translate to Portuguese", key="translate", use_container_width=True):
            if category:
                translated = utilities.translate_category(category, 'pt')
                st.write(f"**Original:** {category}")
                st.write(f"**Portuguese:** {translated}")
            else:
                st.warning("Please enter a category name")
        
        st.divider()
        
        # Section 3: Get Definition
        st.header("📖 Get Definition")
        term = st.text_input(
            "Enter business term", 
            placeholder="average order value", 
            key="term_input",
            help="Enter a business or e-commerce term to get its definition"
        )
        
        if st.button("📚 Get Definition", key="definition", use_container_width=True):
            if term:
                definition = knowledge_base.get_definition(term)
                if definition:
                    st.write(f"**{term.title()}:**")
                    st.write(definition)
                else:
                    st.warning("Definition not found. Try a different term.")
            else:
                st.warning("Please enter a business term")


# Main entry point - Streamlit will execute this file
main()

