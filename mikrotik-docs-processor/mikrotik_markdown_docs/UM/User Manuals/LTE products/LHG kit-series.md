![](/docs/download/attachments/15303079/worddave8a6f1e7de2be6ffbc1c8e0628544562.png?version=1&modificationDate=1581418986940&api=v2)

This manual is for LHG kit series models:

## [LHG LTE6 kit](https://mikrotik.com/product/lhg_lte6_kit) (RBLHGR&R11e-LTE6)

## [LHG LTE kit](https://mikrotik.com/product/lhg_lte_kit) (RBLHGR&R11e-LTE)

## [LHG LTE kit-US](https://mikrotik.com/product/lhg_lte_kit_us) (RBLHGR&R11e-LTE-US)

# Safety Warnings

Before you work on any equipment, be aware of the hazards involved with electrical circuitry, and be familiar with standard practices for preventing accidents.  
Ultimate disposal of this product should be handled according to all national laws and regulations.  
All installation methods for mounting an access point on any wall surface are subject to the acceptance of local jurisdiction.  
The Installation of the equipment must comply with local and national electrical codes.  
This product is intended to be mounted outdoors on a pole. Please read the mounting instructions carefully before beginning installation. Failure to use the correct hardware and configuration or to follow the correct procedures could result in a hazardous situation for people and damage to the system.  
Use only the power supply and accessories approved by the manufacturer, which can be found in the original packaging of this product.  
Read the installation instructions before connecting the system to the power source.  
We cannot guarantee that no accidents or damage will occur due to the improper use of the device. Please use this product with care and operate at your own risk!  
In the case of device failure, please disconnect it from power. The fastest way to do so is by unplugging the power plug from the power outlet.  
It is the customer's responsibility to follow local country regulations, including operation within legal frequency channels, output power, cabling requirements, and Dynamic Frequency Selection (DFS) requirements. All Mikrotik radio devices must be professionally installed.  
This is a class A device. In a domestic environment, this product might cause radio interference in which case the user might be required to take adequate measures.

**Exposure to Radio Frequency Radiation:**This MikroTik equipment complies with the FCC, IC, and European Union radiation exposure limits set forth for an uncontrolled environment. This MikroTik device should be installed and operated no closer than 130 centimeters from your body, occupational user, or the general public.

# Quickstart

The default configuration CPE RouterMode:

- \*WAN port is protected by a firewall and enabled DHCP client.
- LAN Configuration:
- IP address 192.168.188.1/24 is set on ether1 (LAN port);
- DHCP Server enabled;
- DNS Enabled;
- WAN (gateway) Configuration:
- Gateway: lte1;
- ip4 firewall: enabled;
- NAT: enabled.

