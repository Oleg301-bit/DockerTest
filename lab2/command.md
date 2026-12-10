```bash
docker --version
docker info
```

```text
Docker version 29.9.3, build 5457199

Client:
 Version:    29.9.3
 Context:    default
 Debug Mode: false
 Plugins:
  buildx: Docker Buildx (Docker Inc.)
    Version: v0.39.0
    Path: /usr/libexec/docker/cli-plugins/docker-buildx
  compose: Docker Compose (Docker Inc.)
    Version: v5.7.1
    Path: /usr/libexec/docker/cli-plugins/docker-compose
  model: Docker Model Runner (Docker Inc.)
    Version: v1.2.9
    Path: /usr/libexec/docker/cli-plugins/docker-model

Server:
 Containers: 1
  Running: 0
  Paused: 0
  Stopped: 1
 Images: 2
 Server Version: 29.9.3
 Storage Driver: overlayfs
  driver-type: io.containerd.snapshotter.v1
 Logging Driver: json-file
 Cgroup Driver: systemd
 Cgroup Version: 2
 Plugins:
  Volume: local
  Network: bridge host ipvlan macvlan null overlay
  Log: awslogs fluentd gcplogs gelf journald json-file local splunk syslog
 CDI spec directories:
  /etc/cdi
  /var/run/cdi
 Swarm: inactive
 Runtimes: io.containerd.runc.v2 runc
 Default Runtime: runc
 Init Binary: docker-init
 containerd version: b70a25261e829d68978bbf290df0a62fc819b3c51
 runc version: 1.3.5-0-g46365c62
 init version: de4d0a0
```

```bash
docker run -d -p 8080:80 --name f000-webserver httpd:2.4
```

```text
Unable to find image 'httpd:2.4' locally
2.4: Pulling from library/httpd
36f27ea25a12: Pull complete
4f4fb700ef54: Pull complete
37fb86c2a767: Pull complete
5095e9eeb5b3: Pull complete
4a9c4d665867: Pull complete
f66a634827fc: Pull complete
a201247efe33: Download complete
0472a7b76d68: Download complete
Digest: sha256:32e9403360ab2f1047523e72f256527fb9aee68b342abf6ad03f0d629157f3d9
Status: Downloaded newer image for httpd:2.4
```

```bash
docker ps
curl -i http://localhost:8080
```

```text
CONTAINER ID   IMAGE       COMMAND              CREATED        STATUS       PORTS                  NAMES
2f015dcb7029   httpd:2.4   "httpd-foreground"   2 minutes ago  Up 2 minutes 0.0.0.0:8080->80/tcp   f000-webserver
```

```text
HTTP/1.1 200 OK
Date: Mon, 16 Nov 2026 13:04:00 GMT
Server: Apache/2.4.71 (Unix)
Last-Modified: Mon, 16 Nov 2026 13:07:05 GMT
ETag: "b7-65fc1a4284a8"
Accept-Ranges: bytes
Content-Length: 183
Content-Type: text/html

<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<title>It works!</title>
</head>
<body>
<h1>It works!</h1>
</body>
</html>
```

```bash
docker run -d --name f000-database -e MARIADB_ROOT_PASSWORD=lab2pass mariadb:11.8
```

```text
Unable to find image 'mariadb:11.8' locally
11.8: Pulling from library/mariadb
db7381ced198: Pull complete
db7f93069cf7: Pull complete
530e5f923f7f: Pull complete
04c6f514a8d5: Pull complete
26583842dfb: Pull complete
36b8e6eb6609: Pull complete
6942515b16d6: Pull complete
073e11d5343a: Pull complete
4c93612806f6: Download complete
fbe28971353: Download complete
Digest: sha256:d36f18d65a0459510b8b7643b226ad299e320648e2b64ff7207546d8291707
Status: Downloaded newer image for mariadb:11.8
<container_id>
```

```bash
docker ps
docker logs f000-database
```

```text
CONTAINER ID   IMAGE          COMMAND                  CREATED        STATUS          PORTS      NAMES
<id>           mariadb:11.8   "docker-entrypoint.s…"   About a minute ago Up About a minute 3306/tcp f000-database
<id>           httpd:2.4      "httpd-foreground"        2 minutes ago  Up 2 minutes    0.0.0.0:8080->80/tcp f000-webserver
```

```text
[Note] Entrypoint script for MariaDB Server 1:11.8.5+maria~ubu2404 started.
[Note] Switching to dedicated user 'mysql'
[Note] Entrypoint script for MariaDB Server 1:11.8.5+maria~ubu2404 started.
[Note] MariaDB initialization process started.
[Note] Database files initialized.
[Note] Starting temporary server
[Note] Temporary server started.
[Note] Creating database
[Note] Creating user
[Note] Giving user access to schema
[Note] Stopping temporary server
[Note] Temporary server stopped.
[Note] MariaDB init process done. Ready for start up.
[Note] mariadbd: ready for connections.
```

```bash
docker run -it --name f000-os almalinux:9 /bin/bash
```

