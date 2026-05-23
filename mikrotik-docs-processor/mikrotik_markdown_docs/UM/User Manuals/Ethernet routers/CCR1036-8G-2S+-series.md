## [CCR1036-8G-2S+](https://mikrotik.com/product/CCR1036-8G-2Splus)

## [CCR1036-8G-2S+EM](https://mikrotik.com/product/CCR1036-8G-2SplusEM)

# Safety Warnings

Before you work on any equipment, be aware of the hazards involved with electrical circuitry, and be familiar with standard practices for preventing accidents.  
Ultimate disposal of this product should be handled according to all national laws and regulations.  
The Installation of the equipment must comply with local and national electrical codes.  
This unit is intended to be installed in the rackmount. Please read the mounting instructions carefully before beginning installation. Failure to use the correct hardware or to follow the correct procedures could result in a hazardous situation to people and damage to the system.  
This product is intended to be installed indoors. Keep this product away from water, fire, humidity or hot environments.  
Use only the power supply and accessories approved by the manufacturer, and which can be found in the original packaging of this product.  
Read the installation instructions before connecting the system to the power source.  
We cannot guarantee that no accidents or damage will occur due to the improper use of the device. Please use this product with care and operate at your own risk!  
In the case of device failure, please disconnect it from power. The fastest way to do so is by unplugging the power plug from the power outlet.  
It is the customer's responsibility to follow local country regulations. All Mikrotik devices must be professionally installed.  
This is a Class A product. In a domestic environment, this product might cause radio interference in which case the user might be required to take adequate measures.

# Quick start

The Ethernet port 1 has a default IP address for connecting: 192.168.88.1. Username is admin and there is no password (or, for some models, check user and wireless passwords on the sticker). The device doesn't have any other configuration applied by default, please set up WAN IP addresses, user password, and update the device.  
Connecting the device to the internet:

- Connect your ISP Ethernet cable to the Ethernet port1;
- Connect with your PC to the Ethernet port3;
- Open WinBox on your computer and check Neighbors tab for CCR;
- Choose the device and connect;
- Choose Quick Set on the left side of the screen;
- Set address Acquisition to automatic, or enter your Network details manually;
- Set your local Network IP Address 192.168.88.1;
- Type a secure password in the Password field and confirm again;
- Click Apply;
- The device will receive an IP if your Network has DHCP server enabled, or if you have entered Network details correct and internet connection will be available.
- Click on the Check for updates and on newly opened window choose Download&Install if new version if available.
- You are ready to use your device.

RouterOS includes many configuration options in addition to what is described in this document. We suggest starting here to get yourself accustomed to the possibilities: <https://mt.lv/help>. In case the IP connection is not available, the Winbox tool (<https://mt.lv/winbox>) can be used to connect to the MAC address of the device from the LAN side

# Powering

The device has dual removable (hot-swap compatible) power supply units AC **⏦** 110-240V with standard IEC compatible sockets. Maximum power consumption of 73 W.

# Reset button

The reset button has two functions:

- Hold this button during boot time until LED light starts flashing, release the button to reset RouterOS configuration.
- Or Keep holding the button for 5 more seconds until LED turns off, then release it to make the RouterBOARD look for Netinstall servers.

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# Mounting

The device is designed to use indoors and it can be mounted in a rackmount enclosure using provided rack mounts, or it can be placed on the desktop. Use a Phillips screwdriver to attach rackmount ears on both sides of the device if designated use is for rackmount enclosure:

![](/docs/download/attachments/19136610/worddavdcbcfbfbb5384f30180de01126c4ad1d.png?version=1&modificationDate=1583154304201&api=v2)

1. Attach rack ears to both sides of the device and tighten four screws to secure them in place, as shown on the picture to the right;
2. Place the device in rackmount enclosure and align with the holes so that the device fits conveniently;
3. Tighten screws to secure it in place.

 The device has no protection from water contamination, please ensure the placement of the device in a dry and ventilated environment. We recommend Cat6 cables for our devices.

# LEDs

The device has four LED lights. PWR1/2 indicates which power supply is being used. FAULT indicates a problem with the cooling fans. USER can be configured in software.

# Operating System Support

The device supports RouterOS software with the version number v6.46 at or above what is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.

# PCIe usage

