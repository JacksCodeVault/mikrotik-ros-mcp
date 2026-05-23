To allow remote access to a MikroTik router, you can follow these steps:

- **Access MikroTik Router:** Connect to your MikroTik router using Winbox, SSH, or the web interface.
- If a remote IP address is known an IP address List can be created. You can also skip this part, but its not recommended.
- **Create an Address List:** In the "IP" menu, go to "Firewall" and then "Address Lists." Click on the "+" button to add a new address list.

![](/docs/download/attachments/240156678/Screenshot%20from%202024-03-12%2012-38-16.png?version=1&modificationDate=1710239991488&api=v2)

- **Name:** Provide a name for your address list (e.g., "RemoteAccessList").
- **Address:** Add the IP addresses you want to allow remote access for. You can enter a single IP address, a range, or a subnet.
- **Press ok.**

![](/docs/download/attachments/240156678/image-2024-3-12_12-41-46.png?version=1&modificationDate=1710240106448&api=v2)

- **Create Firewall Rule:** In the "IP" menu, go to "Firewall" and then "Filter Rules." Click on the "+" button to Add a new rule:

![](/docs/download/attachments/240156678/Screenshot%20from%202024-03-12%2013-40-55.png?version=1&modificationDate=1710243771588&api=v2)

- **Rule:** Allow Remote Access for the Address List

![](/docs/download/attachments/240156678/image-2024-3-12_12-46-59.png?version=1&modificationDate=1710240419089&api=v2)

- **Chain:** input
- **Protocol:** tcp
- **Dst. Port:** The port you want to use for remote access (e.g., 22 for SSH, 8291 for Winbox, 80 for WebFig, 443 for HTTPS)
- **In. Interface:** ether1 (or the interface connected to your external network)
- **Src. Address List:** Choose the address list you created in step 2 or leave it empty - not recommended.
- Click "**Action**" tab and choose **Action**, accept:

![](/docs/download/attachments/240156678/Screenshot%20from%202024-03-12%2012-54-53.png?version=1&modificationDate=1710240956888&api=v2)

- **Press ok.**
- **Firewall rule will be created on bottom of the list, use drag n drop and p****lace new rule on top of the list, ip firewall checks connections accordingly starting from 0 rule, if your default: drop all not coming from LAN- rule will be in front of access rule, it will not work.**

![](/docs/download/attachments/240156678/Screenshot%20from%202024-03-12%2013-22-00.png?version=1&modificationDate=1710242690993&api=v2)

- To enhance security, you might want to consider restricting access further:
  - Change the default username and password.
  - Consider changing the default port for services like SSH, Winbox.
  - If possible, restrict access to specific source IP addresses.  
    **For more information check RouterOS manual.**
- **Testing:** Test the remote access by connecting from a device with one of the specified IP addresses.

Remember to adapt the settings based on your specific requirements and security policies. Always follow best practices to secure remote access to your network devices. Additionally, consider using VPNs for secure remote access.

## Related articles

[Building Advanced Firewall](/docs/spaces/ROS/pages/328513/Building+Advanced+Firewall)

- Page:

  [Remote access to a LMT Mikrotik router](/docs/spaces/RKB/pages/240156678/Remote+access+to+a+LMT+Mikrotik+router)
- Page:

  [How to block specific IP address?](/docs/spaces/RKB/pages/6488065/How+to+block+specific+IP+address)