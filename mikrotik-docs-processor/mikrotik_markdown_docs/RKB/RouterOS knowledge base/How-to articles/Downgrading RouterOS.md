## Problem

Is it possible to install an older version of RouterOS on my device? What versions can be used?

## Solution

Yes, you can downgrade RouterOS, but only until the factory installed version, which you can check with this command:

```
/system/resource/print

			 uptime: 4w4d18h21m5s
            version: 6.49.6 (stable)
         build-time: Apr/07/2022 17:53:31
   factory-software: 6.45.9
```

The factory-software is the oldest version supported by this device.

Before contemplating a downgrade procedure, remember that older versions can contain bugs and security issues.

Follow these steps to downgrade to an older version  

1. Make sure you have  [all npk packages](https://mikrotik.com/download) of the same architecture type as your device. Device architecture can be found in `/system/resource/print`
2. Upload the older version npk files to the device with FTP, WebFig or WinBox.
3. Issue the command line command `/system/package/downgrade`

## Related articles

- Page:

  [Downgrading RouterOS](/docs/spaces/RKB/pages/328316/Downgrading+RouterOS)
- Page:

  [Cannot upgrade SwOS](/docs/spaces/RKB/pages/15303614/Cannot+upgrade+SwOS)
- Page:

  [Upgrade failing to detect a new version](/docs/spaces/RKB/pages/33325062/Upgrade+failing+to+detect+a+new+version)