M.2 Slot PCIe 4x, to install SSD please follow instructions:  
1. Turn off device (unplug power cords);2. Unscrew 6 screws which hold CCR upper lid;  
3. Open lid;  
4. Unscrew screw which will hold SSD;  
5. Insert SSD in m.2 slot;  
6. Attach power cords and check does SSD properly initializing;  
7. Screw back 6 lid screws.  
*Also please note, that by default you should use m.2 2280 form factor SSD.*

The CCR1036 models have PCIe Gen 2.0 x4 connection to the M.2 slot.  
Recommended are NVMe M.2 2280mm M key SSD disks with a capacity of up to 1TB.

# Safety Notice

Electric shock hazard. This equipment is to be serviced by trained personnel only.

To avoid pollution of the environment, please separate the device from household waste and dispose of it in a safe manner, such as in designated waste disposal sites. Familiarize yourself with the procedures for the proper transportation of the equipment to the designated disposal sites in your area.

# Federal Communication Commission Interference Statement

![](/docs/download/thumbnails/19136610/FCC_Logo_ez.jpg?version=1&modificationDate=1645712311138&api=v2)

This equipment has been tested and found to comply with the limits for a Class A digital device, pursuant to Part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference in a commercial installation.

This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instruction manual, may cause harmful interference to radio communications. Operation of this equipment in a residential area is likely to cause harmful interference in which case the user will be required to correct the interference at his own expense.

FCC Caution: Any changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate this equipment.  
This device complies with Part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation.  
Note: This unit was tested with shielded cables on the peripheral devices. Shielded cables must be used with the unit to ensure compliance.

# Innovation, Science and Economic Development Canada

This device complies with Industry Canada's license-exempt RSS standard(s). Operation is subject to the following two conditions: (1) this device may not cause interference, and (2) this device must accept any interference, including interference that may cause undesired operation of the device.  
Le présent appareil est conforme aux CNR d'Industrie Canada applicables aux appareils radio exempts de licence. L'exploitation est autorisée aux deux conditions suivantes: (1) l'appareil ne doit pas produire de brouillage, et (2) l'utilisateur de l'appareil doit accepter tout brouillage radioélectrique subi, même si le brouillage est susceptible d'en compromettre le fonctionnement.

This Class A digital apparatus complies with Canadian ICES-003.

Cet appareil numérique de la classe [A] est conforme à la norme NMB-003 du Canada.

CAN ICES-003 (A) / NMB-003 (A)

# UKCA marking

![](/docs/download/thumbnails/19136610/UKCA%20black%20fill.png?version=1&modificationDate=1645712311384&api=v2)

# Eurasian Conformity Mark

Информация о дате изготовления устройства указана в конце серийного номера на его наклейке через дробь. Первая цифра означает номер года (последняя цифра года), две последующие означают номер недели.

Изготовитель: Mikrotikls SIA, Aizkraukles iela 23, Riga, LV-1006, Латвия, [support@mikrotik.com](mailto:support@mikrotik.com). Сделано в Китае, Латвии или Литве. Cм. на упаковке.

Для получения подробных сведений о гарантийном обслуживании обратитесь к продавцу.

Продукты MikroTik, которые поставляются в Евразийский таможенный союз, оцениваются с учетом соответствующих требований и помечены знаком EAC, как показано ниже:

![](/docs/download/thumbnails/19136610/worddav2dbdcdec016932ec5ac49dffd1b3e539.png?version=1&modificationDate=1583154304217&api=v2)

# Norma Oficial Mexicana

EFICIENCIA ENERGETICA CUMPLE CON LA NOM-029-ENER-2017.

La operacion de este equipo esta sujeta a las siguientes dos condiciones:

- Es posible que este equipo o dispositivo no cause interferencia perjudicial y.
- Este equipo debe aceptar cualquier interferencia, incluyendo la que pueda causar su operacion no deseada.

Fabricante: Mikrotikls SIA, Unijas iela 2, Riga, LV-1039, Latvia.

País De Origen: Letonia; Lituania; China (Republica Popular); Estados Unidos De America; Mexico.

Por favor contacte a su distribuidor local para preguntas regionales específicas. La lista de importadores se puede encontrar en nuestra página de inicio – <https://mikrotik.com/buy/latinamerica/mexico>.

# CE Declaration of Conformity

Manufacturer: Mikrotikls SIA, Unijas iela 2, Riga, Latvia, LV1039.

The full text of the EU Declaration of Conformity is available at the following internet address: [https://mikrotik.com/products![](https://help.mikrotik.com/docs/images/icons/linkext7.gif)](https://mikrotik.com/products)

*Information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up to date version of this document.*