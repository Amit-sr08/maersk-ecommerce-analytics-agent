"""
Data loading and preprocessing module for Brazilian E-commerce dataset
"""
import pandas as pd
import sqlite3
import os
from pathlib import Path
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """Handles loading and preprocessing of e-commerce dataset"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.db_path = str(self.data_dir / "ecommerce.db")  # Store as string path
        self.tables = {}
        self.conn = None
        
    def load_dataset(self, csv_files: Optional[Dict[str, str]] = None) -> Dict[str, pd.DataFrame]:
        """
        Load dataset from CSV files or create sample data if files don't exist
        
        Args:
            csv_files: Dictionary mapping table names to CSV file paths
            
        Returns:
            Dictionary of table names to DataFrames
        """
        self.data_dir.mkdir(exist_ok=True)
        
        # If CSV files are provided, load them
        if csv_files:
            for table_name, file_path in csv_files.items():
                if os.path.exists(file_path):
                    logger.info(f"Loading {table_name} from {file_path}")
                    self.tables[table_name] = pd.read_csv(file_path)
                else:
                    logger.warning(f"File {file_path} not found, creating sample data")
                    self.tables[table_name] = self._create_sample_data(table_name)
        else:
            # Create sample data structure based on Brazilian E-commerce dataset schema
            logger.info("Creating sample dataset structure")
            self.tables = self._create_sample_dataset()
        
        return self.tables
    
    def _create_sample_dataset(self) -> Dict[str, pd.DataFrame]:
        """Create a sample dataset matching the Brazilian E-commerce structure"""
        import numpy as np
        from datetime import datetime, timedelta
        import random
        
        # Sample data for demonstration
        n_orders = 1000
        n_products = 500
        n_customers = 800
        
        # Products
        categories = ['electronics', 'furniture', 'home_appliances', 'sports_leisure', 
                     'computers', 'toys', 'garden_tools', 'auto', 'health_beauty', 'books']
        
        products = pd.DataFrame({
            'product_id': [f'prod_{i:05d}' for i in range(1, n_products + 1)],
            'product_category_name': [random.choice(categories) for _ in range(n_products)],
            'product_name_lenght': np.random.randint(10, 100, n_products),
            'product_description_lenght': np.random.randint(50, 500, n_products),
            'product_photos_qty': np.random.randint(1, 10, n_products),
            'product_weight_g': np.random.randint(100, 10000, n_products),
            'product_length_cm': np.random.randint(10, 100, n_products),
            'product_height_cm': np.random.randint(5, 50, n_products),
            'product_width_cm': np.random.randint(10, 100, n_products)
        })
        
        # Customers
        customers = pd.DataFrame({
            'customer_id': [f'cust_{i:05d}' for i in range(1, n_customers + 1)],
            'customer_unique_id': [f'unique_{i:05d}' for i in range(1, n_customers + 1)],
            'customer_zip_code_prefix': [f'{random.randint(10000, 99999)}' for _ in range(n_customers)],
            'customer_city': [random.choice(['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 
                                            'Brasília', 'Salvador', 'Curitiba', 'Porto Alegre']) 
                            for _ in range(n_customers)],
            'customer_state': [random.choice(['SP', 'RJ', 'MG', 'DF', 'BA', 'PR', 'RS']) 
                             for _ in range(n_customers)]
        })
        
        # Orders
        start_date = datetime(2017, 1, 1)
        orders = pd.DataFrame({
            'order_id': [f'order_{i:05d}' for i in range(1, n_orders + 1)],
            'customer_id': [random.choice(customers['customer_id'].values) for _ in range(n_orders)],
            'order_status': [random.choice(['delivered', 'shipped', 'processing', 'canceled']) 
                           for _ in range(n_orders)],
            'order_purchase_timestamp': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                        for _ in range(n_orders)],
            'order_approved_at': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                 if random.random() > 0.1 else None for _ in range(n_orders)],
            'order_delivered_carrier_date': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                            if random.random() > 0.2 else None for _ in range(n_orders)],
            'order_delivered_customer_date': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                             if random.random() > 0.3 else None for _ in range(n_orders)],
            'order_estimated_delivery_date': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                              for _ in range(n_orders)]
        })
        
        # Order Items
        order_items = []
        for order_id in orders['order_id']:
            n_items = random.randint(1, 5)
            for _ in range(n_items):
                product = random.choice(products['product_id'].values)
                order_items.append({
                    'order_id': order_id,
                    'order_item_id': len(order_items) + 1,
                    'product_id': product,
                    'seller_id': f'seller_{random.randint(1, 100):05d}',
                    'shipping_limit_date': (start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S'),
                    'price': round(random.uniform(10, 1000), 2),
                    'freight_value': round(random.uniform(5, 50), 2)
                })
        
        order_items_df = pd.DataFrame(order_items)
        
        # Payments
        payments = []
        for order_id in orders['order_id']:
            n_payments = random.randint(1, 2)
            total_value = order_items_df[order_items_df['order_id'] == order_id]['price'].sum()
            for i in range(n_payments):
                payments.append({
                    'order_id': order_id,
                    'payment_sequential': i + 1,
                    'payment_type': random.choice(['credit_card', 'boleto', 'voucher', 'debit_card']),
                    'payment_installments': random.randint(1, 12),
                    'payment_value': round(total_value / n_payments, 2) if i < n_payments - 1 else round(total_value - sum([p['payment_value'] for p in payments if p['order_id'] == order_id]), 2)
                })
        
        payments_df = pd.DataFrame(payments)
        
        # Reviews
        reviews = pd.DataFrame({
            'review_id': [f'review_{i:05d}' for i in range(1, n_orders + 1)],
            'order_id': orders['order_id'].values,
            'review_score': np.random.randint(1, 6, n_orders),
            'review_comment_title': [f'Review {i}' if random.random() > 0.3 else None for i in range(n_orders)],
            'review_comment_message': [f'Comment {i}' if random.random() > 0.4 else None for i in range(n_orders)],
            'review_creation_date': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                    for _ in range(n_orders)],
            'review_answer_timestamp': [(start_date + timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d %H:%M:%S') 
                                       if random.random() > 0.2 else None for _ in range(n_orders)]
        })
        
        return {
            'products': products,
            'customers': customers,
            'orders': orders,
            'order_items': order_items_df,
            'payments': payments_df,
            'reviews': reviews
        }
    
    def _create_sample_data(self, table_name: str) -> pd.DataFrame:
        """Create sample data for a specific table"""
        return self._create_sample_dataset().get(table_name, pd.DataFrame())
    
    def create_database(self) -> sqlite3.Connection:
        """Create SQLite database from loaded tables"""
        # Check if database exists and has data - if so, use existing database
        if os.path.exists(self.db_path):
            try:
                test_conn = sqlite3.connect(self.db_path, check_same_thread=False)
                cursor = test_conn.cursor()
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
                existing_tables = [row[0] for row in cursor.fetchall()]
                test_conn.close()
                
                # If database has tables, assume it's the updated data and use it
                if existing_tables:
                    logger.info(f"Using existing database at {self.db_path} with tables: {existing_tables}")
                    self.conn = sqlite3.connect(self.db_path)
                    # Update schema from existing database
                    self._load_schema_from_db()
                    return self.conn
                else:
                    logger.info("Database exists but is empty. Will create new tables.")
            except Exception as e:
                logger.warning(f"Could not read existing database: {e}. Creating new one.")
        
        # Create new database or overwrite existing empty one
        if os.path.exists(self.db_path) and not self.tables:
            # If we have no tables to write, remove old database
            os.remove(self.db_path)
        
        self.conn = sqlite3.connect(self.db_path)
        
        # Only write tables if we have data
        if self.tables:
            for table_name, df in self.tables.items():
                logger.info(f"Writing {table_name} to database ({len(df)} rows)")
                df.to_sql(table_name, self.conn, if_exists='replace', index=False)
            
            # Create indexes for better query performance
            self._create_indexes()
            logger.info(f"Database created at {self.db_path}")
        else:
            logger.warning("No tables to write to database. Database may be empty.")
        
        return self.conn
    
    def _load_schema_from_db(self):
        """Load schema information from existing database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            table_names = [row[0] for row in cursor.fetchall()]
            
            # Load each table to get schema
            for table_name in table_names:
                df = pd.read_sql_query(f"SELECT * FROM {table_name} LIMIT 1", self.conn)
                self.tables[table_name] = df
            logger.info(f"Loaded schema from existing database: {table_names}")
        except Exception as e:
            logger.error(f"Error loading schema from database: {e}")
    
    def _create_indexes(self):
        """Create indexes on common join columns"""
        indexes = [
            ("orders", "customer_id"),
            ("order_items", "order_id"),
            ("order_items", "product_id"),
            ("payments", "order_id"),
            ("reviews", "order_id"),
        ]
        
        for table, column in indexes:
            try:
                self.conn.execute(f"CREATE INDEX idx_{table}_{column} ON {table}({column})")
            except Exception as e:
                logger.warning(f"Could not create index on {table}.{column}: {e}")
    
    def get_schema(self) -> str:
        """Get database schema as a string for LLM context"""
        schema_parts = []
        
        for table_name, df in self.tables.items():
            schema_parts.append(f"\nTable: {table_name}")
            schema_parts.append(f"Columns: {', '.join(df.columns.tolist())}")
            schema_parts.append(f"Sample data types: {dict(df.dtypes)}")
            schema_parts.append(f"Row count: {len(df)}")
        
        return "\n".join(schema_parts)
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_path)
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()

