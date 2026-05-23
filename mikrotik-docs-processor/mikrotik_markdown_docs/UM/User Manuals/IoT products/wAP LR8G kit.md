## [wAP LR8G kit](https://mikrotik.com/product/wap_lr8g_kit)

The wAP is a small weatherproof device with an integrated LR8 card for UDP packet forwarding to the chosen server.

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

**Exposure to Radio Frequency Radiation:**This MikroTik equipment complies with the European Union radiation exposure limits set forth for an uncontrolled environment. This MikroTik device should be installed and operated no closer than 20 centimeters from your body, occupational user, or the general public.

# Quickstart

- Make sure your ISP is allowing hardware change and will issue an automatic IP address;
- Open the bottom lid;
- Connect an external antenna to the SMA connector;
- Connect the device to the power source;
- Connect your ISP cable to the Ethernet port;
- Navigate to the network connections section on your computer and locate the wireless network named *"MikroTik-..."*. Proceed to connect to it (check the wireless passwords on the sticker);
- Configure via a wireless network using a mobile app. Alternatively, use a web browser through *WebFig*or the *WinBox*configuration tool <https://mt.lv/winbox>;
- Download and open *WinBox*, and choose the *Neighbors*tab to find the device;
- The default IP address is 192.168.88.1. Click on the IP address. If the IP is not available, use *WinBox* and connect using the MAC address. The username is *"admin"* and there is no password(or, for some models, check user and wireless passwords on the sticker);
- Click the "Check for updates" button and update RouterOS to the latest version;
- For a manual update of the device, visit the products page at <https://mikrotik.com/products> to find your product. The required packages are accessible under the *"Support&Downloads"* menu;
- Upload downloaded packages to the *WebFig**or* *WinBox* *"Files"* menu and reboot the device;
- By upgrading your RouterOS software to the latest version, you can ensure optimal performance, stability, and security updates;
- In the *"QuickSet"* menu set up the following: Choose your country, to apply country regulation settings;
- Set up your wireless network password in the left field;
- Set up your router password in the bottom field;
- Find *LR Gateway ID* on the label within the product and register it in your Network Server.

# 

# Expansion slots and ports

![](/docs/download/attachments/298975307/worddavce41d1c1b9075684fc0706decb6269dd.png?version=1&modificationDate=1739446345236&api=v2)

1. 10/100 Ethernet port, supporting automatic cross/straight cable correction (Auto MDI/X). Either straight or crossover cable can be used for connecting to other network devices.
2. External SMA antenna connector already connected to the LR8G card that is used for LoRa frequencies.
3. External SMA antenna connector already connected to the LR8G card that is used for GPS reception.
4. LED indicating the power state of the device.
5. LED Indicating the activity of the Wireless network.
6. Automotive connector. Pinout: A - reserved for future use (orange), B - reserved for future use (blue), C - ground (black), D – power in (red).

- MiniPCIe slot with an integrated LR8G card.
- Integrated Wireless module operating at 2.4 GHz, 802.11b/g/n protocol.
- SIM Slot.

# Powering

The device accepts power in the following ways:

- The Ethernet port accepts passive PoE 9-28 V DC ⎓.
- Direct-input power jack (5.5 mm outside and 2 mm inside, female, pin-positive plug) accepts 9-28 V DC⎓.
- Automotive connector 12-30 V DC⎓.

The power consumption under maximum load can reach 7 W.  
Connecting to a PoE Adapter:

1. Connect the Ethernet cable from the device to the PoE+DATA port of the PoE adapter.
2. Connect an Ethernet cable from your local network (LAN) to the PoE adapter.
3. Connect the power cord to the adapter, and then plug the power cord into a power outlet.

# Mounting

The device can be mounted in several ways: pole, wall, ceiling or it can be placed in a specially designed MikroTik holder which comes with the package. The package also includes a drill hole template with detailed mounting instructions, to help you with the Ethernet cable installation and attachment to a ceiling or a wall. Steel bracket to put on the other side of a dropdown ceiling tile and two screws and wall anchors. Zip ties or steel clamps for mounting on the pole.

The IP rating scale for this device is IP54. When mounting outdoors, please ensure that any cable openings are directed downwards. We recommend using the POE injector and proper grounding with Cat6 shielded cable. When using and installing this device please pay attention to Maximum Permissible Exposure (MPE) safety distance with a minimum of 20 cm between the radiator and your body.

**Mounting on the mast or pole:**  
*\* It's recommended to use electrical tape to increase friction between materials.*  
![](/docs/download/attachments/298975307/worddavfeab95dc2851e833db4e23ae758a6c1d.png?version=1&modificationDate=1739446345301&api=v2)

1. Mount plastic tie straps to steel bracket guiding them through holes.
2. Mount the bracket to the device.
3. Secure them with a screw.
4. Mount and align the device on the pole or mast.
5. Guide the Ethernet cable through the opening and connect it to the Ethernet port.
6. Close the bottom latch and secure it with a screw.

It's recommended to secure the Ethernet cable to the pole using zip ties. The distance from the device is approximately 30 cm.

**Mounting unit on the wall:**  
![](/docs/download/attachments/298975307/worddav69823f128bad2ec6044a62c61dae8828.png?version=1&modificationDate=1739446345315&api=v2)

1. Use included a template to mark spots for drilling holes. And if needed for Ethernet cable. Align accordingly, it will depend on how the device will be mounted finally.
2. Insert dowels if needed, depending on the wall structure and material.
3. Place included a steel bracket on the wall.
4. Use screws to secure it in place.
5. Extend your Ethernet cable through the opening and connect to the Ethernet port.
6. Mount the device on the steel bracket
7. Secure it in place with the screw.
8. Close the bottom latch.

