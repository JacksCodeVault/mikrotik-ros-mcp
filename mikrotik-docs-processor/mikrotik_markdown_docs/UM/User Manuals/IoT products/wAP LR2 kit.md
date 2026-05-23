## [wAP LR2 kit](https://mikrotik.com/products/)

The wAP is a small weatherproof device with an integrated LR2 card.

# Safety Warnings

Before you work on any equipment, be aware of the hazards involved with electrical circuitry, and be familiar with standard practices for preventing accidents.  
Ultimate disposal of this product should be handled according to all national laws and regulations.  
All installation methods for mounting an access point on any wall surface is subject to the acceptance of local jurisdiction.  
The Installation of the equipment must comply with local and national electrical codes.  
This product is intended to be mounted outdoors on a pole but can also be installed indoors. Please read the mounting instructions carefully before beginning installation. Failure to use the correct hardware and configuration or to follow the correct procedures could result in a hazardous situation to people and damage to the system.  
Use only the power supply and accessories approved by the manufacturer, and which can be found in the original packaging of this product.  
Read the installation instructions before connecting the system to the power source.  
We cannot guarantee that no accidents or damage will occur due to the improper use of the device. Please use this product with care and operate at your own risk!  
In the case of device failure, please disconnect it from power. The fastest way to do so is by unplugging the power plug from the power outlet.  
It is the customer's responsibility to follow local country regulations, including operation within legal frequency channels, output power, cabling requirements, and Dynamic Frequency Selection (DFS) requirements. All Mikrotik radio devices must be professionally installed.  
This is a class A device. In a domestic environment, this product might cause radio interference in which case the user might be required to take adequate measures.

**Exposure to Radio Frequency Radiation:**This MikroTik equipment complies with the FCC, IC, and European Union radiation exposure limits set forth for an uncontrolled environment. This MikroTik device should be installed and operated no closer than 20 centimeters from your body, occupational user, or the general public.

# Quickstart

