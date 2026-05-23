- [Selecting a region](#TheThingsStack-Selectingaregion)
- [Registering gateway](#TheThingsStack-Registeringgateway)
- [UDP protocol gateway registration](#TheThingsStack-UDPprotocolgatewayregistration)
  - [UDP scenario RouterOS settings](#TheThingsStack-UDPscenarioRouterOSsettings)
- [LNS and CUPS protocol gateway registration](#TheThingsStack-LNSandCUPSprotocolgatewayregistration)
  - [LNS scenario RouterOS settings](#TheThingsStack-LNSscenarioRouterOSsettings)
  - [CUPS scenario RouterOS settings](#TheThingsStack-CUPSscenarioRouterOSsettings)
- [Verification](#TheThingsStack-Verification)

# Selecting a region

[The Things Stack](https://console.cloud.thethings.network/) is a new version of The Things network.

![](attachments/67633276/67633279.png)

Choose your region and login with The Things network account or other credentials.

# Registering gateway

Once logged in, navigate to "Go to gateways":

![](attachments/67633276/218759204.png)

Register a gateway by clicking on the "**+ Register gateway**" button:

![](attachments/67633276/218759205.png)

# UDP protocol gateway registration

Fill in the blank spaces. Input **Gateway EUI**. Make sure to select a correct frequency plan. Do not enable "**Require authenticated connection**" option (it is used for LNS and CUPS)!

![](attachments/67633276/232816865.png)

In RouterOS, **Gateway EUI** value can be found under "**IoT>LoRa>Devices>Gateway ID**"):

![](attachments/67633276/232816867.png)

For additional information check their [documentation](https://www.thethingsindustries.com/docs/getting-started/) [page](https://www.thethingsindustries.com/docs/getting-started/).

## UDP scenario RouterOS settings

Double-check that the correct TTN server is selected by the LoRa device (in RouterOS) and that the server setting uses "UDP" protocol:

![](attachments/67633276/232816868.png)

# LNS and CUPS protocol gateway registration

Fill in the blank spaces. Input **Gateway EUI**. Make sure to select a correct frequency plan. Enable "**Require authenticated connection**" and the follow-up (for LNS) "**Generate API key for LNS**" and (for CUPS) "**Generate API key for CUPS**" options:

![](attachments/67633276/232816869.png)

In RouterOS, **Gateway EUI** value can be found under "**IoT>LoRa>Devices>Gateway ID**":

![](attachments/67633276/232816867.png)

After clicking on "**Register gateway**" button, you should be prompted to download the keys. Download them.

To view LNS and CUPS keys, inspect download files. LNS key should also be visible under the"**LoRa Basics Station LNS authentication Key**" field:

![](attachments/67633276/232816870.png)

For additional information check their [documentation](https://www.thethingsindustries.com/docs/getting-started/) [page](https://www.thethingsindustries.com/docs/getting-started/).

## LNS scenario RouterOS settings

Make sure that the correct TTN server is selected, that the correct port is configured (TTN expects LNS over 8887), that LNS protocol is chosen, that the LNS key (from the "**LoRa Basics Station LNS authentication Key**" field) is input and that "**SSL**" checkbox is enabled:

![](attachments/67633276/232816871.png)

The last step is to download and import [Root Certificates](https://www.thethingsindustries.com/docs/reference/root-certificates/). The page has links to the required file.

After the certificate file was downloaded, drag and drop it into the RouterOS file menu and import the certificate list:

![](attachments/67633276/218759222.png)

This should make the certificate list trusted:

![](attachments/67633276/218759223.png)

## CUPS scenario RouterOS settings

Make sure that the correct TTN server is selected, that the correct port is configured (TTN expects CUPS over 443), that CUPS protocol is chosen, that the CUPS key is input (obtained from the download cups.key file during gateway registration step) and that "**SSL**" checkbox is enabled:

![](attachments/67633276/232816872.png)

The last step is to download and import [Root Certificates](https://www.thethingsindustries.com/docs/reference/root-certificates/). The page has links to the required file.

After the certificate file was downloaded, drag and drop it into the RouterOS file menu and import the certificate list:

![](attachments/67633276/218759222.png)

This should make the certificate list trusted:

![](attachments/67633276/218759223.png)

# Verification

If everything is configured in correctly, right after you enable the LoRa interface in RouterOS ("**IoT>LoRa>Devices>Enable**"):

![](attachments/67633276/232816873.png)

You should see the gateway connection "Live data" update:

![](attachments/67633276/232816874.png)