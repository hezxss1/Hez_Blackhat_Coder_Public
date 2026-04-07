import os
from dotenv import load_dotenv
from hacking_agent.agent_core import HackingAgent
from hacking_agent.financial_exploits import FinancialExploits

# Load environment variables
load_dotenv()

def main():
    agent = HackingAgent()
    
    # Example: Task the agent to find and analyze potential financial/payment system targets
    task = """
    Your mission is to autonomously search for and identify potential financial/payment system targets.
    Focus on platforms like Stripe, WooCommerce, Adyen, Shopify, Vanilla Visa Gift Cards, PayPal, and Square.
    Use OSINT, web reconnaissance, and vulnerability databases to locate targets with known or potential weaknesses.
    Once identified, analyze each target for vulnerabilities, generate exploits, and execute them in a sandbox.
    Provide a detailed report of all findings, including target URLs, vulnerabilities found, exploits used, and results.
    """
    print("Tasking agent with mission...")
    mission_plan = agent.run_dolphin_model(task)
    print("Mission Plan:", mission_plan)

if __name__ == "__main__":
    main()