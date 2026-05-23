## LoRa card installation

LtAP LTE kit will be used as example in this section.

Open your routers case. Once you have removed all the screws carefully move the upper case to the left side, as the LTE antennas are attached to the inner side of it.

![](attachments/50692141/50692144.png)

Insert R11e-LoRa card into the mini-PCIe slot and apply two screws to the threaded inserts.

![](attachments/50692141/50692166.jpeg)

Attach antenna to the card (UFL connector)

In this case UFL → SMA cable is also used, as the LtAP's case has a specific slot for it.

![](attachments/50692141/50692167.jpeg)

Once the previous steps are done, you can close the routers case and move on to configuration.

## Configuration

### GUI setup

Connect to your router via Winbox or WebFig.

Winbox can be downloaded in the link given below:

<https://mikrotik.com/download>

![](attachments/50692141/218759188.png)

It is Highly recommended to upgrade your RouterOS version to the latest available. Installing the version will perform a reboot:

![](attachments/50692141/218759191.png)

If your device does not have **IoT>LoRa** menu, download "**Extra packages**" specifically for your routers architecture and rOS version. You can see the type of your routers architecture at the top of Winbox window or in System →  Resources → Architecture Name.

<https://mikrotik.com/download>

![](attachments/50692141/218759185.png)

Once the package is downloaded and extracted, upload the **IoT** package to your router. It can be done via drag & drop as well. It should appear in the files folder after the upload is complete, reboot your router (System → Reboot) to install the package:

![](attachments/50692141/218759196.png)

After the reboot, the package should be visible in the Package list:

![](attachments/50692141/218759195.png)

Check if the LoRa gateway has initialized under **IoT>LoRa>Devices**. If it is LtAP model, make sure to set USB Type to Mini-PCIe:

![](attachments/50692141/218759198.png)

Once the gateway has shown up (under **IoT>LoRa>Devices**) select it, choose Network Servers from the default ones or add your own (under **IoT>LoRa>Servers**) and enable it:

![](attachments/50692141/232816856.png)

Navigate to Traffic tab to monitor the surrounding nodes sending requests:

![](attachments/50692141/218759202.png)

This concludes basic installation and configuration of LoRa mini-PCIe cards. For additional settings check: [General Properties](General-Properties_16351619.html)