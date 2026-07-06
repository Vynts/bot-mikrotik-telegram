# Netwatch Code Snippet

# Restart Router
```
:delay 15s;
:local routerName "Nama-Router-Anda"
:local serverUrl "http://IP-SERVER-ANDA:5000/router"
/tool fetch url="($serverUrl\?name=$routerName&event=restart)" keep-result=no
```

# Tab Up/Online
```
:local routerName "Nama-Router-Anda"
:local serverUrl "http://IP-SERVER-ANDA:5000/router"
/tool fetch url="($serverUrl\?name=$routerName&event=up)" keep-result=no
```

# Tab Down/Offline 
```
:local routerName "Nama-Router-Anda"
:local serverUrl "http://IP-SERVER-ANDA:5000/router"
/tool fetch url="($serverUrl\?name=$routerName&event=down)" keep-result=no
```

