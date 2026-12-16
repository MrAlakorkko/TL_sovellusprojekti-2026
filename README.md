# TL_sovellusprojekti-2026

Tietoliikenteen sovellusprojekti - Leevi Alakörkkö 

# Projektin tavoitteet

Projektin tavoitteena on suunnitella ja toteuttaa yksinkertainen IoT-järjestelmä, joka tunnistaa laitteen asennon kiihtyvyysanturilta kerätyn datan perusteella.
Järjestelmän mittauslaitteena toimii Nordic Semiconductor nRF5340 Development Kit, johon on liitetty GY-61-kiihtyvyysanturi. Anturi mittaa kiihtyvyyttä kolmella akselilla (X, Y ja Z), ja mittausdata välitetään langattomasti Bluetooth Low Energyn (BLE) avulla Raspberry Pi -laitteelle.

Raspberry Pi vastaanottaa ja käsittelee mittausdatan sekä välittää sen TCP-yhteyden kautta Linux-palvelimella sijaitsevaan MySQL-tietokantaan. Tallennettua dataa haetaan HTTP-rajapinnan kautta Python-ohjelmalla jatkokäsittelyä ja koneoppimista varten.

Projektin lopputuloksena toteutetaan  laitteen asennon tunnistava algoritmi hyödyntämällä K-means klusterointialgoritmia. Tällä K-means algoritmilla muodostetaan eri asentoja kuvaavia keskipisteitä kolmiulotteisesti, joiden avulla mittausarvoja voidaan tarkasti luokitella niitä vastaavien asentojen mukaan. Tunnistus perustuu uuden mittausarvon ja tallennettujen keskipisteiden välisten euklidisten etäisyyksien vertailuun. Lähimmät keskipisteet määrittäväät siis ennustetun asennon. 

# Järjestelmän arkkitehtuuri


![My Image](Documents/Arkkitehtuurikuva.jpg)

Järjestelmän tiedonkulku sekä toiminta koostuvat seuraavista vaiheista:

1.	nRF5340 Development Kit: Kerää GY-61-kiihtyvyysanturilta X-,Y- sekä Z-akselien mittausarvot, sekä käyttäen nRF5340:ssa olevaa käyttönäppäintä mitattavan laitteen suuntatiedot. NRF5340DK lähettää käyttäen Bluetooth Low Evergy (BLE) välityksellä nämä tiedot Gatt-notifikaatiot tilanneelle Raspberry Pi 3:lle. NRF5340 ohjelmointi tehtiin C-kielellä. 

2.	Bluetooth Low Energy: Välittää mittausdatan langattomasti Raspberry Pi 3-laitteelle käyttäen GATT-palvelun notify toimintoa. Notify-datapaketin sisältä notifydata on 8 byten kokoinen paketti jossa on 2 byteä varattu jokaiselle kiihdytysanturin akselille (x,y,z) ja 2 byteä "suunta"-muuttujalle.

3.	Raspberry Pi: Raspberry on tilannut Bluetooth Low Energyn lähetettävät GATT-notifikaatiot käyttäen Pythonin bleak-kirjastoa. Tämä tilattu data lähetetään valmiiksi rakennettuun MySQL kantaan Linux-palvelimelle.

4.	Linux-palvelimet ja MySQL: Projektissa käytettiin kahta Linux-palvelinta jota ohjattiin läppäriltä sekä Raspberry Pi:ssä olevaa Linux-palvelinta joka konfiguroitiin projektin alussa. Käytössä olleet Linux palvelimet olivat molemmat Linux Ubuntu-palvelimia. Tämä mahdollisti helpon käyttöönoton ja käytön projektin aikana. 
Henkilökohtaisella Linux-palvelimella oli käytössä Netfilter käyttäen iptables-protokollaa. Näihin jätettiin kohdeportit auki joilla pystyttiin kommunikoimaan MySQL-tietokannan ja Raspberry Pi:ssä olevan tietokannan kanssa.  

