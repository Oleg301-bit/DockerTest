git clone --depth 1 https://github.com/lisnayk/znu-lab-starters.git /tmp/znu-lab-starters cp -R /tmp/znu-lab-starters/conteinerization/labs/07-swarm/starter lab7 cd lab7

Клонування в "/tmp/znu-lab-starters"... remote: Enumerating objects: 165, done. remote: Counting objects: 100% (165/165), done. remote: Compressing objects: 100% (120/120), done. remote: Total 165 (delta 27), reused 146 (delta 19), pack-reused 0 (from 0) Отримання об'єктів: 100% (165/165), 10.22 МіБ | 3.29 МіБ/с, готово. Розв'язання дельт: 100% (27/27), готово.

chmod 600 ~/.ssh/labsuser.pem ls -la ~/.ssh/labsuser.pem

-rw------- 1 f000 f000 1678 гру 27 17:24 /home/f000/.ssh/labsuser.pem

for ip in 34.239.240.201 100.61.118.189 3.220.169.74; do echo "=== $ip ===" ssh -o StrictHostKeyChecking=accept-new -i ~/.ssh/labsuser.pem ubuntu@"$ip" "cloud-init status --wait && ls -l /var/tmp/docker-ready && id -nG | grep -w docker && docker ps" done

=== 34.239.240.201 === status: done -rw-r--r-- 1 root root 0 Dec 27 14:47 /var/tmp/docker-ready ubuntu adm cdrom sudo dip lxd docker CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES === 100.61.118.189 === status: done -rw-r--r-- 1 root root 0 Dec 27 14:47 /var/tmp/docker-ready ubuntu adm cdrom sudo dip lxd docker CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES === 3.220.169.74 === status: done -rw-r--r-- 1 root root 0 Dec 27 14:47 /var/tmp/docker-ready ubuntu adm cdrom sudo dip lxd docker CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES

JOIN_CMD=$(ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'TOKEN=$(docker swarm join-token -q worker); IP=$(hostname -I | awk "{print $1}"); echo "docker swarm join --token ${TOKEN} ${IP}:2377"') echo "$JOIN_CMD" for ip in 100.61.118.189 3.220.169.74; do echo "=== $ip ===" ssh -i ~/.ssh/labsuser.pem ubuntu@"$ip" "$JOIN_CMD" done

docker swarm join --token SWMTKN-1-0kcc9gpL8ioy4w648xjychetefawyckk8stciyfwrzb8xvhawx6-d4yc8q8s4kxvirlwzody3w6st 172.31.5.202:2377 === 100.61.118.189 === This node joined a swarm as a worker. === 3.220.169.74 === This node joined a swarm as a worker.

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'docker node ls'

