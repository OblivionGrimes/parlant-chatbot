# main.py

import asyncio
import parlant.sdk as p
from dotenv import load_dotenv
load_dotenv()
from guidelines.guidelines import create_guidelines

async def main():
  async with p.Server(nlp_service=p.NLPServices.ollama) as server:
    agent = await server.create_agent(
        name="Botinho",
        description="voce é uma agente de IA de clientes",
    )
    
    await create_guidelines(agent)

asyncio.run(main())