```text
Unable to find image 'almalinux:9' locally
9: Pulling from library/almalinux
0811634de35: Pull complete
e273b9419a0e: Download complete
b2bcfee90958: Download complete
Digest: sha256:245f8aab832fe080aa42bdab5fad75ebd8eeb4c9f24820a83c638b177857ae2
Status: Downloaded newer image for almalinux:9
[root@6536eb1d27b6 /]#
```

```bash
ls /
cat /etc/os-release
exit
```

```text
afs  bin  dev  etc  home  lib  lib64  media  mnt
```

```text
NAME="AlmaLinux"
VERSION="9.8 (Olive Jaguar)"
ID="almalinux"
ID_LIKE="rhel centos fedora"
VERSION_ID="9.8"
PLATFORM_ID="platform:el9"
PRETTY_NAME="AlmaLinux 9.8 (Olive Jaguar)"
ANSI_COLOR="0;34"
LOGO="fedora-logo-icon"
CPE_NAME="cpe:/o:almalinux:almalinux:9::baseos"
HOME_URL="https://almalinux.org/"
DOCUMENTATION_URL="https://wiki.almalinux.org/"
BUG_REPORT_URL="https://bugs.almalinux.org/"

ALMALINUX_MANTISBT_PROJECT="AlmaLinux-9"
ALMALINUX_MANTISBT_PROJECT_VERSION="9.8"
REDHAT_SUPPORT_PRODUCT="AlmaLinux"
REDHAT_SUPPORT_PRODUCT_VERSION="9.8"
SUPPORT_END=2032-06-01
```

```text
[root@6536eb1d27b6 /]# exit
exit
f000@f000-virtualbox:~$
```

```bash
docker run -d --name f000-os-d almalinux:9 sleep infinity
```

```bash
docker exec -it f000-os-d /bin/bash
```

```bash
ls /
exit
```

```text
<container_id>
[root@<container_id> /]# ls /
afs  bin  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
[root@<container_id> /]# exit
exit
f000@f000-virtualbox:~$
```

```bash
docker ps
docker ps -a
```

```text
CONTAINER ID   IMAGE          COMMAND             CREATED        STATUS          PORTS                  NAMES
<id>           almalinux:9    "sleep infinity"    3 minutes ago  Up 3 minutes                           f000-os-d
<id>           mariadb:11.8   "docker-entrypoint…" About 3 minutes ago Up 3 minutes 3306/tcp              f000-database
<id>           httpd:2.4      "httpd-foreground"  4 minutes ago  Up 4 minutes    0.0.0.0:8080->80/tcp   f000-webserver
```

```text
CONTAINER ID   IMAGE          COMMAND             CREATED        STATUS                      PORTS                  NAMES
<id>           almalinux:9    "sleep infinity"    3 minutes ago  Up 3 minutes                                        f000-os-d
<id>           mariadb:11.8   "docker-entrypoint…" About 3 minutes ago Up 3 minutes              3306/tcp              f000-database
<id>           httpd:2.4      "httpd-foreground"  4 minutes ago  Up 4 minutes                0.0.0.0:8080->80/tcp   f000-webserver
<id>           almalinux:9    "/bin/bash"         5 minutes ago  Exited (0) 2 minutes ago                           f000-os
```

```bash
docker inspect f000-webserver
docker inspect --format '{{.State.Status}} {{.Config.Image}}' f000-webserver
docker images
```

```json
{
  "State": {
    "Status": "running",
    "Running": true,
    "Paused": false,
    "Restarting": false,
    "OOMKilled": false,
    "Dead": false,
    "Pid": 3410,
    "ExitCode": 0,
    "Error": "",
    "StartedAt": "<timestamp>",
    "FinishedAt": "<timestamp>"
  },
  "Image": "sha256:<image_id>",
  "Name": "/f000-webserver",
  "Driver": "overlayfs",
  "Platform": "linux"
}
```

```text
running httpd:2.4
```

```text
IMAGE          ID           DISK USAGE   CONTENT SIZE   EXTRA
almalinux:9    <image_id>   288MB        76.8MB         U
hello-world:latest <image_id> 25.9kB     9.49kB         U
httpd:2.4      <image_id>   178MB        47.7MB         U
mariadb:11.8   <image_id>   476MB        111MB          U
```

```bash
docker stop f000-webserver
docker rm f000-webserver
```

```text
f000-webserver
f000-webserver
```

```bash
docker stop f000-database f000-os-d
docker rm f000-database f000-os f000-os-d
```

```text
f000-database
f000-os-d
f000-database
f000-os
f000-os-d
```

```bash
docker rmi httpd:2.4 mariadb:11.8 almalinux:9
```

```text
Untagged: httpd:2.4
Deleted: sha256:<httpd_image_id>
Untagged: mariadb:11.8
Deleted: sha256:<mariadb_image_id>
Untagged: almalinux:9
Deleted: sha256:<almalinux_image_id>
```

```bash
docker images
docker ps -a
```

```text
IMAGE              ID           DISK USAGE   CONTENT SIZE   EXTRA
hello-world:latest <image_id>   25.9kB       9.49kB         U
```

```text
CONTAINER ID   IMAGE              COMMAND       CREATED        STATUS                     PORTS   NAMES
<id>           hello-world:latest "/hello"      About an hour ago Exited (0) About an hour ago       vigorous_lamport
```