ID                            HOSTNAME          STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION r6y0h746zgbje2ka2run2iebm *   ip-172-31-5-202   Ready     Active         Leader           29.10.2 6xaz6sncdczp1njrq5g9730f5      ip-172-31-11-217  Ready     Active                          29.10.2 viwjedeixvep9zsf9r3m8tann      ip-172-31-12-181  Ready     Active                          29.10.2

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'mkdir -p ~/lab7' scp -v -i ~/.ssh/labsuser.pem -r ~/general/DockerTest/lab7/* ubuntu@34.239.240.201:~/lab7/ ls -la ~/general/DockerTest/lab7 ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'ls -la ~/lab7'

total 24 drwxrwxr-x 2 f000 f000 4096 гру 27 16:17 . drwxrwxr-x 10 f000 f000 4096 гру 27 16:17 .. -rw-rw-r-- 1 f000 f000 7000 гру 27 16:17 app.py -rw-rw-r-- 1 f000 f000   36 гру 27 16:17 .gitignore -rw-rw-r-- 1 f000 f000 3659 гру 27 16:17 README.md total 28 drwxrwxr-x 2 ubuntu ubuntu 4096 Dec 27 16:28 . drwxr-x--- 5 ubuntu ubuntu 4096 Dec 27 16:20 .. -rw-rw-r-- 1 ubuntu ubuntu 3659 Dec 27 16:20 README.md -rw-rw-r-- 1 ubuntu ubuntu 7000 Dec 27 16:20 app.py -rw-rw-r-- 1 ubuntu ubuntu 1059 Dec 27 16:28 compose.yaml -rw-rw-r-- 1 ubuntu ubuntu  521 Dec 27 16:26 nginx.conf

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'cd ~/lab7 && docker stack deploy -c compose.yaml lab7'

Creating network lab7_app-net Creating config lab7_nginx_conf Creating config lab7_app_py Creating service lab7_proxy Creating service lab7_web Creating service lab7_redis

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'docker stack services lab7 && docker stack ps lab7'

ID             NAME         MODE         REPLICAS   IMAGE            PORTS pnppaq569o2s   lab7_proxy   replicated   1/1        nginx:alpine     *:80->80/tcp ucwq6q077bhp   lab7_redis   replicated   1/1        redis:alpine c80gq6qaohdm   lab7_web     replicated   3/3        python:3.12-alpine ID             NAME          IMAGE                NODE               DESIRED STATE   CURRENT STATE            ERROR     PORTS yj5pf91oyitp   lab7_proxy.1  nginx:alpine         ip-172-31-5-202    Running         Running about a minute ago r33vbmihzozu   lab7_redis.1  redis:alpine         ip-172-31-12-181   Running         Running about a minute ago 4dphyqhi5de0   lab7_web.1    python:3.12-alpine   ip-172-31-5-202    Running         Running about a minute ago 2pf3sv92s74a   lab7_web.2    python:3.12-alpine   ip-172-31-11-217   Running         Running about a minute ago vecnisaqvs9e   lab7_web.3    python:3.12-alpine   ip-172-31-12-181   Running         Running about a minute ago

curl -i -s http://34.239.240.201/health curl -s http://34.239.240.201/api

HTTP/1.1 200 OK Server: nginx/1.31.11 Date: Sun, 27 Dec 2026 17:24:26 GMT Content-Type: text/plain; charset=utf-8 Content-Length: 3 Connection: keep-alive Cache-Control: no-store

ok version=1.0 node=ip-172-31-11-217 container=28284c1baaae hits=1 student=Oleg Maslakov group=6.F2.25-ps-c2

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'cd ~/lab7 && docker stack deploy -c compose.yaml lab7 && sleep 5 && docker stack services lab7 && docker service ps lab7_web'

ID             NAME         MODE         REPLICAS   IMAGE            PORTS pnppaq569o2s   lab7_proxy   replicated   1/1        nginx:alpine     *:80->80/tcp ucwq6q077bhp   lab7_redis   replicated   1/1        redis:alpine c80gq6qaohdm   lab7_web     replicated   3/3        python:3.12-alpine ID             NAME          IMAGE                NODE               DESIRED STATE   CURRENT STATE     ERROR     PORTS 4dphyqhi5de0   lab7_web.1    python:3.12-alpine   ip-172-31-5-202    Running         Running 9 minutes ago 2pf3sv92s74a   lab7_web.2    python:3.12-alpine   ip-172-31-11-217   Running         Running 9 minutes ago vecnisaqvs9e   lab7_web.3    python:3.12-alpine   ip-172-31-12-181   Running         Running 9 minutes ago

curl -i -s http://3.220.169.74/ | head -n 20 for i in 1 2 3 4 5 6; do curl -s -D - http://3.220.169.74/api -o /dev/null | grep -iE 'HTTP/|x-proxy-node'; done

HTTP/1.1 200 OK Server: nginx/1.31.11 Date: Sun, 27 Dec 2026 17:37:11 GMT Content-Type: text/plain; charset=utf-8 Content-Length: 105 Connection: keep-alive Cache-Control: no-store

version=1.0 node=ip-172-31-5-202 container=88ccdcc66441 hits=4 student=Oleg Maslakov group=6.F2.25-ps-c2 HTTP/1.1 200 OK HTTP/1.1 200 OK HTTP/1.1 200 OK HTTP/1.1 200 OK HTTP/1.1 200 OK HTTP/1.1 200 OK

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 ' docker node update --availability drain ip-172-31-11-217 && sleep 5 && docker node ls && echo "---" && docker service ps lab7_web '

ip-172-31-11-217 ID                            HOSTNAME          STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION r6y0h746zgbje2ka2run2iebm *   ip-172-31-5-202   Ready     Active         Leader           29.10.2 6xaz6sncdczp1njrq5g9730f5      ip-172-31-11-217  Ready     Drain                           29.10.2 viwjedeixvep9zsf9r3m8tann      ip-172-31-12-181  Ready     Active                          29.10.2

ID             NAME          IMAGE                NODE               DESIRED STATE   CURRENT STATE     ERROR     PORTS 4dphyqhi5de0   lab7_web.1    python:3.12-alpine   ip-172-31-5-202    Running         Running 22 minutes ago v3c2ly7hinwy   lab7_web.2    python:3.12-alpine   ip-172-31-12-181   Ready           Ready 4 seconds ago 2pf3sv92s74a   _ lab7_web.2 python:3.12-alpine   ip-172-31-11-217   Shutdown        Running 4 seconds ago

curl -s http://3.220.169.74/; echo curl -s http://34.239.240.201/; echo

version=1.0 node=ip-172-31-12-181 container=9e3d2c8fa585 hits=11 student=Oleg Maslakov group=6.F2.25-ps-c2 version=1.0 node=ip-172-31-5-202 container=88ccdcc66441 hits=12 student=Oleg Maslakov group=6.F2.25-ps-c2

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 ' docker node update --availability active ip-172-31-11-217 && docker node ls '

ip-172-31-11-217 ID                            HOSTNAME          STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION r6y0h746zgbje2ka2run2iebm *   ip-172-31-5-202   Ready     Active         Leader           29.10.2 6xaz6sncdczp1njrq5g9730f5      ip-172-31-11-217  Ready     Active                          29.10.2 viwjedeixvep9zsf9r3m8tann      ip-172-31-12-181  Ready     Active                          29.10.2

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 ' docker service scale lab7_web=4 && sleep 5 && docker service ps lab7_web '

ID             NAME          IMAGE                NODE               DESIRED STATE   CURRENT STATE     ERROR     PORTS 4dphyqhi5de0   lab7_web.1    python:3.12-alpine   ip-172-31-5-202    Running         Running 31 minutes ago v3c2ly7hinwy   lab7_web.2    python:3.12-alpine   ip-172-31-12-181   Running         Running 8 minutes ago 2pf3sv92s74a   _ lab7_web.2 python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 8 minutes ago rdaivubx40wy   lab7_web.3    python:3.12-alpine   ip-172-31-11-217   Running         Running 10 seconds ago zk6duh4hkjlb   lab7_web.4    python:3.12-alpine   ip-172-31-11-217   Running         Running 10 seconds ago

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 ' docker service update --env-add APP_VERSION=2.0 lab7_web && sleep 8 && docker service ps lab7_web '

ID             NAME            IMAGE                NODE               DESIRED STATE   CURRENT STATE     ERROR     PORTS nri8gitgs6fo   lab7_web.1      python:3.12-alpine   ip-172-31-5-202    Running         Running 27 seconds ago 4dphyqhi5de0   _ lab7_web.1   python:3.12-alpine   ip-172-31-5-202    Shutdown        Shutdown 27 seconds ago 9gq6hojg8eaf   lab7_web.2      python:3.12-alpine   ip-172-31-12-181   Running         Running 40 seconds ago v3c2ly7hinwy   _ lab7_web.2   python:3.12-alpine   ip-172-31-12-181   Shutdown        Shutdown 41 seconds ago 2pf3sv92s74a   _ lab7_web.2   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 12 minutes ago te2qg3rexj53   lab7_web.3      python:3.12-alpine   ip-172-31-11-217   Running         Running 13 seconds ago rdaivubx40wy   _ lab7_web.3   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 13 seconds ago t1ic548zvavh   lab7_web.4      python:3.12-alpine   ip-172-31-11-217   Running         Running 54 seconds ago zk6duh4hkjlb   _ lab7_web.4   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 55 seconds ago

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 ' docker service rollback lab7_web && sleep 8 && docker service ps lab7_web && for i in 1 2 3 4; do curl -s http://34.239.240.201/; echo; done '

ID             NAME            IMAGE                NODE               DESIRED STATE   CURRENT STATE     ERROR     PORTS 4v4ttpl7ixwf   lab7_web.1      python:3.12-alpine   ip-172-31-5-202    Running         Running 13 seconds ago nri8gitgs6fo   _ lab7_web.1   python:3.12-alpine   ip-172-31-5-202    Shutdown        Shutdown 13 seconds ago 4dphyqhi5de0   _ lab7_web.1   python:3.12-alpine   ip-172-31-5-202    Shutdown        Shutdown 5 minutes ago j93gc92j6yxn   lab7_web.2      python:3.12-alpine   ip-172-31-12-181   Running         Running 27 seconds ago 9gq6hojg8eaf   _ lab7_web.2   python:3.12-alpine   ip-172-31-12-181   Shutdown        Shutdown 27 seconds ago v3c2ly7hinwy   _ lab7_web.2   python:3.12-alpine   ip-172-31-12-181   Shutdown        Shutdown 6 minutes ago 2pf3sv92s74a   _ lab7_web.2   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 17 minutes ago lgm0skw7tksx   lab7_web.3      python:3.12-alpine   ip-172-31-11-217   Running         Running 54 seconds ago te2qg3rexj53   _ lab7_web.3   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 55 seconds ago rdaivubx40wy   _ lab7_web.3   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 5 minutes ago pnfvxxzjhlok   lab7_web.4      python:3.12-alpine   ip-172-31-11-217   Running         Running 40 seconds ago t1ic548zvavh   _ lab7_web.4   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 41 seconds ago zk6duh4hkjlb   _ lab7_web.4   python:3.12-alpine   ip-172-31-11-217   Shutdown        Shutdown 6 minutes ago version=1.0 node=ip-172-31-11-217 container=38a460523c80 hits=20 student=Oleg Maslakov group=6.F2.25-ps-c2 version=1.0 node=ip-172-31-11-217 container=3dd25ac38fb1 hits=21 student=Oleg Maslakov group=6.F2.25-ps-c2 version=1.0 node=ip-172-31-12-181 container=09fb23ffa869 hits=22 student=Oleg Maslakov group=6.F2.25-ps-c2 version=1.0 node=ip-172-31-5-202 container=d9da9d456673 hits=23 student=Oleg Maslakov group=6.F2.25-ps-c2

ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 ' docker stack rm lab7 && sleep 5 && docker stack ls && docker service ls '

Removing service lab7_proxy Removing service lab7_redis Removing service lab7_web Removing config lab7_nginx_conf Removing config lab7_app_py Removing network lab7_app-net NAME      SERVICES ID        NAME      MODE      REPLICAS   IMAGE     PORTS

ssh -i ~/.ssh/labsuser.pem ubuntu@100.61.118.189 'docker swarm leave' ssh -i ~/.ssh/labsuser.pem ubuntu@3.220.169.74 'docker swarm leave' ssh -i ~/.ssh/labsuser.pem ubuntu@34.239.240.201 'docker swarm leave --force'

Node left the swarm. Node left the swarm. Node left the swarm.
