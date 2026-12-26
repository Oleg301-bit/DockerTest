f000@f000:~$ docker version
Client: Docker Engine - Community
 Version:           29.10.1
 API version:       1.57
 Go version:        go1.27.4
 Git commit:        c48360f
 Built:             Tue Nov 24 19:44:17 2026
 OS/Arch:           linux/amd64
 Context:           default

Server: Docker Engine - Community
 Engine:
  Version:          29.10.1
  API version:      1.57 (minimum version 1.40)
  Go version:       go1.27.4
  Git commit:       54cd494
  Built:            Tue Nov 24 19:44:40 2026
  OS/Arch:          linux/amd64
  Experimental:     false
 containerd:
  Version:          v2.4.2
  GitCommit:        b7a25261e029d68978bbf290df0a62fc819b3c51
 runc:
  Version:          1.5.3
  GitCommit:        v1.5.3-0-g46365c62
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0

f000@f000:~$ docker compose version
Docker Compose version v5.8.1

f000@f000:~$ ss -ltn '( sport = :80 or sport = :443 )'
State   Recv-Q  Send-Q   Local Address:Port   Peer Address:Port   Process
LISTEN  0       511                  *:80                *:*

f000@f000:~$ sudo ss -ltnp '( sport = :80 or sport = :443 )'
[sudo] пароль до f000:
State   Recv-Q  Send-Q   Local Address:Port   Peer Address:Port   Process
LISTEN  0       511                  *:80                *:*      users:(("apache2",pid=1430,fd=4),("apache2",pid=1428,fd=4),("apache2",pid=1410,fd=4))

f000@f000:~$ sudo systemctl stop apache2

f000@f000:~$ ss -ltn '( sport = :80 or sport = :443 )'
State   Recv-Q  Send-Q   Local Address:Port   Peer Address:Port   Process

f000@f000:~/general/DockerTest$ git clone --depth 1 https://github.com/lisnayk/znu-lab-starters.git /tmp/znu-lab-starters
Клонування в "/tmp/znu-lab-starters"..
remote: Enumerating objects: 165, done.
remote: Counting objects: 100% (165/165), done.
remote: Compressing objects: 100% (120/120), done.
remote: Total 165 (delta 27), reused 146 (delta 19), pack-reused 0 (from 0)
Отримання об'єктів: 100% (165/165), 10.22 МіБ | 3.92 МіБ/с, готово.
Розв'язання дельт: 100% (27/27), готово.

f000@f000:~/general/DockerTest$ cp -R /tmp/znu-lab-starters/conteinerization/labs/06-compose/starter lab6

f000@f000:~/general/DockerTest$ cd lab6

f000@f000:~/general/DockerTest/lab6$ ls
frontend  nginx  php_app  python_app  README.md  screenshot.png

f000@f000:~/general/DockerTest/lab6$ docker build -t lab6-python-check ./python_app
[+] Building 64.0s (11/11) FINISHED                                                                    docker:default
 => [internal] load build definition from Dockerfile                                                             0.8s
 => => transferring dockerfile: 235B                                                                             0.3s
 => [internal] load metadata for docker.io/library/python:3.13-slim                                              5.7s
 => [auth] library/python:pull token for registry-1.docker.io                                                    0.0s
 => [internal] load .dockerignore                                                                                0.2s
 => => transferring context: 2B                                                                                  0.0s
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7  26.5s
 => [internal] load build context                                                                                0.7s
 => => transferring context: 1.19kB                                                                              0.1s
 => [2/5] WORKDIR /app                                                                                           0.9s
 => [3/5] COPY requirements.txt .                                                                                0.5s
 => [4/5] RUN pip install --no-cache-dir -r requirements.txt                                                    18.7s
 => [5/5] COPY . .                                                                                               0.5s
 => exporting to image                                                                                           8.1s
 => => naming to docker.io/library/lab6-python-check:latest                                                      0.0s
 => => unpacking to docker.io/library/lab6-python-check:latest                                                   2.4s

