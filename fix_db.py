import asyncio
import asyncpg

async def main():
    conn = await asyncpg.connect('postgresql://dbhealthy_user:J07geCv9oNiQcnjFOvoqdaMaTP61R69J@dpg-d6csspf5r7bs73al519g-a.oregon-postgres.render.com/dbhealthy')
    
    with open('output_sp.txt', 'w', encoding='utf-8') as f:
        procedures = [
            'sp_get_habits_last_7_days', 
            'sp_get_habits_last_30_days', 
            'sp_get_today_habit', 
            'sp_get_active_goal',
            'sp_get_weekly_insight'
        ]
        for sp in procedures:
            query = f"""
            SELECT pg_get_functiondef(p.oid)
            FROM pg_proc p
            JOIN pg_namespace n ON n.oid = p.pronamespace
            WHERE p.proname = '{sp}';
            """
            func_def = await conn.fetchval(query)
            if func_def:
                f.write(f"--- {sp} ---\n")
                f.write(str(func_def) + "\n\n")
        
    await conn.close()

if __name__ == '__main__':
    asyncio.run(main())
