import asyncio
from core.gateway import LLMGateway

async def main():
    print("Starting Enterpise LLM Gateway...")
    gateway = LLMGateway()
    
    # Example usage
    token = "ey_invalid_token_example"
    prompt = "Please explain the company's financial overview."
    
    response = await gateway.generate_response(prompt, token)
    print(f"Gateway Response: {response}")

if __name__ == "__main__":
    asyncio.run(main())
