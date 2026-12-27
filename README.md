# DevOps-Capstone-Assignment
DevOps capstone practical assignments\

Name: Sumanth S\
Roll Number: 231001224

**Question 1: Jira**
Created the Scrum project Hello DevOps with one epic and six work items, started a sprint and moved the items to Done.\
Sprint backlog\
<img width="1530" height="756" alt="image" src="https://github.com/user-attachments/assets/d3da8c3b-3f0b-4e94-86c9-862dbf820cf6" />
Active board at the start\
<img width="1530" height="775" alt="image" src="https://github.com/user-attachments/assets/07c498e7-9f54-482c-a89f-d75e790deaa9" />
Board at the end\
<img width="1490" height="840" alt="image" src="https://github.com/user-attachments/assets/09ecba9d-4358-43c7-990a-faa77da20a2e" />

**Question 2: Docker basics**\

Checked the Docker installation, ran an nginx container named web-test, inspected it, then stopped, restarted and removed it.\
docker --version\
docker info\
docker run -d --name web-test -p 8082:80 nginx\
docker ps -a\
docker logs web-test\
docker exec -it web-test sh\
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' web-test\
docker stop web-test\
docker restart web-test\
docker rm web-test\
<img width="1530" height="816" alt="image" src="https://github.com/user-attachments/assets/b28dbe26-e7ac-42e0-b551-82e76e700da3" />
Run, list, logs, shell and IP address\
<img width="1530" height="796" alt="image" src="https://github.com/user-attachments/assets/de01c71d-0143-4f57-9c7f-16536e1d3af4" />
<img width="1530" height="290" alt="image" src="https://github.com/user-attachments/assets/723f955d-021a-46a0-9b98-c5d39a8ac898" />
Stop, restart and remove\
<img width="1530" height="239" alt="image" src="https://github.com/user-attachments/assets/aae4f323-ad7d-4d32-bcc6-b31d89543bd8" />

**Question 3: Docker pull**\
Pulled three images, compared their sizes and pulled python:3.12-slim again by digest.\

docker pull python:3.12-slim\
docker pull nginx:alpine\
docker pull python:3.12\
docker images\
docker image inspect python:3.12-slim --format='{{index .RepoDigests 0}}'\
docker pull python@sha256:<digest> ( i have this digest code in my screenshot )\
<img width="1530" height="716" alt="image" src="https://github.com/user-attachments/assets/b655951e-fc41-4ff5-8dda-d30ff4065859" />
Image sizes and pull by digest\
<img width="1530" height="468" alt="image" src="https://github.com/user-attachments/assets/7e576761-62ba-40d3-8053-547d64d3a7d6" />

**Question 4: Docker image**\
 Wrote a Dockerfile with a non-root user, built v1 and v2 using the layer cache, and pushed v2 to Docker Hub.\
docker build -t hello-app:v1 .\
docker run -d --name hello-container -p 5000:5000 hello-app:v1\
curl http://localhost:5000\
docker build -t hello-app:v2 .\
docker history hello-app:v2\
docker tag hello-app:v2 sumanth2005/hello-app:v2\
docker push sumanth2005/hello-app:v2\
Docker Hub: https://hub.docker.com/r/sumanth2005/hello-app\
#Dockerfile\
<img width="1530" height="798" alt="image" src="https://github.com/user-attachments/assets/80ffb06e-092c-4fcd-b9cf-06257d2571be" />
.dockerignore\
<img width="1530" height="469" alt="image" src="https://github.com/user-attachments/assets/3f471e7b-6f8d-4dd2-aab7-2f0623cdc19c" />
Application code (app.py)\
<img width="1530" height="709" alt="image" src="https://github.com/user-attachments/assets/fefa97a3-fa5b-4271-8cd0-1fde2c8f0865" />
Building v1 and v2\
<img width="1530" height="830" alt="image" src="https://github.com/user-attachments/assets/efc8acf4-e368-4cd1-a11b-764d0c902cab" />
Image history and push\
<img width="1272" height="840" alt="image" src="https://github.com/user-attachments/assets/2ce148c5-5cdb-4a03-a05d-d032e08dc8df" />

**Question 5: Docker volume**\
Created the hello-data volume, ran the app with it mounted at /data, and tested a bind mount.\

docker volume create hello-data\
docker volume inspect hello-data\
docker run -d --name hello-volume -p 5000:5000 -v hello-data:/data hello-app:v2\
curl http://localhost:5000\
docker rm -f hello-volume\
docker run --rm -it -v "$(pwd):/app" -w /app python:3.12-slim bash\

Volume creation, inspect and calls\
<img width="1530" height="596" alt="image" src="https://github.com/user-attachments/assets/05cc6415-6567-42a4-8734-bdf1f9368d6f" />
Troubleshooting an indentation error\
<img width="1379" height="410" alt="image" src="https://github.com/user-attachments/assets/9101637a-4c63-4bbb-a42b-9caf900677ee" />
Rebuild and new container\
<img width="1530" height="828" alt="image" src="https://github.com/user-attachments/assets/3e7cebab-14c3-458b-98ef-15eafd7b631d" />
File from the host visible through the bind mount\
<img width="1530" height="250" alt="image" src="https://github.com/user-attachments/assets/5b66770d-7080-40e4-b7bd-4d0db43f2a7b" />

**Question 6: Docker network**\
Called web1 by name on a custom bridge network, showed the call failing on the default bridge, and inspected the IP addresses.\

docker network create hello-net\
docker run -d --name web1 --network hello-net hello-app:v2\
docker run -d --name web2 --network hello-net hello-app:v2\
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"\
docker network inspect hello-net\
docker rm -f web1 web2\