- Make sure your ISP is allowing hardware change and will issue an automatic IP address.
- Open the bottom lid (see "[Bottom Lid](#wAPLR2kit-BottomLid)").
- Connect an external antenna to the SMA connector (see "[Antenna usage](#wAPLR2kit-Antennausage)").
- Connect the device to the power source (see "[Powering](#wAPLR2kit-Powering)").
- Connect with your device to the MikroTik wireless network
- The configuration has to be done through the wireless network using a web browser or mobile app - (see "[MikroTik mobile app](#wAPLR2kit-MikroTikmobileapp)"). Alternatively, you can use the WinBox configuration tool <https://mt.lv/winbox>. By default, Ethernet port access is blocked by a firewall.
- Once connected to the wireless network, open [https://192.168.88.1![](https://help.mikrotik.com/docs/images/icons/linkext7.gif)](https://192.168.88.1) in your web browser to start the configuration.
- user name: a*dmin* and there is no password by default (or, for some models, check user and wireless passwords on the sticker).
- When using a mobile application choose Quick setup and it will guide you through all necessary configurations in six easy steps.
- Find your LR Gateway ID on the label within the product and register it in your Network Server.
- To make the device connect to the LR Network Server, please see "[Configuration](#wAPLR2kit-Configuration)".
- Click the "Check for updates" button and update your RouterOS software to the latest version, the device needs to have an active Internet connection.
- After the update set your country, to apply country regulation settings.
- Set your WiFi password.
- Set the router password.
- The following RouterOS "npk" packages are required for the core functionality of the product: lora, system.

# 

# Expansion slots and ports

1. 10/100 Ethernet port, supporting automatic cross/straight cable correction (Auto MDI/X). Either straight or crossover cable can be used for connecting to other network devices.
2. External SMA antenna connector is already connected to the LR card.
3. Automotive connector. Pinout: A - reserved for future use (orange), B - reserved for future use (blue), C - ground (black), D – power in (red).

- MiniPCIe slot with an integrated LR2 card.
- Integrated Wireless module operating at 2.4 GHz, 802.11b/g/n protocol.
- Mini-SIM Slot.

# Powering

The device accepts power in the following ways:

- Ethernet port accepts passive PoE 9-30 V DC ⎓.
- Direct-input power jack (5.5 mm outside and 2 mm inside, female, pin positive plug) accepts 9-30 V DC⎓.
- Automotive connector 9-30 V DC⎓.

The power consumption under maximum load can reach 8 W.  
Connecting to a PoE Adapter:

1. Connect the Ethernet cable from the device to the PoE+DATA port of the PoE adapter.
2. Connect an Ethernet cable from your local network (LAN) to the PoE adapter.
3. Connect the power cord to the adapter, and then plug the power cord into a power outlet.

# Mounting

The device can be mounted in several ways: pole, wall, ceiling or it can be placed in a specially designed Mikrotik holder which comes with the package. The package also includes a drill hole template with detailed mounting instructions, to help you with the Ethernet cable installation and attachment to a ceiling or a wall. Steel bracket to put on the other side of a dropdown ceiling tile and two screws and wall anchors. Zip ties or steel clamps for mounting on the pole.

The IP rating scale for this device is IP54. When mounting outdoors, please ensure that any cable openings are directed downwards. We recommend using the POE injector and proper grounding with a Cat6 shielded cable. When using and installing this device please pay attention to the Maximum Permissible Exposure (MPE) safety distance with a minimum of 20 cm between the radiator and your body.

**Mounting on the mast or pole:**  
*\* It's recommended to use electrical tape to increase friction between materials.*  
![](/docs/download/attachments/81362956/worddavfeab95dc2851e833db4e23ae758a6c1d.png?version=1&modificationDate=1629182282616&api=v2)

1. Mount plastic tie straps to steel bracket guiding them through holes.
2. Mount bracket to the device.
3. Secure them with a screw.
4. Mount and align the device on the pole or mast.
5. Guide Ethernet cable through the opening and connect to the Ethernet port.
6. Close bottom latch and secure with a screw.

It's recommended to secure an Ethernet cable to the pole using zip ties. With the distance from the device approximately 30 cm.

**Mounting unit on the wall:**  
![](/docs/download/attachments/81362956/worddav69823f128bad2ec6044a62c61dae8828.png?version=1&modificationDate=1629182282615&api=v2)

1. Use included a template to mark spots for drilling holes. And if needed for Ethernet cable. Align accordingly, it will depend on how the device will be mounted finally.
2. Insert dowels if needed, depends on wall structure and material.
3. Place included a steel bracket on the wall.
4. Use screws to secure it in place.
5. Extend your Ethernet cable through the opening and connect to the Ethernet port.
6. Mount the device on the steel bracket
7. Secure it in place with the screw.
8. Close bottom latch.

Avoid mounting the device on the low ground spot, as you won't be able to attach and close the bottom latch.

**Mounting on the ceiling:**  
![](/docs/download/attachments/81362956/worddave5c1e23fd8f38eb305de915ea3609bb1.png?version=1&modificationDate=1629182282613&api=v2)

A Special bracket is included in the package to mount on the drop ceiling. As it consists of two parts, to be attached on both sides of the ceiling tile.

1. Use the template to mark spots for holes.
2. Place both mounting brackets on the spot.
3. Secure them together using screws.

Continue assembling in the same manner if mounting on the wall.

1. Extend your Ethernet cable through the opening and connect to the Ethernet port.
2. Mount the device on the steel bracket.
3. Secure it in place with the screw.
4. Close bottom latch.

# Bottom Lid

- The bottom lid is secured in place with the captive screw.

![](/docs/download/attachments/81362956/worddavf9d64e5d4da7d1db76c0a479e1959fd3.png?version=1&modificationDate=1629182282608&api=v2)

- Use a Torx T20 screwdriver to unscrew it, but do not remove the screw completely.

![](/docs/download/attachments/81362956/worddav808b8a4013f2b26d3a99b4b85417f536.png?version=1&modificationDate=1629182282603&api=v2)

- Pull the cover in the opposite direction from the device to remove it.

![](/docs/download/attachments/81362956/image-2022-9-30_7-54-59.png?version=1&modificationDate=1664513698570&api=v2)

- Reassemble.

# Configuration

To set the configuration for LR please connect to the device and log in with your web browser or use a mobile application. Two easy steps to follow:  
First step:

1. Once logged in, Quick Set will be selected, please switch to WebFig on the right side of the screen. If the configuration is done through a mobile application then click on the gear symbol on the right side of the screen to open up an advanced menu.
2. On the left side menu please find and select the section "Lora".
3. On the newly opened window select the Servers tab.
4. Click + to add a new server configuration.
5. A new window will appear and you will have to enter:

Name: (Server name)  
Address: (Server address)  
Up port: (Usually it's 1700)  
Down port: (Usually it's 1700)

1. Click OK to save.

Second step:

1. Select the Device tab on the previous window.
2. Double-click or tap on the line to configure.
3. Choose the previously entered network on the drop-down menu.
4. Click on the button Enable to enable the gateway.
5. Click OK to save.
6. The configuration is done.

We recommend clicking the "Check for updates" button in the QuickSet menu, as updating your RouterOS software to the latest version ensures the best performance and stability. For wireless models, please make sure you have selected the country where the device will be used, to conform with local regulations.  
RouterOS includes many configuration options in addition to what is described in this document. We suggest starting here to get yourself accustomed to the possibilities: <https://mt.lv/help>. In case IP connection is not available, the Winbox tool (<https://mt.lv/winbox>) can be used to connect to the MAC address of the device from the LAN side (all access is blocked from the Internet port by default).  
For recovery purposes, it is possible to boot the device for reinstallation, see section [Buttons and Jumpers](#wAPLR2kit-ButtonsandJumpers).

# MikroTik mobile app

Use the MikroTik smartphone app to configure your router in the field, or to apply the most basic initial settings for your MikroTik home access point.

![](/docs/download/attachments/81362956/worddav90b536202301fa410028bd0e2ac949b9.png?version=1&modificationDate=1629182282597&api=v2)

1. Scan QR code and choose your preferred OS.
2. Install and open application.
3. By default, the IP address and user name will be already entered.
4. Click Connect to establish a connection to your device through a wireless network.
5. Choose Quick setup and the application will guide you through all basic configuration settings in a couple of easy steps.
6. An advanced menu is available to fully configure all necessary settings.

# Antenna usage

We recommend using an external antenna, the "TOF-2400-8V-4" - which can be obtained separately. The antenna has a pole mount and cable ready to use with LR cards. <https://mikrotik.com/product/tof_2400_8v_4>  
SMA connector located under the bottom door is already connected to the LR card and ready to be used. Please see the [Mounting](#wAPLR2kit-Mounting) section on how to remove the door.

**There is no need to disasemble the device**. The installed LR2 mini PCIe card has two connectors available - uFL and MMCX. The internal antenna is attached via a uFL connecter and is ready to be used from the get-go. MMCX connector is already attached to the SMA and if you wish to use an external antenna, just connect it to the SMA. The device will choose which antenna to use based on the setting that will be shown later.

**Please connect and disconnect the antenna, when the device is turned off!**

**Internal antenna** 4.7dBi can be used for setups, where the distance between the node and the device is up to 200 meters (the actual distance needs to be checked in the environment). This antenna is attached and ready to be used.

To confirm how the antennas are attached:

- Open the bottom door (see "[Mounting](#wAPLR2kit-Mounting)").

![](/docs/download/thumbnails/81362956/image-2022-9-30_7-56-33.png?version=1&modificationDate=1664513793226&api=v2)

- Use the PH2 screwdriver to remove the screw.
- Disassemble the upper case from the bottom by sliding them to opposite sides.

![](/docs/download/attachments/81362956/image-2022-9-30_7-57-9.png?version=1&modificationDate=1664513829335&api=v2)

- An internal antenna will use the uFL connector and SMA (for the external antenna) will be connected via the MMCX connector as per the pictures below.

![](/docs/download/attachments/81362956/image-2022-9-30_8-4-9.png?version=1&modificationDate=1664514249069&api=v2)![](/docs/download/thumbnails/81362956/image-2022-9-30_8-4-47.png?version=1&modificationDate=1664514286569&api=v2)

- Reassembly.

**The software is responsible for selecting the antenna used by the device.**

Make sure that the right connector is used by the module in the software settings.

In order to do that, go to the device's GUI and check which connector is used under **LoRa** → **Devices** → "Double-click" on the gateway →  Under the "**Antenna**" section:

![](/docs/download/thumbnails/81362956/image-2022-9-29_10-42-57.png?version=1&modificationDate=1664515909393&api=v2)

If you wish to use an internal antenna, leave uFL selected. If you wish to use an external antenna that is connected to the SMA slot, select MMCX.

# Buttons and jumpers

The reset button has three functions:

- Hold this button during boot time until LED light starts flashing, release the button to reset RouterOS configuration (total 5 seconds).
- Keep holding for 5 more seconds, LED turns solid, release now to turn on CAP mode. The device will now look for a CAPsMAN server (total 10 seconds).
- Or Keep holding the button for 5 more seconds until LED turns off, then release it to make the RouterBOARD look for Netinstall servers (total 15 seconds).

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# Accessories

The package includes the following accessories that come with the device:

- EU/US Switching Power Supply 24 V ⎓, 0.8 A, 19.2 W, 85.3 %, VI, cable:150 cm Hor CMC.
- WAP desk bracket.
- WAP outdoor case bracket AL, white.
- POE Injector cable.
- Cable (H4130-04PDB000R 3 mm 2x2P Housing) to (StripJacket 5 cm+WireEnd Strip/Tin 1 cm) 24 AWG.
- Hose Clamp, 35-70 mm, W4.
- K-52 fastening set.
- WAP-drill-template, paper brochure.

# Operating system support

The device supports RouterOS software version 6.48.3. The specific factory-installed version number is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.  
RouterOS LR support is limited to MikroTik LR cards, it does not support 3rd party Lora cards.

To avoid pollution of the environment, please separate the device from household waste and dispose of it in a safe manner, such as in designated waste disposal sites. Familiarize yourself with the procedures for the proper transportation of the equipment to the designated disposal sites in your area.

# UKCA marking

## 

# Eurasian Conformity Mark

| Частотный диапазон | Мощность передатчика |
| --- | --- |
| 2412 - 2472 МГц | ≤100 мВт |

\*Доступные частотные каналы могут различаться в зависимости от модели продукта и сертификации. 

Информация о дате изготовления устройства указана в конце серийного номера на его наклейке через дробь. Первая цифра означает номер года (последняя цифра года), две последующие означают номер недели.

Изготовитель: Mikrotikls SIA, Aizkraukles iela 23, Riga, LV-1006, Латвия, [support@mikrotik.com](mailto:support@mikrotik.com). Сделано в Китае, Латвии или Литве. Cм. на упаковке.

Для получения подробных сведений о гарантийном обслуживании обратитесь к продавцу. Информация об импортерах продукции MikroTik в Российскую Федерацию: <https://mikrotik.com/buy/europe/russia>

Продукты MikroTik, которые поставляются в Евразийский таможенный союз, оцениваются с учетом соответствующих требований и помечены знаком EAC, как показано ниже:

![](/docs/download/thumbnails/81362956/worddav2dbdcdec016932ec5ac49dffd1b3e539.png?version=1&modificationDate=1629182282582&api=v2)

# Norma Oficial Mexicana

Rango de frecuencia (potencia de salida máxima): 2412 - 2472 MHz (30 dBm). Los canales de frecuencia disponibles pueden variar según el modelo y la certificación del producto.

EFICIENCIA ENERGETICA CUMPLE CON LA NOM-029-ENER-2017.

La operacion de este equipo esta sujeta a las siguientes dos condiciones:

- Es posible que este equipo o dispositivo no cause interferencia perjudicial y.
- Este equipo debe aceptar cualquier interferencia, incluyendo la que pueda causar su operacion no deseada.

Fabricante: Mikrotikls SIA, Brivibas gatve 214i, Riga, LV-1039, Latvia.

País De Origen: Letonia; Lituania; China (Republica Popular); Estados Unidos De America; Mexico.

Por favor contacte a su distribuidor local para preguntas regionales específicas. La lista de importadores se puede encontrar en nuestra página de inicio – <https://mikrotik.com/buy/latinamerica/mexico>.

# The National Commission for the State Regulation of Communications and Informatization by Ukraine

Виробник: Mikrotikls SIA, Brivibas gatve 214i Рига, Латвія, LV1039.

Робоча частота (Максимальна вихідна потужність): 2412 - 2472 МГц (20 дБм).

Справжнім Mikrotikls SIA заявляє, що маршрутизатор відповідає основним вимогам та іншим відповідним положенням директиви 2014/53/EC, а також суттєвим вимогам Технічного регламенту радіообладнання, затвердженого постановою Кабінету Міністрів України від 24 травня 2017 року № 355.

Для експлуатації в Україні необхідно отримати дозвіл на експлуатацію у порядку, затвердженому рішенням НКРЗІ від 01.11.2012 № 559, зареєстрованому в Міністерстві юстиції України 03.01.2013 за № 57/22589.

# CE Declaration of Conformity

Manufacturer: Mikrotikls SIA, Brivibas gatve 214i Riga, Latvia, LV1039.

Hereby, Mikrotīkls SIA declares that the radio equipment type RBwAPR-2nD&R11e-LR2 is in compliance with Directive 2014/53/EU. The full text of the EU declaration of conformity is available at the following internet address: <https://mikrotik.com/products>

## **WLAN / LR**

|  |  |  |
| --- | --- | --- |
| ***WLAN*** | Operating Frequency / Maximum output power  Betriebsfrequenz / maximale Ausgangsleistung  Fréquence de fonctionnement / puissance de sortie maximale  Frequenza operativa / massima potenza di uscita  Frecuencia de funcionamiento / potencia de salida máxima  Рабочая частота / максимальная выходная мощность | 2412-2472 MHz / 20 dBm |
| **LR** | 2403-2479 MHz / 20 dBm |

This MikroTik device meets Maximum transmit power limits per ETSI regulations. For more detailed information see Declaration of Conformity above / Dieses MikroTik-Gerät erfüllt die maximalen Sendeleistung Grenzwerte gemäß ETSI-Vorschriften. Weitere Informationen finden Sie oben in der Konformitätserklärung / Cet appareil MikroTik respecte les limites de puissance de transmission maximale conformément aux réglementations ETSI. Pour plus d'informations, voir la déclaration de conformité ci-dessus / Questo dispositivo MikroTik è conforme ai limiti di potenza massima di trasmissione in conformità con le normative ETSI. Per ulteriori informazioni, consultare la dichiarazione di conformità sopra / Este dispositivo MikroTik cumple con los valores límite de potencia máxima de transmisión de acuerdo con la normativa ETSI. Para obtener información más detallada, consulte la Declaración de conformidad anterior / Это устройство MikroTik соответствует предельным значениям максимальной мощности передачи в соответствии с правилами ETSI. Для получения более подробной информации см. Декларацию соответствия выше.

*Note. The information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up to date version of this document.*