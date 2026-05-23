## Problem

No internet connection, not desired APN is used or the LTE interface receives an incorrect IP address.

## Solution

By default MBIM modems use the networks provided APN ignoring the manually set one. With some SIM cards the modem can receive an unexpected APN from the network. To resolve this add use-network-apn=no to the APN profile.

CLI commands to accomplish this (replace "internet" with your APN):

```
/interface lte apn add apn=internet use-network-apn=no  
/interface lte set lte1 apn-profiles=internet
```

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