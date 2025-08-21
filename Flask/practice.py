import asyncio
import BAC0

async def bacnet_main():
    bacnet = BAC0.lite()
    await asyncio.sleep(2)  
  
    devices = await bacnet.who_is()
    print("Found Devices:")
    print(devices)

    

if __name__ == "__main__":
    asyncio.run(bacnet_main())


