#Python koodi Raspberrylle 
#skannataan koodi (otettu Bleakin alkuperäisestä github readmesta)
import asyncio
from bleak import BleakScanner

async def main():
    laitteet = await BleakScanner.discover()
    for laite in laitteet:
        print("Nimi : ",laite.name)
        print("Osoite : ", laite.address)
        print("---------")
        if (laite.name == "Ryhma 32"):
            print("Ryhmän 32 nordic alusta löytynyt!")
            print("Alusta osoite: ", laite.address)

    
asyncio.run(main())