Successful call on hello-net and failed call on the default bridge\
<img width="1530" height="826" alt="image" src="https://github.com/user-attachments/assets/db79c4bb-37cf-4cdd-a673-e29abe489936" />
Network inspect\
<img width="1530" height="822" alt="image" src="https://github.com/user-attachments/assets/d7241589-7bff-4fd1-b516-0129d1252509" />
Container IP addresses\
<img width="1530" height="651" alt="image" src="https://github.com/user-attachments/assets/fe08a574-806b-43e4-b918-4b324bae3615" />

**Question 7: Docker Compose**\
Started web1 and web2 with Compose, where web2 waits for web1 to be healthy, called both and took the stack down.\

docker compose up -d --build\
docker compose ps\
docker compose logs\
curl http://localhost:5000\
curl http://localhost:5003\
docker compose down\

Stack start and status\
<img width="1530" height="726" alt="image" src="https://github.com/user-attachments/assets/57a22ccd-4195-4acf-9dc7-2417e947a24b" />
Logs, responses and shutdown\
<img width="1530" height="642" alt="image" src="https://github.com/user-attachments/assets/6ebf434e-d4c8-42a5-931d-ae6b77deb44f" />

**Question 8: Kubernetes on minikube**\
Started minikube, checked the cluster, created the capstone namespace and loaded hello-app:v2.\
minikube start --driver=docker --memory=2048mb\
kubectl cluster-info\
kubectl cluster-info\
kubectl get pods -n kube-system\
kubectl create namespace capstone\
minikube image load hello-app:v2\

Cluster start, nodes and system pods\
<img width="1530" height="671" alt="image" src="https://github.com/user-attachments/assets/2c53fc35-89f3-4373-b75d-b50c1aa76bc2" />
Namespace and image load\
<img width="1530" height="533" alt="image" src="https://github.com/user-attachments/assets/a6a60acc-0b17-4d57-8afa-f6d8c5e5cdcd" />

**Question 9: Kubernetes containers**\
Deployed two replicas with a NodePort service, scaled to four, replaced a deleted pod, then updated and rolled back the image.\

kubectl apply -f deployment.yaml\
kubectl apply -f service.yaml\
minikube service hello-app-service -n capstone --url\
kubectl scale deployment hello-app-deployment --replicas=4 -n capstone\
kubectl delete pod <pod-name> -n capstone\
kubectl set image deployment/hello-app-deployment hello-app=hello-app:v3 -n capstone\
kubectl rollout history deployment/hello-app-deployment -n capstone\
kubectl rollout undo deployment/hello-app-deployment -n capstone\

Deployment and service\
<img width="1530" height="559" alt="image" src="https://github.com/user-attachments/assets/a6ed20c0-f8d0-4337-a3cb-65e07629a6cc" />
Scaling to four replicas\
<img width="1530" height="178" alt="image" src="https://github.com/user-attachments/assets/cb237494-2c5d-40da-8cea-1313cb49cb62" />
Pod replacement and rolling update\
<img width="1530" height="810" alt="image" src="https://github.com/user-attachments/assets/dcdbda34-4262-4826-82ba-271bbbd70293" />
Rollout status and history\
<img width="1530" height="390" alt="image" src="https://github.com/user-attachments/assets/888a30c0-413f-4850-8b5f-946d6996126a" />

**Question 10: Kubernetes volume**\
Mounted a 1 Gi claim at /data and a read-only ConfigMap at /config\

kubectl apply -f pvc.yaml\
kubectl apply -f configmap.yaml\
kubectl apply -f deployment.yaml\
kubectl get pv,pvc -n capstone\
kubectl exec -n capstone <pod-name> -- cat /config/message.txt\
kubectl delete pod <pod-name> -n capstone\

PVC and ConfigMap applied\
<img width="1530" height="644" alt="image" src="https://github.com/user-attachments/assets/1e9bef03-f90e-47bd-91f8-e2eaa88575ef" />
App response, ConfigMap file and pod deletion\
<img width="1530" height="305" alt="image" src="https://github.com/user-attachments/assets/7bbf6914-cba1-4b82-8f6b-bb8405084072" />

**Question 11: Ansible playbook**\
Used a playbook to build the image, run the container and check for HTTP 200, then ran it a second time.\

ansible-playbook -i inventory.ini deploy.yml\
docker rm -f hello-ansible\

First run\
<img width="1530" height="806" alt="image" src="https://github.com/user-attachments/assets/95ca430a-76bc-4a90-8b08-e02017bbcd3c" />
Second run\
<img width="1530" height="656" alt="image" src="https://github.com/user-attachments/assets/3a29408b-0908-47dc-b316-8045c1bc4870" />

**Question 12: Jenkins simple pipeline**\
Update the greeting in app.py and push\
cd /mnt/d/DevOps-Capstone/hello-app\
sed -i 's/v1/v2/' app.py\
git add app.py\
git commit -m "HD-6: Update greeting to v2"\
git push origin main\

#first build\
<img width="1917" height="971" alt="image" src="https://github.com/user-attachments/assets/32fbd0e1-b9af-4651-9c6c-0d99f335d3bd" />
#second build\
<img width="1908" height="962" alt="image" src="https://github.com/user-attachments/assets/07c00325-98b4-4e5e-83c0-efc21144fbe5" />
<img width="1911" height="967" alt="image" src="https://github.com/user-attachments/assets/87c7fc6d-9c10-4103-9f9a-7096f4675db7" />

