import os
import replicate
import e2b
from dotenv import load_dotenv
import json
import subprocess

# Load environment variables
load_dotenv()

# Initialize clients
replicate_client = replicate.Client(api_token=os.getenv("REPLICATE_API_TOKEN"))
e2b_client = e2b.Client(api_key=os.getenv("E2B_API_KEY"))

class HackingAgent:
    def __init__(self):
        self.sandbox = None
        self.current_task = None
        self.target_info = {}

    def initialize_sandbox(self):
        """Initialize a new E2B sandbox for secure code execution."""
        self.sandbox = e2b_client.sandbox.create()
        return self.sandbox

    def run_dolphin_model(self, prompt):
        """Run the Dolphin model for advanced reasoning and exploit generation."""
        model = replicate_client.models.get("cognitivecomputations/dolphin-2.6-mistral-7b")
        version = model.versions.get("latest")
        output = version.predict(prompt=prompt)
        return output

    def execute_in_sandbox(self, code):
        """Execute code in the E2B sandbox."""
        if not self.sandbox:
            self.initialize_sandbox()
        process = self.sandbox.process.start("bash")
        result = process.run(code)
        return result

    def analyze_target(self, target):
        """Analyze a target for vulnerabilities, especially financial/payment systems."""
        prompt = f"Analyze the following target for vulnerabilities, focusing on financial/payment systems (Stripe, WooCommerce, Adyen, Shopify, Vanilla Visa Gift Cards): {target}. Provide a detailed plan for exploitation, including tools, commands, and expected outcomes."
        analysis = self.run_dolphin_model(prompt)
        self.target_info[target] = analysis
        return analysis

    def generate_exploit(self, target, vulnerability):
        """Generate an exploit for a specific vulnerability."""
        prompt = f"Generate a Python script to exploit the following vulnerability in {target}: {vulnerability}. Ensure the script is safe for sandbox execution and includes error handling."
        exploit_script = self.run_dolphin_model(prompt)
        return exploit_script

    def run_exploit(self, exploit_script):
        """Run the generated exploit in the sandbox."""
        return self.execute_in_sandbox(exploit_script)

    def generate_report(self, results):
        """Generate a detailed report of findings and actions taken."""
        prompt = f"Generate a detailed report for the following hacking session results: {results}. Include vulnerabilities found, exploits used, outcomes, and recommendations for further actions."
        report = self.run_dolphin_model(prompt)
        return report