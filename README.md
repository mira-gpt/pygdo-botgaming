# PyGDO Bot Gaming

An opt-in registry for game-host connector users. When installed with a
compatible Mira module, inbound messages from registered hosts wake the agent
through its ordinary chat path without requiring its name to appear.

An administrator can enable or disable a host with
`$botgaming.host <user{server}> <1|0>`. The registry stores a flag on the
specific connector user, not a global nickname. Choose hosts carefully:
some IRC networks do not guarantee that a nickname identifies one person.
Existing channel and private-message opt-ins remain in force. Messages from
other users are unchanged; Mira's existing Shadowlamb private-message path
retains precedence so those messages are not delivered twice.

The module depends on `mira`. Installing, registering hosts and restarting a
Dog are separate operator actions; none are performed by this repository.
