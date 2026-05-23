![](/docs/download/thumbnails/150601861/image-2022-10-4_12-29-37.png?version=1&modificationDate=1664875556503&api=v2)

## [FiberBox Plus](https://mikrotik.com/product/fiberboxplus) ([CRS305-1G-4S+OUT](https://help.mikrotik.com/docs/pages/viewpage.action?pageId=120782881))

# Safety Warnings

Before you work on any equipment, be aware of the hazards involved with electrical circuitry, and be familiar with standard practices for preventing accidents.  
Ultimate disposal of this product should be handled according to all national laws and regulations.  
The Installation of the equipment must comply with local and national electrical codes.  
This unit is intended to be installed in the rackmount. Please read the mounting instructions carefully before beginning installation. Failure to use the correct hardware or to follow the correct procedures could result in a hazardous situation to people and damage to the system.  
This product is intended to be installed indoors. Keep this product away from water, fire, humidity, or hot environments.  
Use only the power supply and accessories approved by the manufacturer, which can be found in the original packaging of this product.  
Read the installation instructions before connecting the system to the power source.  
We cannot guarantee that no accidents or damage will occur due to the improper use of the device. Please use this product with care and operate at your own risk!  
In the case of device failure, please disconnect it from power. The fastest way to do so is by unplugging the power plug from the power outlet.  
It is the customer's responsibility to follow local country regulations, including operation within legal frequency channels, output power, cabling requirements, and Dynamic Frequency Selection (DFS) requirements. All Mikrotik devices must be professionally installed.

# Quickstart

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

[![](/docs/rest/documentConversion/latest/conversion/thumbnail/150601875/1)](/docs/download/attachments/150601861/MOUNT-INSTR-1.pdf?version=1&modificationDate=1664875909163&api=v2)

# Powering

- Number of DC inputs 3 (PoE-in, DC jack, 2-pin terminal)
- PoE-in input Voltage 42-57 V 802.3af/at
- DC jack input Voltage 24-57 V
- 2-pin terminal input Voltage 24-57 V
- Power adapter nominal voltage 48 V
- Power adapter nominal current 1.2 A
- Max power consumption (without attachments) 7 W
- Max power consumption 17 W

\* -48V power is NOT compatible with PoE-in and +24V (or any other minus grounded PSU)! We strongly  
suggest using the included power supply

Connecting to a POE Adapter:

1. Connect the Ethernet cable from the device to the POE port of the POE adapter.
2. Connect an Ethernet cable from your LAN to the LAN port of the POE adapter, please mind arrows for data and power flow.
3. Connect the power cord to the adapter, and then plug the power cord into a power outlet.

# Configuration

Full documentation for RouterOS is available at: <https://mt.lv/help>.  
You can configure the device using WebFig in a web browser or the "WinBox" configuration tool <https://mt.lv/winbox>; multiple configuration methods are available to ensure accessibility.To start setup, open [http://192.168.88.1](http://192.168.88.1/) in a web browser to start setup. If the IP address is unavailable, use WinBox and choose the "Neighbors" tab to find the device. Proceed to connect using the MAC address. The username is "admin", and there is no password (or, for some models, check user and wireless passwords on the sticker).  
The device is equipped with an RJ45 serial port, set by default to 115200 bit/s, 8 data bits, 1 stop bit, no parity. For recovery purposes, it is possible to reinstall the device from the network, see the [Reset button](https://help.mikrotik.com/docs/spaces/UM/pages/271974525/CRS304-4XG-IN#CRS3044XGIN-Resetbutton).

[Marvell Prestera switch chip features user manual](https://help.mikrotik.com/docs/spaces/ROS/pages/30474317/Marvell+Prestera+switch+chip+features)

# Extension Slots and Ports

| **Product Code** | CRS305‑1G‑4S+OUT (FiberBox Plus) |
| --- | --- |
| **CPU** | 98DX226S, 800 MHz |
| **CPU Architecture** | ARM 32bit |
| **CPU Core Count** | 2 |
| **Switch Chip Model** | 98DX226S |
| **RAM** | 256 MB |
| **Storage** | 16 MB Flash |
| **1G Ethernet (RJ45)** | 1 |
| **10G SFP+ Ports** | 4 |
| **Serial Console (RJ45)** | 1 |
| **Operating System** | RouterOS v7 (license level 5) / SwOS (Dual boot) |
| **Operating Temperature** | ‑40 °C to +70 °C |
| **Case Dimensions** | 330 × 200 × 70 mm |
| **Ingress Protection** | IP66 |

# Reset button

To use the reset button, hold it and then turn on the device, while still holding the button.

- Release the button when the green LED starts flashing, to reset the RouterOS configuration. To not load the backup bootloader, you can start holding the button after power is already applied.
- Release the button after LED is no longer flashing (~20 seconds) to cause the device to look for Netinstall servers (required for reinstalling RouterOS over the network). You can also release the button at the time when the device has appeared in the Netinstall utility device list.

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# Accessories

The package includes the following accessories that come with the device:

![](/docs/download/attachments/150601861/image-2026-2-23_17-40-5.png?version=1&modificationDate=1771861205330&api=v2)

Please visit help pages for MikroTik SFP module compatibility and configuration table: [MikroTik wired interface compatibility](https://help.mikrotik.com/docs/spaces/ROS/pages/220233794/MikroTik+wired+interface+compatibility)

# Operating system support

The device supports dual boot with SwOS version 2.9 and later, as well as RouterOS version 7 or above. The specific factory-installed RouterOS version is indicated in the RouterOS menu under `/system resource`. Other operating systems have not been tested and are not officially supported.

*Information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up to date version of this document.*