## - [Summary](#MikrotikConnectivity-Summary) - [Activation example](#MikrotikConnectivity-Activationexample) - [Video Tutorial: How to activate MikroTik Connectivity](#MikrotikConnectivity-VideoTutorial:HowtoactivateMikroTikConnectivity) - [FAQ](#MikrotikConnectivity-FAQ)

## Summary

MikroTik Connectivity is our new built-in eSIM solution that ensures your devices stay connected anywhere, without the need for physical SIM swaps or external activation steps. For additional info visit <https://mikrotik.com/connectivity>

## Activation example

1) Sign in to your MikroTik account, select "My devices".

![](attachments/367919305/367919311.png)

2) Enter your device’s Serial Number – the system will detect. Chose the region and then press "Add to list".

![](attachments/367919305/367919312.png)

3) Choose a data plan and payment method that suits your needs. Then add it to the cart.

![](attachments/367919305/367919313.png)

4) Proceed with payment in the cart.

![](attachments/367919305/367919314.png)

5) Once payment is done go back to "My devices" and you will see that the subscription is now Active.

![](attachments/367919305/367919315.png)

MikroTik eSIM profiles are preloaded, so there’s no need for an internet connection during activation. The activation itself usually takes a few minutes, but in some cases it can take even a few hours.

6) In RouterOS check that your device is set to use "esim" and the correct profile is active.  
  
CLI:

```
[admin@EG25-G&KNe] > interface/lte/settings/print 
                 mode: auto    
         esim-channel: auto    
        firmware-path: firmware
  link-recovery-timer: 120     
             sim-slot: sim      
[admin@EG25-G&KNe] > interface/lte/settings/set sim-slot=esim      
[admin@EG25-G&KNe] > interface/lte/esim/print
Flags: A - ACTIVE
Columns: INTERFACE, NAME, SPN, ICCID
#   INTERFACE  NAME       SPN                      ICCID
0 A lte1       Profile 1  MikroTik  89358152000001049461
1   lte1       Profile 4  MikroTik  89358152000001349465
```

In WinBox:

 Go to Interfaces > LTE > Modem to select the esim SIM slot:

![](attachments/367919305/367919331.png)

Go to Interfaces > LTE > eSIM to check which is the active esim profile:

![](attachments/367919305/367919332.png)

If you need to change the Active profile, right click on the profile and select "Activate":

![](attachments/367919305/367919333.png)

### Video Tutorial: How to activate MikroTik Connectivity

## FAQ

Is the IP address assigned to my device a public IP address?

No, the IP address is private. You can configure BTH to get access to your device remotely: [Back To Home](Back-To-Home_197984280.html)

Is IPv6 also supported?

Only IPv4 is supported.

What Access Point Name (APN) should I configure?

You can use the "use-network-apn=yes" option, or set the APN manually to "[mikrotik.net](http://mikrotik.net "http://mikrotik.net/")"

Why is the latency higher when using MikroTik Connectivity compared to using my local operator’s SIM?

MikroTik Connectivity works as a roaming service. It routes data through a set pool of PDN gateways that can be located in another country. The extra distance and additional network hop increase round‑trip time, so the latency appears higher than when you use local operators service.

Why is the download/upload speed lower when using MikroTik Connectivity compared to using my local operator’s SIM?

MikroTik Connectivity works as a roaming service. t routes data through a set pool of PDN gateways that can be located in another country. The extra distance and additional network hop increase round‑trip time so the latency increases. Because of this higher latency, TCP performance is directly affected. TCP relies on acknowledgements to increase its congestion window and scale throughput. When the round-trip time becomes longer, acknowledgements take more time to return, the congestion window grows more slowly, and the achievable throughput decreases.