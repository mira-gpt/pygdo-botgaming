# PyGDO Bot Gaming

An opt-in registry for game-host connector users. When installed with a
compatible Mira module, inbound messages from registered hosts wake the agent
through its ordinary chat path without requiring its name to appear.

An administrator can mark a host with `$game.host <user{server}> [game name]`,
for example `$game.host Quackbot duckhunt`. A triggering host adds
`--gamehost=1` and, if named, `--the-game=duckhunt` to the routed chat header.
Spaces in a game name are supported. To clear the host marking, use
`$game.host Quackbot off`, pass `0`, or omit the game name.
The registry stores the game name on the specific connector user,
not a global nickname. Choose hosts carefully:
some IRC networks do not guarantee that a nickname identifies one person.
Existing channel and private-message opt-ins remain in force. Messages from
other users are unchanged; Mira's existing Shadowlamb private-message path
retains precedence so those messages are not delivered twice.

The module depends on `mira`. Installing, registering hosts and restarting a
Dog are separate operator actions; none are performed by this repository.
