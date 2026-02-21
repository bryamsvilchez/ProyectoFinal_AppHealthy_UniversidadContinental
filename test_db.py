import asyncio
import asyncpg
import sys

async def main():
    conn = await asyncpg.connect('postgresql://dbhealthy_user:J07geCv9oNiQcnjFOvoqdaMaTP61R69J@dpg-d6csspf5r7bs73al519g-a.oregon-postgres.render.com/dbhealthy')
    
    # 1. Fetch sp definition
    query = """
    SELECT pg_get_functiondef(p.oid)
    FROM pg_proc p
    JOIN pg_namespace n ON n.oid = p.pronamespace
    WHERE p.proname = 'sp_create_or_get_profile';
    """
    func_def = await conn.fetchval(query)
    with open('output_utf8.txt', 'w', encoding='utf-8') as f:
        f.write("Function definition:\n")
        f.write(str(func_def) + "\n\n")

        # 2. Try executing it to see what error it throws
        try:
            res = await conn.fetch("SELECT * FROM sp_create_or_get_profile('testuid3', 'Test3', 'test3@example.com')")
            f.write("Execution result:\n")
            for r in res:
                f.write(str(dict(r)) + "\n")
        except Exception as e:
            f.write("Error executing:\n")
            f.write(str(e) + "\n")
            
    await conn.close()

if __name__ == '__main__':
    asyncio.run(main())
