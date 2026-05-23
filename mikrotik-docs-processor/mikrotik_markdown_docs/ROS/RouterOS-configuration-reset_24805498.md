# Quickstart

To reset RouterOS to factory defaults (this means losing configuration, but also resetting the password), do the following:

1. Turn off the device by unplugging it
2. Hold the reset button
3. While holding it, plug in the device power cable
4. Watch the LED lights of the device, one of the LEDs (usually the User / USR light) will start blinking
5. When this LED blinks, release the button to complete the reset

# Reset From RouterOS

If you still have access to your router and want to recover its default configuration, then you can:

- Run the command **"/system reset-configuration"** from a command-line interface;

- Do it from the **System -> Reset Configuration** menu in the graphical user interface;

# Using the Reset Button

MikroTik routers are fitted with a reset button which has several functions:

- **Loading the backup RouterBOOT loader**  
  Hold this button before applying power, and release it after three seconds since powering, to load the backup boot loader. This might be necessary if the device is not operating because of a failed RouterBOOT upgrade. When you have started the device with the backup loader, you can either set RouterOS to *force backup loader* in the RouterBOARD settings or have a chance to reinstall the failed RouterBOOT from a ".fwf" file (total of **3 seconds**)

- **Resetting the RouterOS configuration**  
  Hold this button until the LED light starts flashing, and release the button to reset RouterOS configuration to default.

- **Enabling CAPs mode**  
  To connect this device to a wireless network managed by CAPsMAN, keep holding the button for 5 more seconds, LED turns solid, release now to turn on CAPs mode. It is also possible to enable CAPs mode via the command line, to do so run the command **"/system reset-configuration caps-mode=yes"**;

- **Starting the RouterBOARD in Netinstall mode**  
  Or keep holding the button for 5 more seconds until the LED turns off, then release it to make the RouterBOARD look for Netinstall servers. You can also simply keep the button pressed until the device shows up in the Netinstall program on Windows.

You can also do the previous three functions without loading the backup loader, simply push the button immediately after you apply power. You might need the assistance of another person to push the button and also plug in the power supply at the same time!

# How to reset configuration

1) Unplug the device from power;

2) Press and hold the button right after applying power;

*Note: hold the button until the LED will start flashing;*

3) Release the button to clear the configuration;

If you wait until the LED stops flashing, and only then release the button - this will instead launch Netinstall mode, to reinstall RouterOS.

![](attachments/24805498/24805501.png)

# Jumper hole reset

Older RouterBOARD models are also fitted with a reset jumper hole. Some devices might need an opening of the enclosure, RB750/RB951/RB751 have the jumper hole under one of the rubber feet of the enclosure.

Close the jumper with a metal screwdriver, and boot the board until the configuration is cleared:  
![](attachments/24805498/24805502.jpg)![](attachments/24805498/24805503.jpg)

## Jumper reset for older models

The **below** image shows the location of the Reset Jumper on older RouterBOARDs like RB133C:

![](attachments/24805498/24805504.jpg)

Don't forget to remove the jumper after the configuration has been reset, or it will be reset every time you reboot!

## WPS

Some devices have WPS button, or reset button with WPS functionality to reach and control access for Wireless networks without logging into the device, so that client can connect without password. Specific models use WPS sync function to connect with each other. Detailed information on WPS and reset button functionality for each model are described in [User Manuals](https://help.mikrotik.com/docs/spaces/UM/pages/8978698/User+Manuals)