f000@f000:~/general/DockerTest/lab6$ docker run -d --rm --name lab6-python-check -p 127.0.0.1:5050:5000 lab6-python-check
b4c9aa7f0aec4e6ef95ece954229bc37cc0bfca72fb1ca081dbfd4c21315eb4

f000@f000:~/general/DockerTest/lab6$ curl http://127.0.0.1:5050/articles
[{"description":"This is a short description of the first article.","image":"https://picsum.photos/id/1/300/200","title":"First Article"},{"description":"This is a short description of the second article.","image":"https://picsum.photos/id/11/300/200","title":"Second Article"},{"description":"This is a short description of the third article.","image":"https://picsum.photos/id/20/300/200","title":"Third Article"}]

f000@f000:~/general/DockerTest/lab6$ docker stop lab6-python-check
lab6-python-check

f000@f000:~/general/DockerTest/lab6$ docker image rm lab6-python-check
Untagged: lab6-python-check:latest

f000@f000:~/general/DockerTest/lab6$ cp .env.example .env

f000@f000:~/general/DockerTest/lab6$ ls
commands.md  frontend  nginx  php_app  python_app  README.md  screenshot.png

f000@f000:~/general/DockerTest/lab6$ docker compose config
name: lab6
services:
  certboot:
    command:
      - $$CERT_GEN_COMMAND
    entrypoint:
      - /bin/sh
      - -c
    environment:
      CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout /certs/server.key -out /certs/server.crt
    image: alpine/openssl:3.5.9
    networks:
      default: null
    volumes:
      - type: volume
        source: certs
        target: /certs
        volume: {}
  frontend-build:
    command:
      - npm
      - run
      - build:all
    environment:
      VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
      VITE_USERS_URL: https://docker-compose.loc/api/users
    image: node:24-alpine
    networks:
      default: null
    volumes:
      - type: bind
        source: /home/f000/general/DockerTest/lab6/frontend
        target: /app
        bind: {}
      - type: volume
        source: frontend-node-modules

f000@f000:~/general/DockerTest/lab6$ docker compose up certboot frontend-build
 ✔ Volume lab6_frontend-node-modules  Created                                                                     0.0s
 ✔ Volume lab6_certs                  Created                                                                     0.0s
 ✔ Container lab6-frontend-build-1    Created                                                                     1.9s
 ✔ Container lab6-certboot-1          Created                                                                     1.9s
Attaching to certboot-1, frontend-build-1
certboot-1 exited with code 0
frontend-build-1  | > lab6-frontend@1.0.0 build:all
frontend-build-1  | > npm ci && npm run build
frontend-build-1  | added 35 packages, and audited 36 packages in 17s
frontend-build-1  | found 0 vulnerabilities
frontend-build-1  | > lab6-frontend@1.0.0 build
frontend-build-1  | > vite build
frontend-build-1  | vite v8.3.8 building client environment for production...
frontend-build-1  | ✓ 13 modules transformed.
frontend-build-1  | dist/index.html                  0.53 kB │ gzip:  0.36 kB
frontend-build-1  | dist/assets/index-C5El2Bqd.css   0.03 kB │ gzip:  0.05 kB
frontend-build-1  | dist/assets/index-CwrBbFF9.js   65.93 kB │ gzip: 25.87 kB
frontend-build-1  | ✓ built in 3.09s
frontend-build-1 exited with code 0

f000@f000:~/general/DockerTest/lab6$ docker run --rm -v lab6_certs:/data alpine:3.22 ls -la /data
total 16
drwxr-xr-x    2 root     root          4096 Dec 25 20:14 .
drwxr-xr-x    1 root     root          4096 Dec 25 20:19 ..
-rw-r--r--    1 root     root          1180 Dec 25 20:14 server.crt
-rw-------    1 root     root          1708 Dec 25 20:14 server.key

