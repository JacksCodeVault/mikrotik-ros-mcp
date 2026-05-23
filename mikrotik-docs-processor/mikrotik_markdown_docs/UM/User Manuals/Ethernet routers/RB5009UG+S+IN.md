## [RB5009UG+S+IN](https://mikrotik.com/product/rb5009ug_s_in)

![](/docs/download/thumbnails/78086262/image2021-7-28_15-55-29.png?version=1&modificationDate=1627476929877&api=v2)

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

# Setup

- Make sure your ISP is accepting hardware changes and will automatically assign an IP address;
- Connect the ISP cable to the Ethernet1 port;
- Configure your network card settings to obtain the IP address automatically using DHCP;
- Connect the PC to any port except Ethernet1;
- Connect the device to a power source;
- Configuration should be made using a web browser WebFig or the WinBox configuration tool [https://mt.lv/WinBox](https://mt.lv/winbox); **multiple configuration methods are available to ensure accessibility;**
- Open [http://192.168.88.1](http://192.168.88.1/) in a web browser to start setup. If the IP address is unavailable, use WinBox and connect using the MAC address. The username is "admin" and there is no password (or, for some models, check user and wireless passwords on the sticker);
- Click the "Check for updates" button and update RouterOS to the latest version;
- For a manual update, visit the products page at <https://mikrotik.com/products> to find your product. The required packages are accessible under the "Support&Downloads" menu;
- Upload downloaded packages to the WinBox "Files" menu and reboot the device;
- By upgrading your RouterOS software to the latest version, you can ensure optimal performance, stability, and security updates;
- Set up your router password.

# Powering

The power consumption under maximum load can reach 20 W. The device accepts power from the power jack or from the first Ethernet port:

- Direct-input power jack (5.5 mm outside and 2 mm inside, female, pin positive plug) accepts 24-57 V DC.
- The First Ethernet port accepts Power over Ethernet 24-57 V DC.
- The 2-pin terminal on the side accepts 24-57 V DC.
- 2-pin terminal specifications: Connector Plug P=5.08mm 1x2pin RA TH Tin plated 300V 10A

Connecting to a POE Adapter:

1. Connect the Ethernet cable from the device to the POE port of the POE adapter.
2. Connect an Ethernet cable from your LAN to the LAN port of the POE adapter, please mind arrows for data and power flow.
3. Connect the power cord to the adapter, and then plug the power cord into a power outlet.

# Configuration

Once logged in, we recommend clicking the "Check for updates" button in the QuickSet menu, as updating your RouterOS software to the latest version ensures the best performance and stability. For wireless models, please make sure you have selected the country where the device will be used, to conform to local regulations.  
RouterOS includes many configuration options in addition to what is described in this document. We suggest starting here to get yourself accustomed to the possibilities: <https://mt.lv/help>. In case an IP connection is not available, the Winbox tool (<https://mt.lv/winbox>) can be used to connect to the MAC address of the device from the LAN side (all access is blocked from the Internet port by default).  
For recovery purposes, it is possible to boot the device for reinstallation, see section [Buttons and jumpers](#RB5009UG+S+IN-Buttonsandjumpers).

# Mounting

The device is designed to use indoors and it can be mounted on the wall, or it can be placed on the desktop.

![](/docs/download/attachments/78086262/image2021-7-28_16-1-26.png?version=1&modificationDate=1627477286993&api=v2)

1. Find the designed mounting holes on both sides of the device, as shown in the picture;
2. Use provided screws to secure the device to the wall;
3. Based on the wall material you can use a drill bit and provided dowels.

The device has no protection from water contamination, please ensure the placement of the device in a dry and ventilated environment.  
We recommend Cat6 cables for our devices.  
*The mounting and configuration of this device should be done by a qualified person.*

# Rackmount

If desired placement is rackmount, additional brackets can be purchased separately:

### [RB5009 rackmount kit K-79](https://mikrotik.com/product/rb5009_mount)

*![](/docs/download/attachments/78086262/image2021-7-28_16-8-26.png?version=1&modificationDate=1627477706394&api=v2)*

# Extension slots and ports

- Product code RB5009UG+S+IN
- CPU 88F7040 1.4 GHz
- CPU architecture ARM 64bit
- CPU core count 4
- Size of RAM 1 GB
- RAM type DDR4
- Storage 1 GB, NAND
- Number of 1G Ethernet ports 7
- Number of 2.5G Ethernet ports 1
- Number of 10G SFP+ ports 1
- USB port 1 (3.0 type A)
- Operating system RouterOS (License level 5)
- Switch chip model 88E6393
- Dimensions 220 x 125 x 22 mm
- Operating temperature -40°C to +60°C

# Buttons and jumpers

The RouterBOOT reset button has the following functions. Press the button and apply the power, then:

- Release the button when the green LED starts flashing, to reset the RouterOS configuration to defaults.
- Release the button after LED is no longer lit (~20 seconds) to cause a device to look for Netinstall servers (required for reinstalling RouterOS over the network).

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# LED

- Hidden Green LED behind the Reset button is a USER LED
- Blue LED 1 is the DC1 Power LED
- Blue LED 2 is the DC2 Power LED
- Green SFP+ LED is an SFP+ port link and activity LED
- Ethernet RJ45 Green LEDs are Ethernet port link and activity LEDs
- Ethernet RJ45 Port 1 Orange LED is PoE-in status LED
- Ethernet RJ45 Port 2-8 Orange LEDs are unused on this model

# Accessories

The package includes the following accessories that come with the device:

- ADAPT1\_EU/US Switching Power Supply 24V 1.5A 36W
- SET1\_ K-55 fastening set
- PAD1\_ 4 pcs Pad D=7; H=1.5 mm, black, one side adhesive 3M988T

Please visit help pages for the MikroTik SFP module compatibility table: <https://help.mikrotik.com/docs/spaces/ROS/pages/220233794/MikroTik+wired+interface+compatibility>

# Operating system support

The device supports RouterOS software version 7 and higher. The specific factory-installed version number is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.

To avoid pollution of the environment, please separate the device from household waste and dispose of it in a safe manner, such as at designated waste disposal sites. Familiarize yourself with the procedures for the proper transportation of the equipment to the designated disposal sites in your area.

*Information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up-to-date version of this document.*