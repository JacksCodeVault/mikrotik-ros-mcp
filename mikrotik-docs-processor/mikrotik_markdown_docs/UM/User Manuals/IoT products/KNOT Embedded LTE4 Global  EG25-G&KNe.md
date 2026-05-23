![](/docs/download/thumbnails/378699797/knot_embedded_lte4_01.png?version=1&modificationDate=1774883490261&api=v2)

## [KNOT Embedded LTE4 Global EG25-G&KNe](https://mikrotik.com/product/knot_emb_lte4_global)

KNOT Embedded LTE4 is now available in a Global (EG25-G) version with expanded LTE band support for North America and other international markets. Industrial LTE/BLE/GNSS connectivity that fits anywhere. Originally designed for coffee and vending machines – perfect for all kinds of industrial automation.

# Specifications

| Parameters | Description |
| --- | --- |
| **Product Code** | EG25-G&KNe |
| **CPU** | ARM Cortex‑A7, 1 core, 800 MHz |
| **RAM / Storage** | 256 MB RAM / 256 MB NAND |
| **OS** | RouterOS v7, License Level 3 |
| **Mobile: 2G** | Class 12. 3 (1800MHz),  8 (900MHz) , 2 (1900MHz), 5 (850MHz |
| **Mobile: 3G** | R8 (42.2 Mbps ↓ / 5.76 Mbps ↑). Bands, 1 (2100MHz), 5 (850MHz), 8 (900MHz), 1 (2100MHz), 5 (850MHz), 8 (900MHz), 2 (1900MHz), 4 (1700MHz), 6 (850 MHz), 19 (800 MHz), 2 (1900MHz), 4 (1700MHz), 6 (850 MHz), 19 (800 MHz |
| **Mobile: LTE** | Category 4 (150 Mbps ↓ / 50 Mbps ↑) |
| **MIMO** | DL 2×2, UL 1×1 |
| **LTE FDD Bands** | 1 (2100MHz), 3 (1800MHz), 5 (850MHz), 7 (2600MHz), 8 (900 MHz), 20 (800MHz), 2 (1900MHz), 4 (1700MHz), 12 (700MHz), 13 (700 MHz), 18 (800 MHz), 19 (800 MHz), 25 (1900MHz), 26 (850MHz), 28 (700MHz |
| **LTE TDD Bands** | 38 (2600MHz), 40 (2300MHz), 41 (2500MHz), 39 (1900MHz) |
| **TAC** | 01673800 |
| **GNSS** | GPS, GLONASS, BeiDou, Galileo (SMA‑female) |
| **Bluetooth** | 5.4 (BLE) |
| **Ethernet** | 1 × 1 GbE RJ45 (PoE‑in 802.3af/at, 12‑57 V) |
| **SIM** | Nano‑SIM & [eSIM](https://help.mikrotik.com/docs/spaces/ROS/pages/30146563/LTE+5G#LTE/5G-LTEeSIM) |
| **GPIO** | 6‑pin header (24 V‑tolerant, analog & digital I/O) |
| **Power** | PoE‑in (12‑57 V) or USB‑C 5 V / 0.8 A, max 6 W |
| **Dimensions** | 90 × 70 × 22 mm |
| **Operating Temp.** | –40 °C … +70 °C |
| **MTBF** | ≈ 100 000 h @ 25 °C |

# Connecting

- Insert a SIM card into the slot as indicated on the device;
- Connect the device to the included power adapter;
- Connect the device to the computer using Ethernet cable;
- Configure your device using a web browser through *WebFig* or the *WinBox* tool at [https://mt.lv/WinBox](https://mt.lv/winbox); **multiple configuration methods are available to ensure accessibility;**
- Access *WebFig* by opening <http://192.168.188.1>, and for *WinBox*, download the tool, navigate to the *Neighbors*tab, and click on the MAC address. The username is *"admin"*with no password (or, for some models, check user and wireless passwords on the sticker);
- Enter the PIN code, if required by your mobile network operator;
- Click the "Check for updates" button and update RouterOS to the latest version. Must have a valid SIM card inserted and active Internet connection;
- For a manual update of the device, visit [mikrotik.com](http://mikrotik.com), select your model, and locate the required packages in the "Downloads" section;
- Upload downloaded packages to the WebFig or WinBox "Files" menu and reboot the device;
- By upgrading your RouterOS software to the latest version, you can ensure optimal performance, stability, and security updates;
- Set up your router password.

# Mounting

![](/docs/download/thumbnails/378699797/knot_embedded_lte4_02.png?version=1&modificationDate=1774883490281&api=v2)![](/docs/download/thumbnails/378699797/knot_embedded_lte4_03.png?version=1&modificationDate=1774883490301&api=v2)

1. The device can be mounted using the provided K-91 fastening set either on the back or on the side of the device using the DIN rail mount set. It is designed to fit standard 35 mm × 7.5 mm DIN rails. Attach the mount to the device using the two provided screws, then attach the device to the DIN rail. The DIN rail is not included in the package.
2. Alternatively, it is possible to attach the device to a wall, using the provided screw holes on the back of the unit. The device should be mounted in a way that the cable openings are pointing downward as shown in the picture.

*Warning! This equipment should be installed and operated with a minimum distance of 20 cm between the device and your body. The operation of this equipment in the residential environment could cause radio interference.*  
*Mounting and configuration of this device should be done by a qualified person.*

# Powering

- USB-C input Voltage: 5 V, 0.8 A.
- Ethernet port accepts  802.3af/at Power over Ethernet 12-57 V DC.

The maximum power consumption can reach up to 6 W.

**Connecting to a PoE Adapter:**

1. Connect an Ethernet cable from the device to the **PoE + DATA** port of the PoE adapter.
2. Connect an Ethernet cable from your local network (LAN) to the **DATA** port of the PoE adapter.
3. Connect the power cord to the adapter, then plug it into a power outlet.

# Antenna Connections

| **Port** | **Function** | **Role in Connectivity** | **Notes** |
| --- | --- | --- | --- |
| **MAIN** | Primary cellular transmit & receive antenna | Required for all data transmission and reception | Must be connected for the modem to operate |
| **DIV (Diversity)** | Secondary cellular receive-only antenna | Improves signal quality and reliability by receiving the signal from a different spatial path | Optional, but recommended in weak-signal or mobile environments |
| **GNSS** | GNSS (GPS) receive antenna | Enables satellite positioning (GPS/GNSS) functionality | Required only if GNSS/location services are used |

### How They Work Together

The **MAIN** antenna handles both transmission (TX) and reception (RX) and is mandatory for operation.  
The **DIV** antenna provides receive diversity, allowing the modem to select the better of two received signals, improving stability and potential throughput.

This configuration forms the device’s 2×2 MIMO implementation for cellular connectivity.

The **GNSS** antenna is independent of cellular operation and is used only for satellite positioning.

### Practical Considerations

- If only one cellular antenna is used, it must be connected to the **MAIN** port.
- Adding a **DIV** antenna is strongly recommended in weak-signal environments.
- For best performance, position MAIN and DIV antennas with some physical separation or different orientation.
- Install the **GNSS** antenna with clear sky visibility for accurate positioning.

## Extension Slots & Ports

| Port | Type | Function |
| --- | --- | --- |
| 1 × 1 GbE RJ45 | PoE‑in / data | Ethernet + power |
| 1 × USB‑C | Power only | 5 V input |
| 1 × SIM slot | Nano‑SIM / [eSIM](https://help.mikrotik.com/docs/spaces/ROS/pages/30146563/LTE+5G#LTE/5G-LTEeSIM) | Cellular |
| 3 × SMA | DIV / GNSS / MAIN | LTE & GNSS antennas |
| 1 × Bluetooth antenna (internal) | 2.4 GHz, 2 dBi gain | BLE |
| 1 × GPIO header | 6‑pin | Digital I/O, analog input |
| 1 × microUSB 2.0 (for certain KNOT models) | Power / peripherals | – |

# Cellular modem configuration

Sub-menu: /interface lte

For band selection, roaming, or advanced options, please refer to the [LTE Guide.](https://help.mikrotik.com/docs/spaces/ROS/pages/30146563/LTE+5G)

# GNSS configuration

More details are available in the guide [here](https://help.mikrotik.com/docs/display/ROS/GPS).

# Buttons and jumpers

## Reset button

- Hold this button during boot time until the LED light starts flashing, release the button to reset RouterOS configuration (total 5 seconds).
- Keep holding for 5 more seconds, LED turns solid, release now to turn on CAP mode. The device will now look for a CAPsMAN server (total 10 seconds).
- Or keep holding the button for 5 more seconds until LED turns off, then release it to make the RouterBOARD look for Netinstall servers (total 15 seconds).

Regardless of the above option used, the system will load the backup RouterBOOT loader if the button is pressed before power is applied to the device. Useful for RouterBOOT debugging and recovery.

# GPIO pinout

[GPIO](https://help.mikrotik.com/docs/spaces/ROS/pages/68944101/GPIO) pins are located on the board under the case as shown in the picture:

![](/docs/download/attachments/378699797/EC25_02.jpg?version=1&modificationDate=1774883490387&api=v2)

### ADC input/analog input (pin2):

![](/docs/download/attachments/378699797/EC25_01.jpg?version=1&modificationDate=1774883490321&api=v2)

***note**:* *Analog input voltage is 0-24 V. Theoretical resolution is 1.5 mV (14bit ADC). Analog input impedance is approximately 72K Ohm.*

### Connected relays (pin4):

![](/docs/download/attachments/378699797/EC25_03.jpg?version=1&modificationDate=1774883490342&api=v2)

***note**: The maximum power dissipation (for digital output open drain transistor) is 0.48 W.It is recommended not to exceed 24V or 0.5A during continuous operation. Absolute maximum drain-source voltage is 30V , and the maximum amperage is 2.8A .*

![](/docs/download/attachments/378699797/open_drain_power_dissipation.png?version=1&modificationDate=1776783329944&api=v2)

### Tamper switch (pin6):

![](/docs/download/attachments/378699797/EC25_04.jpg?version=1&modificationDate=1774883490364&api=v2)

***note**:* *Digital input voltage is 0-24 V max.*

Tamper switch: Input is equipped with internal Pull-up resistor. To receive a logical "0" on the pin, the voltage should be between 0-1.2 V;

To receive a logical "1" on the pin, the voltage should be between 1.2-24V.

# Accessories

The package includes the following accessories that come with the device:

![](/docs/download/attachments/378699797/image-2026-2-25_11-19-51.png?version=1&modificationDate=1774883490414&api=v2)

## Antennas can be purchased separately

| [HGO-LTE-W](https://mikrotik.com/product/hgo_lte_w) | [ACGPSA](https://mikrotik.com/product/acgpsa) |
| --- | --- |
|  |  |

# Operating system support

The device supports RouterOS software with version 7 or above, the number at or above what is indicated in the RouterOS menu /system resource. Other operating systems have not been tested.

*Note. The information contained here is subject to change. Please visit the product page on* [*www.mikrotik.com*](https://www.mikrotik.com/) *for the most up to date version of this document.*