f000@f000:~/general/DockerTest/lab6$ docker run --rm -v lab6_frontend-dist:/data alpine:3.22 ls -la /data
total 24
drwxr-xr-x    3 root     root          4096 Dec 25 20:15 .
drwxr-xr-x    1 root     root          4096 Dec 25 20:19 ..
drwxr-xr-x    2 root     root          4096 Dec 25 20:15 assets
-rw-rw-r--    1 1000     1000          4286 Dec 25 20:15 favicon.ico
-rw-r--r--    1 root     root           533 Dec 25 20:15 index.html

f000@f000:~/general/DockerTest/lab6$ docker compose up -d --build python-app php-app mysql
[+] up 42/42
 ✔ Image mysql:8.4                   Pulled                                                                     508.3s
 ✔ Image webdevops/php-apache:8.4    Pulled                                                                     596.8s
 ✔ Image lab6-python-app             Built                                                                       70.3s
 ✔ Network lab6_back                 Created                                                                      0.4s
 ✔ Volume lab6_db-data               Created                                                                      0.1s
 ✔ Network lab6_front                Created                                                                      1.8s
 ✔ Container lab6-mysql-1            Healthy                                                                     87.1s
 ✔ Container lab6-python-app-1       Started                                                                      3.7s
 ✔ Container lab6-php-app-1          Started                                                                     88.6s

f000@f000:~/general/DockerTest/lab6$ docker compose ps
NAME                IMAGE                      COMMAND                  SERVICE      CREATED         STATUS                   PORTS
lab6-mysql-1        mysql:8.4                  "docker-entrypoint.s…"   mysql        2 minutes ago   Up 2 minutes (healthy)   3306/tcp, 33060/tcp
lab6-php-app-1      webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app      2 minutes ago   Up About a minute        80/tcp, 443/tcp, 9000/tcp
lab6-python-app-1   lab6-python-app            "flask run --host 0.…"   python-app   2 minutes ago   Up 2 minutes             5000/tcp

f000@f000:~/general/DockerTest/lab6$ docker compose logs mysql
mysql-1  | 2026-12-25 20:40:31+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13-1.el9 started.
mysql-1  | 2026-12-25 20:41:38+00:00 [Note] [Entrypoint]: Creating database mydb
mysql-1  | 2026-12-25 20:41:38+00:00 [Note] [Entrypoint]: Creating user app
mysql-1  | 2026-12-25 20:41:38+00:00 [Note] [Entrypoint]: Giving user app access to schema mydb
mysql-1  | 2026-12-25 20:41:38+00:00 [Entrypoint]: /usr/local/bin/docker-entrypoint.sh: running /docker-entrypoint-initdb.d/db.sql
mysql-1  | 2026-12-25 20:41:42+00:00 [Note] [Entrypoint]: MySQL init process done. Ready for start up.

f000@f000:~/general/DockerTest/lab6$ sudo systemctl stop apache2

f000@f000:~/general/DockerTest/lab6$ docker compose up -d --build
[+] up 7/7
 ✔ Image lab6-python-app          Built                                                                           6.7s
 ✔ Container lab6-mysql-1         Healthy                                                                         0.0s
 ✔ Container lab6-python-app-1    Running                                                                         0.0s
 ✔ Container lab6-php-app-1       Running                                                                         0.0s
 ✔ Container lab6-certboot-1      Exited                                                                          4.5s
 ✔ Container lab6-frontend-build-1 Exited                                                                        31.2s
 ✔ Container lab6-web-1           Started                                                                         1.5s

f000@f000:~/general/DockerTest/lab6$ docker compose ps --all
NAME                    IMAGE                      COMMAND                  SERVICE          CREATED         STATUS                      PORTS
lab6-certboot-1         alpine/openssl:3.5.9       "/bin/sh -c $CERT_GE…"   certboot         5 minutes ago   Exited (0) About a minute ago
lab6-frontend-build-1   node:24-alpine             "docker-entrypoint.s…"   frontend-build   5 minutes ago   Exited (0) 56 seconds ago
lab6-mysql-1            mysql:8.4                  "docker-entrypoint.s…"   mysql            5 minutes ago   Up 5 minutes (healthy)      3306/tcp, 33060/tcp
lab6-php-app-1          webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app          5 minutes ago   Up 4 minutes                80/tcp, 443/tcp, 9000/tcp
lab6-python-app-1       sha256:e35cf27b0041fe5676028e5cbcd0c26c3dbcc8fd3f7ab1875896ed43d698aa1c   "flask run --host 0.…"   python-app   5 minutes ago   Up 5 minutes   5000/tcp
lab6-web-1              nginx:1.28-alpine          "/docker-entrypoint.…"   web              5 minutes ago   Up 55 seconds               0.0.0.0:80->80/tcp, [::]:80->80/tcp, 0.0.0.0:443->443/tcp, [::]:443->443/tcp

