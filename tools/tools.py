from typing import Optional
import parlant.sdk as p
from core.db_connection import get_connection

@p.tool
async def find_products(context: p.ToolContext) -> p.ToolResult:
    """Tras todos os clientes."""

    # Simulate fetching the balance from a database or API
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM clientes")
    resultado = cursor.fetchall()
    cursor.close()

    return p.ToolResult(resultado)