Once you have installed the lora package on your router and created an account on `The Things Network you can set up a running gateway`

- Login into your account and go to Console and select Gateways

![](attachments/16351627/16351629.png)

- Select **register gateway** and fill in the blank spaces. Gateway EUI can be found in your lora interface

![](attachments/16351627/16351635.png)

- You will have to manually add the Network Servers, or you can upgrade your router to the stable version **6.48.2** and these servers will be added automatically (highly recommended)  
  <https://wiki.mikrotik.com/wiki/Manual:Upgrading_RouterOS>

![](attachments/16351627/67633157.png)

/lora servers

add address=eu1.cloud.thethings.industries down-port=1700 name="TTS Cloud (eu1)" up-port=1700  
add address=nam1.cloud.thethings.industries down-port=1700 name="TTS Cloud (nam1)" up-port=1700  
add address=au1.cloud.thethings.industries down-port=1700 name="TTS Cloud (au1)" up-port=1700

![](attachments/16351627/67272709.png)

- After everything is filled press Register Gateway at the bottom of the page. If you have set everything accordingly to the previous steps you should see that your lora gateway is now connected

![](attachments/16351627/16351639.png)

- At this point everything is set and you have a working lora gateway. You can monitor incoming packets in Traffic section

![](attachments/16351627/16351643.png)

![](attachments/16351627/16351644.png)

\*Later this year, The Things Network will be migrating to a new version of network server, called [The Things Stack](https://console.cloud.thethings.network/).