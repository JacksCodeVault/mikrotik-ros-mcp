- [AWS - Registering the gateway](#AWSLoRaWANconfiguration-AWS-Registeringthegateway)
  - [Step 1 - add gateway](#AWSLoRaWANconfiguration-Step1-addgateway)
  - [Step 2 - configure your gateway](#AWSLoRaWANconfiguration-Step2-configureyourgateway)
- [RouterOS - Connecting the gateway](#AWSLoRaWANconfiguration-RouterOS-Connectingthegateway)
  - [Uploading and importing certificates](#AWSLoRaWANconfiguration-Uploadingandimportingcertificates)
  - [Server configuration](#AWSLoRaWANconfiguration-Serverconfiguration)
    - [LNS scenario](#AWSLoRaWANconfiguration-LNSscenario)
    - [CUPS scenario](#AWSLoRaWANconfiguration-CUPSscenario)
  - [Connection verification](#AWSLoRaWANconfiguration-Connectionverification)

This scenario will work starting with RouterOS version **7.14beta8**.

Before we proceed with the settings, you need to create an account in the AWS system. You can find more information on how to do that following this [link](https://aws.amazon.com/premiumsupport/knowledge-center/create-and-activate-aws-account/).

After you are logged-in, go to **Services>IoT Core** section on the portal.

# AWS - Registering the gateway

The first step is to register the LoRaWAN gateway.

Navigate to the [Gateways](https://eu-central-1.console.aws.amazon.com/iot/home?region=eu-central-1#/wireless/gateways) section (under [LPWAN devices](https://eu-central-1.console.aws.amazon.com/iot/home?region=eu-central-1#/wireless/landing)).

![](attachments/232816782/232816786.png)

Click on the "**Add gateway**" button.

## Step 1 - add gateway

- Input the gateway's EUI;
- Select device's frequency band;
- Configure optional fields if required;

![](attachments/232816782/232816852.png)

Finish the step by clicking on the "**Add gateway**" once again.

In RouterOS settings, gateway's EUI and frequency plan can be checked under **IoT>LoRa>Devices** tab:

![](attachments/232816782/232816851.png)

## Step 2 - configure your gateway

- Generate a gateway certificate ("**Create certificate**" button), and download the certificate file and private key files ("**Download certificate files**" button);
- Copy CUPS and LNS endpoints and download server trust certificates ("**Download server trust certificates**" button);
- Add suggested gateway permissions;

![](attachments/232816782/232816792.png)

Finish the step by clicking on "**Submit**".

You will be redirected to the page where your newly created gateway should appear.

# RouterOS - Connecting the gateway

## Uploading and importing certificates

Before we proceed with the setup, you need to download [Amazon Root CA](https://www.amazontrust.com/repository/) and upload it, together with the gateway certificate file and its key, into the RouerOS file list menu:

![](attachments/232816782/232816805.png)

After the files were uploaded, import the certificates, one by one (under **System>Certificates**):

![](attachments/232816782/232816806.png)

Make sure to upload the gateway certificate first and then its key (so that the gateway certificate has both K-key and T-trusted flags present). In the end, you should have all 3 file imported, like so:

![](attachments/232816782/232816807.png)

## Server configuration

### LNS scenario

Navigate to the **IoT>LoRa>Servers** tab and add a new server:

![](attachments/232816782/232816808.png)

- Name the server;
- Input LNS endpoint address (without "`wss://`" and "`:443`");
- Select LNS protocol;
- Change port to "443";
- Enable SSL checkbox;
- Select gateway certificate.

Make sure to apply newly configured server under **IoT>LoRa>Devices** tab:

![](attachments/232816782/232816850.png)

And then, **enable** the LoRa interface.

### CUPS scenario

Navigate to the **IoT>LoRa>Servers** tab and add a new server:

![](attachments/232816782/232816845.png)

- Name the server;
- Input CUPS endpoint address (without "`https://`" and "`:443`");
- Select CUPS protocol;
- Change port to "443";
- Enable SSL checkbox;
- Select gateway certificate.

Make sure to apply newly configured server under **IoT>LoRa>Devices** tab:

![](attachments/232816782/232816849.png)

And then, **enable** the LoRa interface.

## Connection verification

If everything is configured correctly, you should see "connected" status on the AWS portal:

![](attachments/232816782/232816847.png)