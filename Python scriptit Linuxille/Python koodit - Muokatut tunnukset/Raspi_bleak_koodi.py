
mittaukset =[]
import asyncio 
import mysql.connector
from mysql.connector import errorcode
from bleak import BleakScanner
from bleak import BleakClient

osoite = "Nordic_osoite"

tietokanta_yhteys= {
    "host":"hostip",
    "port":mysql-portti,
    "user":"username",
    "password":"salasanatähän",
    "database":"mittaukset"
}

try:
    tietokanta = mysql.connector.connect(**tietokanta_yhteys)
    cursor = tietokanta.cursor()
    print("Yhteys MYSQL muodostunut ilman virheitä")
except mysql.connector.Error as err:
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("Tunnukset eivät toimi")
    elif err.errno == errorcode.ER_BAD_DB_ERROR:
        print("Tietokannassa/Tietokantayhteydessä häikkää")
    else:
        print("Virhe:",err)

async def main(osoite):
    laudat = await BleakScanner.discover()
    lauta_loydetty = False 
    loytynyt_lauta = None
    for lauta in laudat:
        if lauta.address == osoite and lauta.name == "Ryhma 32":
            lauta_loydetty = True
            loytynyt_lauta = lauta
            print("Ryhma 32 lauta löytyi osoitteen perusteella : ", osoite)
            print("Ryhma 32 lauta löytyi : ", lauta.name)
            break

    if lauta_loydetty == False:
        print("Oikeaa lautaa ei löytynyt")
        return

    async with BleakClient(osoite) as client:
        print("bluetooth yhdistetty GATT kautta")
        print("Laudan nimi = ", loytynyt_lauta.name)
        print("Laudan osoite = ", loytynyt_lauta.address)

        print("Yhteys säilytetty ", client.is_connected)
        palvelut = client.services
        for palvelu in palvelut:
            print("Service: ", palvelu.uuid)
            
            for characteristic in palvelu.characteristics:
                print("     Characteristic: " ,characteristic.uuid)
                print("     Properties:", characteristic.properties)
            
        def datan_vastaanotto(sender,data):
            print("Debug, varmistetaan että yhteys kunnossa: ", client.is_connected)
            if client.is_connected == False:
                print("BLE yhteys katkennut")

            print("Debug, laudan nimi", loytynyt_lauta.name)
            print("Laudan osoite: ", client.address)
            print("notify charact. :", sender.uuid)
            print("Datan hexat", data.hex())
            print(len(data))

            kiihtyvyys_x = int.from_bytes(data[0:2], byteorder='little', signed=False) 
            kiihtyvyys_y = int.from_bytes(data[2:4], byteorder='little', signed=False)
            kiihtyvyys_z = int.from_bytes(data[4:6], byteorder='little', signed=False)
            suunta = int.from_bytes(data[6:8], byteorder='little', signed=False)
            mittaukset.append([kiihtyvyys_x,kiihtyvyys_y,kiihtyvyys_z,suunta])
            print("Uusin mittaus: ", mittaukset[-1])

            tallennus_sql = """INSERT INTO rawdata (groupid, from_mac,to_mac,sensorvalue_a,sensorvalue_b,sensorvalue_c,sensorvalue_d)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            """
            arvot = (
            32,
            osoite,
            0,
            kiihtyvyys_x,
            kiihtyvyys_y,
            kiihtyvyys_z,
            suunta
            )
            cursor.execute(tallennus_sql,arvot)
            tietokanta.commit()
            print("Mittaukset laitettu tietokantaan")

        await client.start_notify(
            "00001526-1212-efde-1523-785feabcd123",datan_vastaanotto
            )
        print("Vastaanotetaan dataa")
        await asyncio.sleep(10)
        

        await client.stop_notify(
            "00001526-1212-efde-1523-785feabcd123"
        )
        
asyncio.run(main(osoite))
tietokanta.close()