f000@f000:~/general/DockerTest/lab6$ curl -k https://docker-compose.loc/api/articles
[{"description":"This is a short description of the first article.","image":"https://picsum.photos/id/1/300/200","title":"First Article"},{"description":"This is a short description of the second article.","image":"https://picsum.photos/id/11/300/200","title":"Second Article"},{"description":"This is a short description of the third article.","image":"https://picsum.photos/id/20/300/200","title":"Third Article"}]

f000@f000:~/general/DockerTest/lab6$ curl -k https://docker-compose.loc/api/users
[{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"maslakov","email":"maslakov@example.com","image":"https:\/\/picsum.photos\/id\/100\/200\/200"},{"id":"5","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"}]

f000@f000:~/general/DockerTest/lab6$ curl -I http://docker-compose.loc
HTTP/1.1 301 Moved Permanently
Server: nginx/1.28.3
Date: Fri, 25 Dec 2026 21:00:08 GMT
Content-Type: text/html
Content-Length: 169
Connection: keep-alive
Location: https://docker-compose.loc/

f000@f000:~/general/DockerTest/lab6$ docker compose exec web getent hosts mysql; echo "код завершення: $?"
код завершення: 2

f000@f000:~/general/DockerTest/lab6$ docker compose exec php-app getent hosts mysql
172.19.0.2      mysql

f000@f000:~/general/DockerTest/lab6$ docker compose ps
NAME                IMAGE                      COMMAND                  SERVICE      CREATED          STATUS                    PORTS
lab6-mysql-1        mysql:8.4                  "docker-entrypoint.s…"   mysql        13 minutes ago   Up 13 minutes (healthy)   3306/tcp, 33060/tcp
lab6-php-app-1      webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app      13 minutes ago   Up 13 minutes             80/tcp, 443/tcp, 9000/tcp
lab6-python-app-1   sha256:e35cf27b0041fe5676028e5cbcd0c26c3dbcc8fd3f7ab1875896ed43d698aa1c   "flask run --host 0.…"   python-app   13 minutes ago   Up 13 minutes   5000/tcp
lab6-web-1          nginx:1.28-alpine          "/docker-entrypoint.…"   web          13 minutes ago   Up 9 minutes              0.0.0.0:80->80/tcp, [::]:80->80/tcp, 0.0.0.0:443->443/tcp, [::]:443->443/tcp

f000@f000:~/general/DockerTest/lab6$ docker compose exec mysql mysql -u app -p mydb
Enter password:
Reading table information for completion of table and column names
You can turn off this feature to get a quicker startup with -A

Welcome to the MySQL monitor.  Commands end with ; or \g.
Your MySQL connection id is 176
Server version: 8.4.13 MySQL Community Server - GPL

Copyright (c) 2000, 2026, Oracle and/or its affiliates.

Oracle is a registered trademark of Oracle Corporation and/or its
affiliates. Other names may be trademarks of their respective
owners.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

mysql> INSERT INTO users (username, email) VALUES ('lab6-test', 'test@example.com');
Query OK, 1 row affected (0.09 sec)

mysql> exit
Bye

