import parlant.sdk as p

from tools.tools import find_products

async def create_guidelines(agent):
    
    await agent.create_guideline(
        condition="Quando o usuario enviar qualquer mensagem",
        action="o agente deve responder somente em Português brazileiro",
        description="Este guia garante que o agente responda apenas em Português brazileiro, independentemente do idioma da mensagem do usuário.",
        criticality=p.Criticality.HIGH,
    )

    await agent.create_guideline(
        condition="O usuario solicitou informacoes sobre clientes cadastrados",
        action="forneça informacoes detalhadas sobre os clientes cadastrados, com base no resultado da ferramenta find_products",
        description="Este guia garante que o agente forneça informações precisas e úteis sobre os clientes quando solicitado pelo usuário.",
        criticality=p.Criticality.HIGH,
        tools=[find_products],
    )
