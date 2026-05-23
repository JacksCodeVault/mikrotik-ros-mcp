## Problem

LtAP log messages indicate, that the SIM card is not inserted:

```
00:05:35 lte,async lte1: sent AT+CPIN? 
00:05:35 lte,async lte1: rcvd +CME ERROR: SIM not inserted
```

## Solution

The modem does not see any SIM cards inserted:  
+CME ERROR: SIM not inserted

Please check if you are using the correct SIM slot. For the modem inserted in the bottom mini-pcie slot (this is the slot where modem that comes pre-installed in an LtAP lte kit is located) you need to use either sim slot 2 or sim slot 3. And the used sim slot needs to be selected in RouterOS.

CLI command to select the sim slot:  
/system routerboard modem set sim-slot=2

## Related articles

- Page:

  [Downgrading RouterOS](/docs/spaces/RKB/pages/328316/Downgrading+RouterOS)
- Page:

  [Cannot upgrade SwOS](/docs/spaces/RKB/pages/15303614/Cannot+upgrade+SwOS)
- Page:

  [Default password](/docs/spaces/RKB/pages/285147143/Default+password)
- Page:

  [Try Before RMA](/docs/spaces/RKB/pages/57475128/Try+Before+RMA)
- Page:

  [Upgrade failing to detect a new version](/docs/spaces/RKB/pages/33325062/Upgrade+failing+to+detect+a+new+version)