5.	Python - Pythonia käytettiin projektissa HTTP- ja TCP-protokollaa käyttäen. Pythonia käytettiin lisäksi datan mittaukseen sekä K-means klusterointialgoritmiin. 

6.	K-Means: K-means on klusterointialgoritmi, jonka avulla data jaetaan tässä projektissa kuuteen klusteriin, jokaiselle suunnalle mitä kiihtyvyysanturissa oleva laite voi olla. Algoritmi muodostaa aluksi 6 satunnaista keskipistettä ja määrittää jokaisen datapisteen lähimpään keskipisteeseen. Tämän jälkeen keskipisteiden sijainnit päivitetään laskemalla niihin kuuluvien datapisteiden keskiarvot. Tätä prosessia toistetaan, kunnes keskipisteet eivät enää merkittävästi muutu tai algoritmi saavuttaa ennalta määritetyn iteraatiomäärän. 

7. Confusion Matrix: Sekaannusmatriisin idea on visuaalisesti näyttää K-means algoritmin tarkkuus sekä virheet visuaalisesti. Sekaannusmatriisi esittää 6 eri suuntaa lohkoina ja näyttää mihin datapisteet K-means metodin mukaisesti lajiteltiin verrattuna muihin. Tällä tavalla voidaan mitata mallin tarkkuutta ja tietää missä tietyissä suunnissa mallia voisi kehittää tarkemmaksi. 


# Käytetyt teknologiat ja komponentit


| Komponentti | Käyttötarkoitus |
|---|---|
| nRF5340 Development Kit | Mittauslaitteen pääohjain ja asennontunnistuksen suorittaminen |
| GY-61-kiihtyvyysanturi | Kiihtyvyyden mittaaminen X-, Y- ja Z-akseleilla |
| Nordic Zephyr SDK | Kehitysalustan ohjelmiston kehittäminen ja laitteiston hallinta |
| Bluetooth Low Energy (BLE) | Mittausdatan langaton siirtäminen Raspberry Pi -laitteelle |
| Raspberry Pi | Toimii mittauslaitteen ja palvelimen välisenä yhdyskäytävänä |
| Ubuntu Server | Palvelinympäristö tietokannan ja tiedonsiirron ylläpitämiseen |
| MySQL | Mittausdatan tallentaminen ja hallinta |
| HTTP API | Tallennetun mittausdatan hakeminen jatkokäsittelyä varten |
| Python | Mittausdatan hakeminen, käsittely ja koneoppimisen toteuttaminen |
| K-Means | Mittausdatan luokittelu ja asentojen tunnistamiseen tarvittavien keskipisteiden muodostaminen |
| Confusion Matrix / Sekaannusmatriisi | Konfuusiomatriisi näyttää kuvana kuinka tarkasti K-means algoritmi osasi luokitella datapisteet oikeaan klusteriin |

# Lisätietoa koodikansioista

Koodikansion Python-koodipohjat sisältävät tunnustietoja joilla päästä sisään eri tietokantoihin ja servereihin. Nämä luonnollisesti on muutettu tietoturvasyistä. Esimerkkiskripti HTTP-pyynnöstä: 
```
import requests 
import csv
import os

HOST="laitatähänhosti"

try:
    data = requests.get(HOST,timeout = 5)
    print(data.status_code)
    print(data.text)
    print("Onnistui!")
except requests.exceptions.Timeout:
    print("Palvelin ei vastannut timeout ajassa")
except requests.exceptions.ConnectionError:
    print("Connectionerror, ei saatu yhteyttä")
except requests.exceptions.HTTPError as error1:
    print("HTTP-errori, ",error1)
except requests.exceptions.RequestException as error2:
    print("Virhe, ",error2)

with open("http-mittaukset.csv","w",newline="") as tiedosto:
    tiedosto.write(data.text)

print("csv tiedot laitettu")
```