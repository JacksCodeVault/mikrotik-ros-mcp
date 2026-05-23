IP routes no longer contain the Rules, VRF, and Nexthop tab under the IP Routes menu.

## Step-by-step guide

Rules in v7:

1. First, add table in /routing table menu
2. Then you can add routing rules in /routing rule menu and routes in specific table
3. /ip route add dst-address=x.x.x.x@table gateway=y.y.y.y@main

 VRF in v7:

1. First, add interfaces to a list,
2. Add the list to a vrf.

 Nexthop:

1. Nexthop is available at routing/nexthop/print

## Related articles

[Moving from ROSv6 to v7 with examples](/docs/spaces/ROS/pages/30474256/Moving+from+ROSv6+to+v7+with+examples)

- Page:

  [x86 on USB](/docs/spaces/RKB/pages/130220233/x86+on+USB)
- Page:

  [How to install WinBox](/docs/spaces/RKB/pages/6488069/How+to+install+WinBox)
- Page:

  [IPSEC with Fortinet and Encryption Domain](/docs/spaces/RKB/pages/245792775/IPSEC+with+Fortinet+and+Encryption+Domain)
- Page:

  [Wireguard IPv6](/docs/spaces/RKB/pages/242909215/Wireguard+IPv6)
- Page:

  [Remote access to a LMT Mikrotik router](/docs/spaces/RKB/pages/240156678/Remote+access+to+a+LMT+Mikrotik+router)