f000@f000:~/general/DockerTest/lab6$ docker compose down
[+] down 9/9
 ✔ Container lab6-web-1            Removed                                                                        4.3s
 ✔ Container lab6-certboot-1       Removed                                                                        1.4s
 ✔ Container lab6-frontend-build-1 Removed                                                                        1.3s
 ✔ Container lab6-python-app-1     Removed                                                                       12.1s
 ✔ Container lab6-php-app-1        Removed                                                                       10.1s
 ✔ Container lab6-mysql-1          Removed                                                                        6.9s
 ✔ Network lab6_default            Removed                                                                        0.8s
 ✔ Network lab6_front              Removed                                                                        1.4s
 ✔ Network lab6_back               Removed                                                                        1.9s

f000@f000:~/general/DockerTest/lab6$ docker compose up -d --wait
[+] up 9/9
 ✔ Network lab6_default            Created                                                                        0.5s
 ✔ Network lab6_back               Created                                                                        2.9s
 ✔ Network lab6_front              Created                                                                        1.5s
 ✔ Container lab6-certboot-1       Exited                                                                       105.6s
 ✔ Container lab6-frontend-build-1 Exited                                                                       105.6s
 ✔ Container lab6-python-app-1     Healthy                                                                      105.1s
 ✔ Container lab6-mysql-1          Healthy                                                                      103.7s
 ✔ Container lab6-php-app-1        Healthy                                                                      102.6s
 ✔ Container lab6-web-1            Healthy                                                                      102.0s

f000@f000:~/general/DockerTest/lab6$ curl -k https://docker-compose.loc/api/users
[{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"maslakov","email":"maslakov@example.com","image":"https:\/\/picsum.photos\/id\/100\/200\/200"},{"id":"5","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"6","username":"lab6-test","email":"test@example.com","image":null}]

f000@f000:~/general/DockerTest/lab6$ docker compose down --volumes

f000@f000:~/general/DockerTest/lab6$ docker compose up -d --wait
[+] up 6/6
 ✔ Container lab6-mysql-1          Healthy                                                                       39.1s
 ✔ Container lab6-python-app-1     Healthy                                                                       39.2s
 ✔ Container lab6-certboot-1       Exited                                                                        38.6s
 ✔ Container lab6-frontend-build-1 Exited                                                                        38.6s
 ✔ Container lab6-php-app-1        Healthy                                                                       39.1s
 ✔ Container lab6-web-1            Healthy                                                                        3.5s

f000@f000:~/general/DockerTest/lab6$ curl -k https://docker-compose.loc/api/users
[{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"maslakov","email":"maslakov@example.com","image":"https:\/\/picsum.photos\/id\/100\/200\/200"},{"id":"5","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"}]

f000@f000:~/general/DockerTest/lab6$ docker compose down --volumes
[+] down 13/13
 ✔ Container lab6-web-1                Removed                                                                    3.2s
 ✔ Container lab6-certboot-1           Removed                                                                    0.7s
 ✔ Container lab6-frontend-build-1     Removed                                                                    1.4s
 ✔ Container lab6-python-app-1         Removed                                                                   12.3s
 ✔ Container lab6-php-app-1            Removed                                                                   10.1s
 ✔ Container lab6-mysql-1              Removed                                                                    6.3s
 ✔ Network lab6_front                  Removed                                                                    1.8s
 ✔ Network lab6_back                   Removed                                                                    5.2s
 ✔ Network lab6_default                Removed                                                                    3.9s
 ✔ Volume lab6_certs                   Removed                                                                    0.0s
 ✔ Volume lab6_frontend-node-modules   Removed                                                                    2.2s
 ✔ Volume lab6_db-data                 Removed                                                                    2.5s
 ✔ Volume lab6_frontend-dist           Removed                                                                    2.5s

f000@f000:~/general/DockerTest/lab6$ docker image rm lab6-python-app
Untagged: lab6-python-app:latest
Deleted: sha256:3107c31fba980f0510cd43e45703496654f49cf036d02b76bfb75998d9e0655b

f000@f000:~/general/DockerTest/lab6$ docker compose ps --all
NAME      IMAGE     COMMAND   SERVICE   CREATED   STATUS    PORTS

f000@f000:~/general/DockerTest/lab6$ docker volume ls --filter label=com.docker.compose.project=lab6
DRIVER    VOLUME NAME
