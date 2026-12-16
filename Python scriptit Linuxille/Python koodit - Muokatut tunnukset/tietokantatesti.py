import mysql.connector
from mysql.connector import errorcode
osoite = "Nordic_osoite"

tietokanta_yhteys= {
    "host":"iptähän",
    "port":msqlporti,
    "user":"username",
    "password":"salasana",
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


tallennus_sql = """INSERT INTO rawdata (groupid, from_mac,to_mac,sensorvalue_a,sensorvalue_b,sensorvalue_c,sensorvalue_d)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """
arvot = (
      32,
        client.address,
        osoite,
        kiihtyvyys_x,
        kiihtyvyys_y,
        kiihtyvyys_z,
        suunta
        )

cursor.execute(tallennus_sql,arvot)
tietokanta.commit()
print("Mittaukset laitettu tietokantaan")
cursor.close()
tietokanta.close()
print("Mysql-yhteys suljettu")
