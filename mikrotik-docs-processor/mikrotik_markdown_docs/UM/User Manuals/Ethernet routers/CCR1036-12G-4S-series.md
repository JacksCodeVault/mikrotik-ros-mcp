## [CCR1036-12G-4S-EM](https://mikrotik.com/product/CCR1036-12G-4S-EM)

## [CCR1036-12G-4S](https://mikrotik.com/product/CCR1036-12G-4S-149)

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

# First Use

The device comes preinstalled with RouterOS and is ready to use. The ETH1 port has a default IP address for connecting: 192.168.88.1. The username is admin and there is no password (or, for some models, check user and wireless passwords on the sticker). Please connect with your web browser to this IP address and choose Webfig to configure it. In case the IP connection is not available, the Winbox tool ([https://mt.lv/winbox![](https://help.mikrotik.com/docs/images/icons/linkext7.gif)](https://mt.lv/winbox)) can be used to connect to the MAC address of the device.  
The device doesn't have any other configuration or firewall rules applied by default, please connect to it, and set up IP addresses, users, passwords, firewall, etc. Please ensure you have prevented unauthorized access from public networks by use of the firewall filters and restrictions available in the IP services menu in RouterOS. Detailed info on how to upgrade the device <https://mt.lv/upgrade>;  
See this page for connection and configuration guides: +[https://mt.lv/help+![](https://help.mikrotik.com/docs/images/icons/linkext7.gif)](https://mt.lv/help+)

# Powering

The device accepts powering from two redundant power supplies, each accepts 100-240 V AC power. You can use either, or both at the same time. Up to 60 W power consumption.

# Extension Slots and Ports

- 12x 10/100/1000 Ethernet ports.
- 4x SFP cage
- USB 2.0 type A
- One M.2 slot, type PCIe x4
- RJ45 console port  
  ***Etherboot / Netinstall is available on port ETH12.***

Recommended are M.2 PCIe NVMe 2280mm M key SSD disks with a capacity of up to 1TB.

# Mounting

The device is designed to use indoors and it can be mounted in a rackmount enclosure using provided rack mounts, or it can be placed on the desktop. Use a Phillips screwdriver to attach rackmount ears on both sides of the device if designated use is for rackmount enclosure:

![](/docs/download/attachments/19136602/worddavdcbcfbfbb5384f30180de01126c4ad1d.png?version=1&modificationDate=1597214161756&api=v2)

1. Attach rack ears to both sides of the device and tighten four screws to secure them in place, as shown in the picture.
2. Place the device in a rackmount enclosure and align with the holes so that the device fits conveniently.
3. Tighten screws to secure it in place.

*The device has no protection from water contamination, please ensure the placement of the device in a dry and ventilated environment.* *We recommend shielded Cat5/6 cables for our devices.* *Mounting and configuration of this device should be done by a qualified person.*

# Buttons and Jumpers

The RouterBOOT reset button has the following functions. Press the button and apply the power, then:

- Release the button when green LED starts flashing, to reset RouterOS configuration to defaults.
- Release the button when the LED turns solid green to clear all configuration and defaults.
- Release the button after LED is no longer lit (~20 seconds) to cause the device to look for Netinstall servers (required for reinstalling RouterOS over the network).

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.  
The Mode button is not functional by default but can be assigned any script in the menu /system routerboard mode-button

# LEDs

The device has four LED lights. PWR1/2 indicates which power supply is being used. FAULT indicates a problem with the cooling fans. USER can be configured in software.

# Operating System Support

The device supports RouterOS software with the version number at or above what is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.

# Safety Notice

Electric shock hazard. This equipment is to be serviced by trained personnel only. This is a class A device, operating it near residential radio equipment could cause radio interference.

To avoid pollution of the environment, please separate the device from household waste and dispose of it in a safe manner, such as in designated waste disposal sites. Familiarize yourself with the procedures for the proper transportation of the equipment to the designated disposal sites in your area.

# Federal Communication Commission Interference Statement

![](/docs/download/thumbnails/19136602/FCC_Logo_ez.jpg?version=1&modificationDate=1645712942405&api=v2)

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

![](/docs/download/thumbnails/19136602/UKCA%20black%20fill.png?version=1&modificationDate=1645712893783&api=v2)

# Eurasian Conformity Mark

Информация о дате изготовления устройства указана в конце серийного номера на его наклейке через дробь. Первая цифра означает номер года (последняя цифра года), две последующие означают номер недели.

Изготовитель: Mikrotikls SIA, Aizkraukles iela 23, Riga, LV-1006, Латвия, [support@mikrotik.com](mailto:support@mikrotik.com). Сделано в Китае, Латвии или Литве. Cм. на упаковке.

Для получения подробных сведений о гарантийном обслуживании обратитесь к продавцу.

Продукты MikroTik, которые поставляются в Евразийский таможенный союз, оцениваются с учетом соответствующих требований и помечены знаком EAC, как показано ниже:

![](/docs/download/thumbnails/19136602/worddav2dbdcdec016932ec5ac49dffd1b3e539.png?version=1&modificationDate=1583154121631&api=v2)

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