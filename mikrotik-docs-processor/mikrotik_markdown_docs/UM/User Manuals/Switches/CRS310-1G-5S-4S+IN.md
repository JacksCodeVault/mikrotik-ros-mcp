![](/docs/download/attachments/116555818/crs310.png?version=1&modificationDate=1771836774290&api=v2)

## [CRS310-1G-5S-4S+IN](https://mikrotik.com/product/crs310_1g_5s_4s_in)

# Safety Warnings

Before you work on any equipment, be aware of the hazards involved with electrical circuitry, and be familiar with standard practices for preventing accidents.  
Ultimate disposal of this product should be handled according to all national laws and regulations.  
The Installation of the equipment must comply with local and national electrical codes.  
This unit is intended to be installed in the rackmount. Please read the mounting instructions carefully before beginning installation. Failure to use the correct hardware or to follow the correct procedures could result in a hazardous situation for people and damage to the system.  
This product is intended to be installed indoors. Keep this product away from water, fire, humidity, or hot environments.  
Use only the power supply and accessories approved by the manufacturer, which can be found in the original packaging of this product.  
Read the installation instructions before connecting the system to the power source.  
We cannot guarantee that no accidents or damage will occur due to the improper use of the device. Please use this product with care and operate at your own risk!  
In the case of device failure, please disconnect it from power. The fastest way to do so is by unplugging the power plug from the power outlet.  
It is the customer's responsibility to follow local country regulations, including operation within legal frequency channels, output power, cabling requirements, and Dynamic Frequency Selection (DFS) requirements. All Mikrotik devices must be professionally installed.

# Quick start

- Connect with your PC to any Ethernet port;
- Connect the device to a power source;
- Configure the IP settings of your network card to 192.168.88.2/24;
- Use WebFig in a web browser or the "WinBox" configuration tool <https://mt.lv/winbox>; **multiple configuration methods are available to ensure accessibility;**
- Open [http://192.168.88.1](http://192.168.88.1/) in a web browser to start setup. If the IP address is unavailable, use WinBox and choose the "Neighbors" tab to find the device. Proceed to connect using the MAC address. The username is "admin", and there is no password (or, for some models, check user and wireless passwords on the sticker);
- For a manual update of the device, visit [mikrotik.com](http://mikrotik.com), select your model, and locate the required packages in the "Downloads" section;
- Upload downloaded packages to the WebFig or WinBox "Files" menu and reboot the device;
- By upgrading your RouterOS software to the latest version, you can ensure optimal performance, stability, and security updates;
- Set up your router password.

# Mounting

![](/docs/download/attachments/116555818/worddavdcbcfbfbb5384f30180de01126c4ad1d.png?version=1&modificationDate=1649074125694&api=v2)

The device is designed to use indoors and it can be mounted in a rackmount enclosure using provided rack mounts, or it can be placed on the desktop. Please attach rubber pegs on the bottom of the router if the desired placement is on the flat surface or use a Phillips screwdriver to attach rackmount ears on both sides of the device if the designated use is for rackmount enclosure.

1. Attach rack ears to both sides of the device and tighten four screws to secure them in place, as shown in the picture to the right.
2. Place the device in a rackmount enclosure and align it with the holes so that the device fits conveniently.
3. Tighten screws to secure it in place.

The IP rating scale for this device is IPX0. The device has no protection from water contamination, please ensure the placement of the device in a dry and ventilated environment.  
We recommend shielded Cat5/6 cables for our devices.  
*The mounting and configuration of this device should be done by a qualified person.*

# Powering

The device accepts 18-57 V DC ⎓ from the direct-input power jack (5.5 mm outside and 2 mm inside, female, pin positive plug) accepts. The management port accepts 802.3af/at and passive PoE power input (18-57 V DC).  
The power consumption of this device under maximum load is up to 20 W.

# Extension Slots and Ports

| **Product Code** | CRS310‑1G‑5S‑4S+IN |
| --- | --- |
| **CPU** | 98DX226S, 800 MHz |
| **CPU Architecture** | ARM 32bit |
| **CPU Core Count** | 2 |
| **Switch Chip Model** | 98DX226S |
| **RAM** | 256 MB DDR3 |
| **Storage** | 16 MB Flash |
| **10/100/1000 Mbps Ethernet (RJ45)** | 1 |
| **1G SFP Ports** | 5 |
| **10G SFP+ Ports** | 4 |
| **Operating System** | RouterOS v7 (License Level 5) |
| **Operating Temperature** | ‑40 °C to +70 °C |
| **Case Dimensions** | 200 × 166 × 44.5 mm |

# Configuration

Full documentation for RouterOS is available at: <https://mt.lv/help>.  
You can configure the device using WebFig in a web browser or the "WinBox" configuration tool <https://mt.lv/winbox>; multiple configuration methods are available to ensure accessibility.To start setup, open [http://192.168.88.1](http://192.168.88.1/) in a web browser to start setup. If the IP address is unavailable, use WinBox and choose the "Neighbors" tab to find the device. Proceed to connect using the MAC address. The username is "admin", and there is no password (or, for some models, check user and wireless passwords on the sticker).  
The device is equipped with an RJ45 serial port, set by default to 115200 bit/s, 8 data bits, 1 stop bit, no parity. For recovery purposes, it is possible to reinstall the device from the network, see the [Reset button](https://help.mikrotik.com/docs/spaces/UM/pages/271974525/CRS304-4XG-IN#CRS3044XGIN-Resetbutton).

[Marvell Prestera switch chip features](https://help.mikrotik.com/docs/spaces/ROS/pages/30474317/Marvell+Prestera+switch+chip+features).

# Reset button

- To reset the configuration, unplug the device from power, press and hold the Reset button, and release it when the USER (USR) LED starts flashing.
- To load the backup bootloader, press and hold the Reset button before applying power, then release it after three seconds.
- To initiate the  [Netinstall](https://help.mikrotik.com/docs/display/ROS/Netinstall) process (booting the device in BOOTP mode to reinstall RouterOS), press and hold the Reset button, power on the device, and wait for the USER (USR) LED to flash, then become stable. When the USR LED turns off, release the Reset button.

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# LED indicators

- The power LED is lit when the router is powered by the DC jack or PoE.
- The user LED can be configured from RouterOS.
- The port LEDs indicate the individual Ethernet and SFP port activity.

# Accessories

The package includes the following accessories that come with the device:

![](/docs/download/attachments/116555818/image2020-2-24_14-15-21.png?version=1&modificationDate=1649074125678&api=v2)

Please visit the wiki pages for the MikroTik SFP module compatibility table: [MikroTik wired interface compatibility](https://help.mikrotik.com/docs/display/ROS/MikroTik+wired+interface+compatibility).

# Operating system support

The CRS310-1G-5S-4S+IN supports RouterOS version 6 and RouterOS version 7 or later. The specific factory-installed RouterOS version number is indicated in the RouterOS menu under /system resource. Other operating systems have not been tested and are not officially supported.

*Information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up to date version of this document.*