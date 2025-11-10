"""
External Knowledge Integration Module
Provides additional context about products, definitions, and general knowledge
"""
import requests
import json
from typing import Dict, Optional, List
import logging
from config import ENABLE_EXTERNAL_KNOWLEDGE

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class KnowledgeBase:
    """Manages external knowledge integration"""
    
    def __init__(self):
        self.product_info_cache: Dict[str, Dict] = {}
        self.definitions_cache: Dict[str, str] = {}
        
    def get_product_info(self, product_category: str) -> Optional[Dict]:
        """Get enhanced information about a product category"""
        if not ENABLE_EXTERNAL_KNOWLEDGE:
            return None
        
        # Check cache
        if product_category.lower() in self.product_info_cache:
            return self.product_info_cache[product_category.lower()]
        
        # Category descriptions (can be enhanced with API calls)
        category_info = {
            'electronics': {
                'description': 'Consumer electronics including smartphones, tablets, computers, and accessories',
                'trends': 'High demand for smart devices and wireless accessories',
                'seasonality': 'Peak sales during Black Friday and holiday seasons'
            },
            'furniture': {
                'description': 'Home and office furniture including chairs, tables, sofas, and storage solutions',
                'trends': 'Growing demand for ergonomic and sustainable furniture',
                'seasonality': 'Higher sales in Q4 for home improvement'
            },
            'home_appliances': {
                'description': 'Household appliances like refrigerators, washing machines, and kitchen equipment',
                'trends': 'Smart home integration and energy efficiency are key drivers',
                'seasonality': 'Peak during home renovation seasons'
            },
            'sports_leisure': {
                'description': 'Sports equipment, fitness gear, and outdoor recreation items',
                'trends': 'Fitness and wellness trends drive growth',
                'seasonality': 'Higher sales in summer and New Year resolution periods'
            },
            'computers': {
                'description': 'Computers, laptops, peripherals, and computer accessories',
                'trends': 'Remote work and gaming drive demand',
                'seasonality': 'Back-to-school and holiday seasons'
            },
            'toys': {
                'description': 'Toys, games, and children\'s entertainment products',
                'trends': 'Educational and STEM toys are popular',
                'seasonality': 'Peak during holidays and children\'s day'
            },
            'garden_tools': {
                'description': 'Gardening equipment, tools, and outdoor supplies',
                'trends': 'Home gardening and sustainability trends',
                'seasonality': 'Spring and summer seasons'
            },
            'auto': {
                'description': 'Automotive parts, accessories, and car care products',
                'trends': 'DIY maintenance and customization',
                'seasonality': 'Consistent year-round with slight peaks'
            },
            'health_beauty': {
                'description': 'Health, beauty, and personal care products',
                'trends': 'Natural and organic products are trending',
                'seasonality': 'Consistent with peaks during holidays'
            },
            'books': {
                'description': 'Books, e-books, and educational materials',
                'trends': 'Digital formats and self-help books are popular',
                'seasonality': 'Back-to-school and holiday gift seasons'
            }
        }
        
        info = category_info.get(product_category.lower())
        if info:
            self.product_info_cache[product_category.lower()] = info
        return info
    
    def get_definition(self, term: str) -> Optional[str]:
        """Get definition of a business/e-commerce term"""
        if not ENABLE_EXTERNAL_KNOWLEDGE:
            return None
        
        # Check cache
        if term.lower() in self.definitions_cache:
            return self.definitions_cache[term.lower()]
        
        definitions = {
            'order value': 'The total monetary value of an order, including products and shipping',
            'average order value': 'The average amount spent per order, calculated as total revenue divided by number of orders',
            'customer lifetime value': 'The total revenue a business can expect from a single customer over their relationship',
            'conversion rate': 'The percentage of visitors who complete a desired action (e.g., make a purchase)',
            'churn rate': 'The rate at which customers stop doing business with a company',
            'retention rate': 'The percentage of customers who continue to purchase over a period',
            'gross merchandise value': 'The total value of merchandise sold over a period',
            'net promoter score': 'A metric measuring customer satisfaction and loyalty',
            'cart abandonment': 'When customers add items to cart but don\'t complete purchase',
            'cac': 'Customer Acquisition Cost - the cost to acquire a new customer',
            'mrr': 'Monthly Recurring Revenue - predictable revenue generated monthly',
            'arr': 'Annual Recurring Revenue - predictable revenue generated annually',
            'cac payback': 'Time it takes to recover customer acquisition costs',
            'ltv/cac ratio': 'Customer Lifetime Value to Customer Acquisition Cost ratio',
            'margins': 'The difference between selling price and cost, expressed as percentage',
            'sku': 'Stock Keeping Unit - unique identifier for each product',
            'fulfillment': 'The process of receiving, processing, and shipping orders',
            'inventory turnover': 'How many times inventory is sold and replaced over a period',
            'days sales outstanding': 'Average number of days to collect payment after sale',
            'gross margin': 'Revenue minus cost of goods sold, divided by revenue'
        }
        
        definition = definitions.get(term.lower())
        if definition:
            self.definitions_cache[term.lower()] = definition
        return definition
    
    def enhance_query_context(self, user_query: str, agent_response: str) -> str:
        """Enhance agent response with external knowledge"""
        if not ENABLE_EXTERNAL_KNOWLEDGE:
            return agent_response
        
        enhanced = agent_response
        
        # Check for product categories mentioned
        categories = ['electronics', 'furniture', 'home_appliances', 'sports_leisure', 
                     'computers', 'toys', 'garden_tools', 'auto', 'health_beauty', 'books']
        
        for category in categories:
            if category.lower() in user_query.lower():
                info = self.get_product_info(category)
                if info:
                    enhanced += f"\n\n📊 **Additional Context about {category.title()}:**\n"
                    enhanced += f"- {info.get('description', '')}\n"
                    enhanced += f"- Market Trends: {info.get('trends', '')}\n"
                    enhanced += f"- Seasonality: {info.get('seasonality', '')}\n"
                break
        
        # Check for terms that need definitions
        terms = ['order value', 'average order value', 'customer lifetime value', 
                'conversion rate', 'churn rate', 'retention rate', 'gross merchandise value',
                'net promoter score', 'cart abandonment', 'cac', 'mrr', 'arr']
        
        for term in terms:
            if term.lower() in user_query.lower():
                definition = self.get_definition(term)
                if definition:
                    enhanced += f"\n\n💡 **Definition:** {term.title()} - {definition}\n"
                break
        
        return enhanced
    
    def get_market_insights(self, category: str, time_period: Optional[str] = None) -> Optional[str]:
        """Get market insights for a category"""
        info = self.get_product_info(category)
        if info:
            insights = f"Market insights for {category}:\n"
            insights += f"Trends: {info.get('trends', 'N/A')}\n"
            insights += f"Seasonality: {info.get('seasonality', 'N/A')}"
            return insights
        return None

