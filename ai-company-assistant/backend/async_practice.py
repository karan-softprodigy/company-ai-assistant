import asyncio

async def get_answer():
    print('calling the AI model...')

    await asyncio.sleep(2)
    print('AI response recieved')
    return 'Your leave balance is 18 days'


async def main():
    answer = await get_answer()
    print(answer)


asyncio.run(main())