Avoid mounting the device on the low ground spot, as you won't be able to attach and close the bottom latch.

**Mounting on the ceiling:**  
![](/docs/download/attachments/298975307/worddave5c1e23fd8f38eb305de915ea3609bb1.png?version=1&modificationDate=1739446345328&api=v2)

A Special bracket is included in the package to mount on the drop ceiling. As it consists of two parts, to be attached on both sides of the ceiling tile.

1. Use the template to mark spots for holes.
2. Place both mounting brackets on the spot.
3. Secure them together using screws.

Continue assembling in the same manner if mounting on the wall.

1. Extend your Ethernet cable through the opening and connect to the Ethernet port.
2. Mount the device on the steel bracket.
3. Secure it in place with the screw.
4. Close the bottom latch.

# Bottom Lid

- The bottom lid is secured in place with the captive screw.

![](/docs/download/attachments/298975307/worddavf9d64e5d4da7d1db76c0a479e1959fd3.png?version=1&modificationDate=1739446345343&api=v2)

- Use a Torx T20 screwdriver to unscrew it, but do not remove the screw completely.

![](/docs/download/attachments/298975307/worddav808b8a4013f2b26d3a99b4b85417f536.png?version=1&modificationDate=1739446345356&api=v2)

- Pull the cover in the opposite direction from the device to remove it.

![](/docs/download/attachments/298975307/worddava4a960260b39a8f742893b001ac9fb6e.png?version=1&modificationDate=1739446345369&api=v2)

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

For more detailed information on LoRa settings, check the guide over [here](https://help.mikrotik.com/docs/display/ROS/General+Properties).

The configuration example, for both UDP and LNS scenarios with [The Things Stack](https://console.cloud.thethings.network/) server, can be found [here](https://help.mikrotik.com/docs/display/ROS/The+Things+Stack).

We recommend clicking the "Check for updates" button in the QuickSet menu, as updating your RouterOS software to the latest version ensures the best performance and stability. For wireless models, please make sure you have selected the country where the device will be used, to conform with local regulations.  
RouterOS includes many configuration options in addition to what is described in this document. We suggest starting here to get yourself accustomed to the possibilities: <https://mt.lv/help>. In case IP connection is not available, the Winbox tool (<https://mt.lv/winbox>) can be used to connect to the MAC address of the device from the LAN side (all access is blocked from the Internet port by default).  
For recovery purposes, it is possible to boot the device for reinstallation, see the section [Buttons and Jumpers](#wAPLR8Gkit-ButtonsandJumpers).

# MikroTik mobile app

Use the MikroTik smartphone app to configure your router in the field, or to apply the most basic initial settings for your MikroTik home access point.

![](/docs/download/attachments/298975307/worddav90b536202301fa410028bd0e2ac949b9.png?version=1&modificationDate=1739446345380&api=v2)

1. Scan the QR code and choose your preferred OS.
2. Install and open the application.
3. By default, the IP address and user name will be already entered.
4. Click Connect to establish a connection to your device through a wireless network.
5. Choose Quick setup and the application will guide you through all basic configuration settings in a couple of easy steps.
6. An advanced menu is available to fully configure all necessary settings.

# Antenna usage

We recommend using an external antenna, which can be obtained separately, like our "LoRa omni antenna". The antenna has a pole mount and cable ready to use with LR cards - <https://mikrotik.com/product/868_omni_antenna>.  
The SMA connector located under the bottom door is already connected to the LR card and ready to be used. Please see the [Mounting](#wAPLR8Gkit-Mounting) section on how to remove the door.

Please connect and disconnect the antenna, when the device is turned off!

**Internal antenna** 2 dBi can be used for setups where the distance to the gateway is closer than 1km. By default, the antenna is not connected to the card! To use an internal antenna:

- Open the bottom door (see "[Mounting](#wAPLR8Gkit-Mounting)").

![](/docs/download/attachments/298975307/worddavf67a4b9754755d04092c86219cdb377a.png?version=1&modificationDate=1739446345392&api=v2)

- Use the PH2 screwdriver to remove the screw.
- Disassemble the upper case from the bottom by sliding them to opposite sides.

![](/docs/download/attachments/298975307/worddav8f16e9c2ada96b6e6050e385c459f37d.png?version=1&modificationDate=1739446345403&api=v2)

- Locate the internal antenna cable and attach it to the LR card (connector labeled "RFIO"):

![](/docs/download/attachments/298975307/image-2025-5-27_16-0-54.png?version=1&modificationDate=1748350854932&api=v2)

- The other connector (labeled "GPS"), is used for connecting GPS antennas.
- Reassembly.

# Buttons and jumpers

The reset button has three functions:

- Hold this button during boot time until the LED light starts flashing, and release the button to reset the RouterOS configuration (total 5 seconds).
- Keep holding for 5 more seconds, LED turns solid, release now to turn on CAP mode. The device will now look for a CAPsMAN server (total of 10 seconds).
- Or Keep holding the button for 5 more seconds until the LED turns off, then release it to make the RouterBOARD look for Netinstall servers (total 15 seconds).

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

The device supports RouterOS software with version number v7.17 at or above which is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.  
RouterOS LR support is limited to MikroTik LR cards, it does not support 3rd party Lora cards.

To avoid pollution of the environment, please separate the device from household waste and dispose of it in a safe manner, such as in designated waste disposal sites. Familiarize yourself with the procedures for the proper transportation of the equipment to the designated disposal sites in your area.

*Note. The information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up-to-date version of this document.*