1. While holding the unit by its central column, apply force to the tab, which holds the latch closed, until the latch pops open.
2. Insert the SIM card into the slot, with chips facing UP.
3. Assemble the case by attaching legs to the base of the unit, please see the [Case assembly](#LHGkitseries-CaseAssembly) paragraph.
4. Mount the unit in your desired place, please see the [Mounting](#LHGkitseries-Mounting) paragraph.
5. Connect an Ethernet cable to the Ethernet port, and connect the other end of the Ethernet cable to the included PoE injector.
6. Plug the PoE injector into your PC.
7. Plug the included power supply into the PoE injector to start up the device. please see the [powering](#LHGkitseries-Powering) paragraph.
8. Set LAN computer IP configuration to *automatic* (DHCP).
9. Open <http://192.168.188.1> in your web browser to start the configuration.
10. User name: a*dmin* and there is no password by default you will be logged in automatically to the Quick Set screen (or, for some models, check user and wireless passwords on the sticker).
11. Update the device by clicking the "Check for updates" button on the right side and updating your RouterOS software to the latest version to ensure the best performance and stability. Must have a valid SIM card inserted.
12. To manually update the device, please go to <https://mikrotik.com/download>
13. Choose MIPSBE packages for this device and download them to your PC.
14. Upload downloaded packages to the WebFig "Files" menu and reboot the device.
15. Updating your RouterOS software to the latest version will ensure the best performance, stability, and security updates.
16. Set up your router password in the bottom field "Password" to the right and repeat it in the field "Confirm Password", it will be used to log in next time.
17. Click on the "Apply Configuration" to save changes.

All pre 7.1.4 versions of ROS will have the default IP set to [192.168.88.1](http://192.168.88.1), after an upgrade to 7.1.4 the default IP is set to [192.168.188.1](http://192.168.188.1).

# Case assembly

1. Attach the two legs to the LHG case by sliding them onto the respective sides, the legs are different and cannot be exchanged (when looking at the product place it that the cover for the Ethernet port is in front of you, leg marked R is for the right side, leg marked L is for the left side).
2. Snap the assembled LHG unit to the grid in the appropriate central location.
3. Fix the two legs in place with included two self-thread screws (Phillips screwdriver PH2).

The package also contains a grounding cable connector and a 5-degree angle adapter, for easier up or downward tilt adjustment. See [Mounting](#LHGkitseries-Mounting) paragraph.

# Opening the case cover

Optional - to access the miniPCIe slot, the opening of the unit top cover is required. As an opening tool, you can use a large-size flat head screwdriver or a small coin. Be extremely cautious when opening, because the incorrect opening of the clip can break it off!  
*The mounting and configuration of this device should be done by a qualified person.*  
Follow these steps:  
  
![](/docs/download/attachments/15303079/image2020-2-11_12-52-24.png?version=1&modificationDate=1581419193511&api=v2)  
  
Additional Caution when lifting up the cover, do not force it with sharp objects.

# miniPCIe slot usage

The device is equipped with a miniPCIe slot and has already installed a modem depending on what model you have. One SIM slot is provided for use together with a miniPCIe modem. The SIM slot is not used separately.  
Replacing a miniPCIe module should be done by a qualified person, please follow safety precautions when handling electrical equipment:

1. Use a wrist grounding strap when unpacking and working with electrical components to avoid electrical discharge (ESD) damage;
2. Open the upper cover as shown in instruction previously;
3. The antenna is located underneath PCB;
4. Locate the miniPCIe slot on the PCB and remove two factory attached screws;![](/docs/download/attachments/15303079/worddav1e90809e529db3204bdc0723606664be.png?version=1&modificationDate=1581418987019&api=v2)
5. Attach provided a thick thermal pad to the card, and install the card into miniPCIe slot so that the thermal pad is between PCB and card;
6. Insert your desired card;
7. The secure card is in place using previously removed two screws;
8. Attach the grey uFL connector to the MAIN antenna connector of the modem, attach the black cable to the secondary (or AUX) connector;
9. Attach a thinner thermal pad to the top of the card;
10. Reassemble.

After reassembly, slide in the SIM card from your mobile operator into the SIM slot, with the chips facing up as shown on the port label. The slot accepts MicroSIM (3FF).

# Powering

The device can be powered from 12-57 V 802.3af/at sources and also Passive PoE injectors (one power supply and PoE injector are included).  
Maximum power consumption 6 W.  
Connecting to a PoE Adapter:

1. Connect the Ethernet cable from the device to the PoE+DATA port of the PoE adapter;
2. Connect an Ethernet cable from your local network (LAN) to the PoE adapter;
3. Connect the power cord to the adapter, and then plug the power cord into a power outlet.

# Mounting

![](/docs/download/attachments/15303079/worddav1da210ea0b3e561fb1c3ae605bd31feb.png?version=1&modificationDate=1581418987204&api=v2)

1. Slide the included metallic mounting rings into the two slots on the back of the antenna dish.
2. Attach the unit to a pole, with the Ethernet port pointing downward.
3. Use a PH2 screwdriver to tighten the rings.
4. Fix the Ethernet cable to the pole using zip ties, less than one meter from the unit, to avoid the cable being pulled out of the port.
5. Check mounting angle and positioning.
6. Optional: If required, before mounting the unit, you can insert the included 5-degree adjustment adapter into the top or bottom slot where the mounting ring is inserted. This will create an additional upward or downward angle when the unit is tightened to a vertical pole.
7. Insert a 5-degree angle adapter to one of the slots and remount the unit.

 When mounting outdoors, please ensure that any cable openings are directed downwards. Use POE injector and proper grounding, this device has a specially designed grounding connector under the port cover. Recommended using shielded Cat5/6 cable. The IP rating scale for this device is IP54.  
*Warning! This equipment should be installed and operated with a minimum distance of 120 cm between the device and your body. The operation of this equipment in the residential environment could cause radio interference.*

# Configuration

Once logged in, we recommend clicking the "Check for updates" button in the QuickSet menu, as updating your RouterOS software to the latest version ensures the best performance and stability. For wireless models, please make sure you have selected the country where the device will be used, to conform to local regulations.  
RouterOS includes many configuration options in addition to what is described in this document. We suggest starting here to get yourself accustomed to the possibilities: <https://mt.lv/help>. In case an IP connection is not available, the Winbox tool (<https://mt.lv/winbox>) can be used to connect to the MAC address of the device from the LAN side (all access is blocked from the Internet port by default).  
For recovery purposes, it is possible to boot the device for reinstallation, see a section [Reset button](#LHGkitseries-Resetbutton).

# Accessories

The package includes the following accessories that come with the device:

![](/docs/download/attachments/15303079/image2020-2-11_12-55-40.png?version=1&modificationDate=1581419313499&api=v2)

# Expansion slots and ports

- One 10/100 Ethernet port, supporting automatic cross/straight cable correction (Auto MDI/X). Either straight or crossover cable can be used for connecting to other network devices. The Ethernet port accepts 9-30 V DC power from a passive PoE injector.
- MiniPCIe slot and SIM slot (can't be used separately) to be used with a 3G/4G/LTE modem.

# Reset button

The reset button has three functions:

- Hold this button during boot time until LED light starts flashing, release the button to reset RouterOS configuration (total 5 seconds);
- Keep holding for 5 more seconds, LED turns solid, release now to turn on CAP mode. The device will now look for a CAPsMAN server (total 10 seconds);
- Or Keep holding the button for 5 more seconds until LED turns off, then release it to make the RouterBOARD look for Netinstall servers (total 15 seconds);

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# Mode button

The action of the mode buttons can be configured from RouterOS software to execute any user-supplied RouterOS script. You can also disable this button. The mode button can be configured in the RouterOS menu /system routerboard mode-button.

# Specifications

For more information about this product, specifications, pictures, downloads, and test results please visit our web page: <https://mikrotik.com/product/lhg_lte6_kit>

# Operating system support

The device supports RouterOS software version 6. The specific factory-installed version number is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.

To avoid pollution of the environment, please separate the device from household waste and dispose of it in a safe manner, such as at designated waste disposal sites. Familiarize yourself with the procedures for the proper transportation of the equipment to the designated disposal sites in your area.

# Federal Communication Commission Interference Statement

| Model | Contains FCCID |
| --- | --- |
| RBLHGR&R11e-LTE6 | TV7R11ELTE6 |
| RBLHGR&R11e-LTE-US | TV7R11ELTE |

![](/docs/download/thumbnails/15303079/FCC_Logo_ez.jpg?version=1&modificationDate=1648033803406&api=v2)

This equipment has been tested and found to comply with the limits for a Class A digital device, pursuant to Part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference in a commercial installation.

This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instruction manual, may cause harmful interference to radio communications. Operation of this equipment in a residential area is likely to cause harmful interference in which case the user will be required to correct the interference at his own expense

**FCC Caution:** Any changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate this equipment.  
This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation. This device and its antenna must not be co-located or operated in conjunction with any other antenna or transmitter.  
**IMPORTANT: Exposure to Radio Frequency Radiation.**  
This equipment complies with the FCC RF radiation exposure limits set forth for an uncontrolled environment. This equipment should be installed and operated with a minimum distance of 130 cm between the radiator and any part of your body.  
For use of CBRS bands, the CBSD Category of the final Host equipment will be dependent on the power settings and antenna gain used.

# Innovation, Science, and Economic Development Canada

| Model | Contains FCCID |
| --- | --- |
| RBLHGR&R11e-LTE6 | 7442A-R11ELTE6 |
| RBLHGR&R11e-LTE-US | 7442A-R11ELTE |

This device contains license-exempt transmitter(s)/receiver(s) that comply with Innovation, Science, and Economic Development Canada's license-exempt RSS(s). Operation is subject to the following two conditions:

1. This device may not cause interference;
2. This device must accept any interference, including interference that may cause undesired operation of the device.

L'émetteur/récepteur exempt de licence contenu dans le présent appareil est conforme aux CNR d'Innovation, Sciences et Développement économique Canada applicables aux appareils radio exempts de licence. L'exploitation est autorisée aux deux conditions suivantes:

1. L'appareil ne doit pas produire de brouillage;
2. L'appareil doit accepter tout brouillage radioélectrique subi, mźme si le brouillage est.

This Class B digital apparatus complies with Canadian ICES-003.

Cet appareil numérique de la classe [B] est conforme à la norme NMB-003 du Canada.

CAN ICES-003 (B) / NMB-003 (B)

**IMPORTANT: Exposure to Radio Frequency Radiation.**  
This equipment complies with the IC radiation exposure limits set forth for an uncontrolled environment. This equipment should be installed and operated with a minimum distance of 130 cm between the radiator and any part of your body.  
Cet equipement est conforme aux limites d'exposition au rayonnement IC definies pour un environnement non controle. Cet equipement doit etre installe et utilise a une distance minimale de 130 cm entre le radiateur et toute partie de votre corps.

# UKCA marking

![](/docs/download/thumbnails/15303079/UKCA%20black%20fill.png?version=1&modificationDate=1648034008603&api=v2)

# Eurasian Conformity Mark

Информация о дате изготовления устройства указана в конце серийного номера на его наклейке через дробь. Первая цифра означает номер года (последняя цифра года), две последующие означают номер недели.

Изготовитель: Mikrotikls SIA, Aizkraukles iela 23, Riga, LV-1006, Латвия, [support@mikrotik.com](mailto:support@mikrotik.com). Сделано в Китае, Латвии или Литве. Cм. на упаковке.

Для получения подробных сведений о гарантийном обслуживании обратитесь к продавцу. Информация об импортерах продукции MikroTik в Российскую Федерацию: <https://mikrotik.com/buy/europe/russia>

Продукты MikroTik, которые поставляются в Евразийский таможенный союз, оцениваются с учетом соответствующих требований и помечены знаком EAC, как показано ниже:

![](/docs/download/thumbnails/15303079/worddav2dbdcdec016932ec5ac49dffd1b3e539.png?version=1&modificationDate=1581418988151&api=v2)

# Norma Oficial Mexicana

EFICIENCIA ENERGETICA CUMPLE CON LA NOM-029-ENER-2017.

La operacion de este equipo esta sujeta a las siguientes dos condiciones:

- Es posible que este equipo o dispositivo no cause interferencia perjudicial y.
- Este equipo debe aceptar cualquier interferencia, incluyendo la que pueda causar su operacion no deseada.

Fabricante: Mikrotikls SIA, Brivibas gatve 214i, Riga, LV-1039, Latvia.

País De Origen: Letonia; Lituania; China (Republica Popular); Estados Unidos De America; Mexico.

Por favor contacte a su distribuidor local para preguntas regionales específicas. La lista de importadores se puede encontrar en nuestra página de inicio – <https://mikrotik.com/buy/latinamerica/mexico>.

# The National Commission for the State Regulation of Communications and Informatization by Ukraine

Виробник: Mikrotikls SIA, Brivibas gatve 214i Рига, Латвія, LV1039.

Справжнім Mikrotikls SIA заявляє, що маршрутизатор відповідає основним вимогам та іншим відповідним положенням директиви 2014/53/EC, а також суттєвим вимогам Технічного регламенту радіообладнання, затвердженого постановою Кабінету Міністрів України від 24 травня 2017 року № 355.

Для експлуатації в Україні необхідно отримати дозвіл на експлуатацію у порядку, затвердженому рішенням НКРЗІ від 01.11.2012 № 559, зареєстрованому в Міністерстві юстиції України 03.01.2013 за № 57/22589.

# CE Declaration of Conformity

Manufacturer: Mikrotikls SIA, Brivibas gatve 214i Riga, Latvia, LV1039.

Hereby, Mikrotīkls SIA declares that the radio equipment type RouterBOARD is in compliance with Directive 2014/53/EU. The full text of the EU declaration of conformity is available at the following internet address: [https://mikrotik.com/product](https://mikrotik.com/products)

## **WCDMA / LTE / 5G**

|  |  |  |
| --- | --- | --- |
| Operating Frequency / Maximum output power  Betriebsfrequenz / maximale Ausgangsleistung  Fréquence de fonctionnement / puissance de sortie maximale  Frequenza operativa / massima potenza di uscita  Frecuencia de funcionamiento / potencia de salida máxima  Рабочая частота / максимальная выходная мощность | E-GSM-900 | 900 MHz / 33 dBm |
| DCS-1800 | 1800 MHz / 30 dBm |
| WCDMA Band I | 1922.4 MHz / 24 dBm ± 2.7 dB |
| WCDMA Band VIII | 882.4 MHz / 24 dBm ± 2.7 dB |
| LTE Band 1 | 2100 MHz / 23dBm ± 2.7 dB |
| LTE Band 3 | 1800 MHz / 23dBm ± 2.7 dB |
| LTE Band 7 | 2600 MHz / 23dBm ± 2.7 dB |
| LTE Band 8 | 900 MHz / 23dBm ± 2.7 dB |
| LTE Band 20 | 800 MHz / 23dBm ± 2.7 dB |
| LTE Band 38 | 2600 MHz / 23dBm ± 2.7 dB |
| LTE Band 40 | 2300 MHz / 23dBm ± 2.7 dB |

This MikroTik device meets Maximum WLAN and LTE transmit power limits per ETSI regulations. For more detailed information see Declaration of Conformity above / Dieses MikroTik-Gerät erfüllt die maximalen WLAN- und LTE-Sendeleistung Grenzwerte gemäß ETSI-Bestimmungen. Weitere Informationen finden Sie oben unter Konformitätserklärung / Cet appareil MikroTik respecte les limites maximales de puissance de transmission WLAN et LTE conformément aux réglementations ETSI. Pour plus d'informations, voir la déclaration de conformité ci-dessus / Questo dispositivo MikroTik è conforme ai limiti massimi di potenza di trasmissione WLAN e LTE in conformità con le normative ETSI. Per ulteriori informazioni, consultare la dichiarazione di conformità sopra / Este dispositivo MikroTik cumple con los límites máximos de potencia de transmisión WLAN y LTE de acuerdo con las regulaciones ETSI. Para obtener más información, consulte la declaración de conformidad anterior / Это устройство MikroTik соответствует максимальным пределам мощности передачи WLAN и LTE в соответствии с правилами ETSI. Для получения дополнительной информации см. Декларацию соответствия выше.

*Note. The information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up-to-date version of this document.*