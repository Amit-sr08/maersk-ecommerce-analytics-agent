"""
GenAI Agent for E-commerce Data Analysis
Handles natural language to SQL conversion and intelligent responses
"""
import sqlite3
import json
import re
from typing import List, Dict, Optional, Tuple
import logging
from datetime import datetime
import pandas as pd
import google.generativeai as genai
from config import GEMINI_API_KEY, DEFAULT_MODEL, MAX_SQL_RETRIES

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ECommerceAgent:
    """Intelligent agent for querying e-commerce data"""
    
    def __init__(self, db_path: str, schema: str):
        self.db_path = db_path  # Store path instead of connection for thread safety
        self.schema = schema
        self.conversation_history: List[Dict] = []
        
        # Initialize Gemini
        if GEMINI_API_KEY:
            try:
                genai.configure(api_key=GEMINI_API_KEY)
                self.model = genai.GenerativeModel(DEFAULT_MODEL)
                logger.info(f"Gemini model '{DEFAULT_MODEL}' initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Gemini: {e}")
                self.model = None
        else:
            logger.warning("GEMINI_API_KEY not found. Some features may not work.")
            self.model = None
    
    def get_system_prompt(self) -> str:
        """Get system prompt for the agent"""
        return f"""You are an intelligent data analyst assistant for a Brazilian e-commerce platform. 
Your role is to help users understand their business data by converting natural language questions into SQL queries.

Database Schema:
{self.schema}

Rules:
1. Always generate valid SQLite SQL queries
2. Use proper JOINs when querying across multiple tables
3. Handle date filtering correctly (use date functions for comparisons)
4. Return meaningful column names in results
5. For aggregations, use appropriate functions (SUM, AVG, COUNT, etc.)
6. If the query involves time periods (quarters, months), calculate them from order_purchase_timestamp
7. Be careful with NULL values - use COALESCE or handle them appropriately
8. When asked about "past 2 quarters", calculate from the most recent date in the data
9. CRITICAL: When using aggregate functions (MAX, MIN, AVG, SUM, COUNT) in WHERE clauses, you MUST use a subquery. 
   For example, instead of: WHERE date >= date(MAX(timestamp), '-6 months')
   Use: WHERE date >= date((SELECT MAX(timestamp) FROM table_name), '-6 months')
10. For date comparisons with aggregates, always use subqueries to get the aggregate value first
11. CRITICAL: When calculating sales, revenue, or "highest selling", ALWAYS filter by order_status = 'delivered' 
    to exclude canceled, processing, or shipped orders. Only count completed/delivered orders as actual sales.
12. When asked about "highest selling" or "best selling", use SUM(price) for revenue, not COUNT(*) for order count.
    Revenue (total sales amount) is the standard metric for "highest selling" in business.

Common table relationships:
- orders.customer_id -> customers.customer_id
- order_items.order_id -> orders.order_id
- order_items.product_id -> products.product_id
- payments.order_id -> orders.order_id
- reviews.order_id -> orders.order_id

Important: Only return the SQL query, nothing else. Do not include markdown formatting or explanations."""

    def generate_sql(self, user_query: str, context: Optional[str] = None) -> str:
        """Generate SQL query from natural language"""
        if not self.model:
            logger.error("Model not initialized. Check GEMINI_API_KEY.")
            return None
        
        prompt = self.get_system_prompt()
        
        if context:
            prompt += f"\n\nPrevious context: {context}"
        
        prompt += f"\n\nUser question: {user_query}\n\nSQL Query:"
        
        try:
            response = self.model.generate_content(prompt)
            
            # Handle different response formats
            if hasattr(response, 'text') and response.text:
                sql = response.text.strip()
            elif hasattr(response, 'candidates') and len(response.candidates) > 0:
                if hasattr(response.candidates[0], 'content'):
                    if hasattr(response.candidates[0].content, 'parts'):
                        sql = response.candidates[0].content.parts[0].text.strip()
                    else:
                        sql = str(response.candidates[0].content).strip()
                else:
                    sql = str(response.candidates[0]).strip()
            else:
                logger.error(f"Unexpected response format: {type(response)} - {response}")
                return None
            
            if not sql:
                logger.error("Empty SQL response from model")
                return None
            
            # Clean up SQL (remove markdown if present)
            sql = re.sub(r'```sql\n?', '', sql)
            sql = re.sub(r'```\n?', '', sql)
            sql = sql.strip()
            
            # Remove any leading/trailing quotes
            sql = sql.strip('"').strip("'")
            
            logger.info(f"Generated SQL: {sql}")
            return sql
        except Exception as e:
            logger.error(f"Error generating SQL: {e}", exc_info=True)
            return None
    
    def execute_sql(self, sql: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
        """Execute SQL query and return results"""
        # Create a new connection for each query to avoid thread safety issues
        try:
            conn = sqlite3.connect(self.db_path, check_same_thread=False)
            try:
                df = pd.read_sql_query(sql, conn)
                return df, None
            finally:
                conn.close()
        except Exception as e:
            error_msg = str(e)
            logger.error(f"SQL execution error: {error_msg}")
            return None, error_msg
    
    def generate_response(self, user_query: str, query_results: Optional[pd.DataFrame], 
                         sql_query: str, error: Optional[str] = None) -> str:
        """Generate natural language response from query results"""
        if not self.model:
            if error:
                return f"I encountered an error: {error}"
            if query_results is not None and not query_results.empty:
                return f"Here are the results:\n{query_results.to_string()}"
            return "I couldn't process your query."
        
        prompt = f"""You are a helpful data analyst. Based on the SQL query and results, provide a clear, 
concise answer to the user's question. If there are results, summarize them meaningfully. 
If there's an error, explain what went wrong in simple terms.

User's question: {user_query}
SQL Query executed: {sql_query}
"""
        
        if error:
            prompt += f"\nError: {error}\nPlease explain what went wrong and suggest how to fix it."
        elif query_results is not None:
            if query_results.empty:
                prompt += "\nQuery returned no results. Explain this to the user."
            else:
                prompt += f"\nQuery Results:\n{query_results.to_string()}\n\nProvide a clear summary of these results."
        else:
            prompt += "\nNo results were returned."
        
        prompt += "\n\nYour response:"
        
        try:
            response = self.model.generate_content(prompt)
            
            # Handle different response formats
            if hasattr(response, 'text') and response.text:
                return response.text.strip()
            elif hasattr(response, 'candidates') and len(response.candidates) > 0:
                if hasattr(response.candidates[0], 'content'):
                    if hasattr(response.candidates[0].content, 'parts'):
                        return response.candidates[0].content.parts[0].text.strip()
                    else:
                        return str(response.candidates[0].content).strip()
                else:
                    return str(response.candidates[0]).strip()
            else:
                logger.error(f"Unexpected response format: {type(response)}")
                if error:
                    return f"I encountered an error: {error}"
                if query_results is not None and not query_results.empty:
                    return f"Here are the results:\n{query_results.to_string()}"
                return "I couldn't generate a response."
        except Exception as e:
            logger.error(f"Error generating response: {e}", exc_info=True)
            if error:
                return f"I encountered an error: {error}"
            if query_results is not None and not query_results.empty:
                return f"Here are the results:\n{query_results.to_string()}"
            return f"I couldn't generate a response. Error: {str(e)}"
    
    def query(self, user_query: str) -> Dict:
        """Main query method - processes user query end-to-end"""
        # Get recent conversation context
        context = self._get_recent_context()
        
        # Generate SQL
        sql_query = self.generate_sql(user_query, context)
        
        if not sql_query:
            return {
                "success": False,
                "response": "I couldn't generate a SQL query. Please rephrase your question.",
                "sql": None,
                "results": None
            }
        
        # Execute SQL with retries
        query_results = None
        error = None
        
        for attempt in range(MAX_SQL_RETRIES):
            query_results, error = self.execute_sql(sql_query)
            
            if error and attempt < MAX_SQL_RETRIES - 1:
                # Try to fix the SQL
                logger.info(f"Retrying SQL generation (attempt {attempt + 1})")
                
                # Create a more specific fix prompt for aggregate function errors
                fix_prompt = f"""The SQL query failed with error: {error}

SQL Query:
{sql_query}

IMPORTANT FIXING RULES:
1. If the error mentions "misuse of aggregate" or "MAX()" or "MIN()" or "AVG()" or "COUNT()" in WHERE clause, 
   you MUST use a subquery. For example:
   - WRONG: WHERE date >= date(MAX(timestamp), '-6 months')
   - CORRECT: WHERE date >= date((SELECT MAX(timestamp) FROM orders), '-6 months')
2. Aggregate functions cannot be used directly in WHERE clauses - always use subqueries
3. For date calculations with aggregates, first get the aggregate value in a subquery, then use it

Generate a corrected SQL query that fixes the error:"""
                
                try:
                    fix_response = self.model.generate_content(fix_prompt)
                    
                    # Handle different response formats
                    if hasattr(fix_response, 'text') and fix_response.text:
                        sql_query = fix_response.text.strip()
                    elif hasattr(fix_response, 'candidates') and len(fix_response.candidates) > 0:
                        if hasattr(fix_response.candidates[0], 'content'):
                            if hasattr(fix_response.candidates[0].content, 'parts'):
                                sql_query = fix_response.candidates[0].content.parts[0].text.strip()
                            else:
                                sql_query = str(fix_response.candidates[0].content).strip()
                        else:
                            sql_query = str(fix_response.candidates[0]).strip()
                    
                    # Clean up SQL
                    sql_query = re.sub(r'```sql\n?', '', sql_query)
                    sql_query = re.sub(r'```\n?', '', sql_query)
                    sql_query = sql_query.strip()
                    sql_query = sql_query.strip('"').strip("'")
                    
                    logger.info(f"Fixed SQL: {sql_query}")
                except Exception as e:
                    logger.error(f"Error fixing SQL: {e}")
                    break
            else:
                break
        
        # Generate response
        response = self.generate_response(user_query, query_results, sql_query, error)
        
        # Store in conversation history
        self.conversation_history.append({
            "timestamp": datetime.now().isoformat(),
            "user_query": user_query,
            "sql": sql_query,
            "response": response,
            "results": query_results.to_dict('records') if query_results is not None and not query_results.empty else None,
            "error": error
        })
        
        return {
            "success": error is None,
            "response": response,
            "sql": sql_query,
            "results": query_results,
            "error": error
        }
    
    def _get_recent_context(self, n: int = 3) -> str:
        """Get recent conversation context"""
        if not self.conversation_history:
            return None
        
        recent = self.conversation_history[-n:]
        context_parts = []
        
        for entry in recent:
            context_parts.append(f"User: {entry['user_query']}")
            if entry.get('sql'):
                context_parts.append(f"SQL: {entry['sql']}")
            if entry.get('results'):
                context_parts.append(f"Results: {str(entry['results'][:2])}")  # First 2 results
        
        return "\n".join(context_parts)
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

