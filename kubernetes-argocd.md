* https://argo-cd.readthedocs.io/en/stable/
* https://collabnix.com/getting-started-with-argocd-on-docker-desktop/
* https://github.com/argoproj/argocd-example-apps
* https://argoproj.github.io/argo-workflows/argo-server-sso-argocd/

#### Architecture
* https://argo-cd.readthedocs.io/en/stable/operator-manual/architecture/

#### Docs
* https://argo-cd.readthedocs.io/en/stable/getting_started/
* https://argo-cd.readthedocs.io/en/stable/user-guide/application_sources/

#### Wersje
* https://argo-cd.readthedocs.io/en/stable/operator-manual/installation/#supported-versions


Argo GUI - trzeba autoryzacje dorobic  - DEX  Okta with SAML  z id  OIDC identity provider typu keyclock
Argo Notify

kubectl get argoapplication argoconfig

#### Integracja z Vaultem
https://argocd-vault-plugin.readthedocs.io/en/stable/


#### ArgoCD Application concept:
* The Aplication connect to  source (Git repository) to create K8 object in destination
* The Aplication source doesn't define how to provide the application
  * YAML manifest file,helm harts, and Kustomize overlaysare all supported
* The Aplication defines in which K8 cluster and in which Namespace the K8 objects should be created 
### Application Sync and Healt Status
* Argo CD aplication sync status uses ``kubectl diff`` to verify that the aplication desired statein the Git source repo meets the curren t state of the running Kubernetes objects
* The healt status summarizes if the application meets its requiments
* The aggregated application status as show by ``argocd apps list`` indicates the current state of entire application: if only one component is degraded , the entire application is degraded
#### Projects
* **Project** provides logical gruping of aplication where teams witin organization are isolated from each other by fine tuned access control
* The purpose of projects is to provide security and isolate teams from each other
* It restricts witch K8objects may be created by by an application

#### Phrases:
* Retrive resource manifest done by argocd-repo-server
* Detect and fix deviation done by argocd-application-controller
* Present the result to the end user done by argocd-server 


#### Install
```
kubectl create namespace argocd
kubctl apply -n argocd -f https:/raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl get all -n argocd
# download argocd binary https:/github.com/argoproj/argo-cd/releases/
sudo mv "/Downloads/argocd-linux-amd64 /usr/local/bin/argocd
```

#### Accessing
```
$ kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="(.data.password)"| base64 -d; echo
$ kubectl port-forward svc/argocd-server -n argocd 8080:443
# in browser: localhost:8080
$ argocd login localhost:8080
username: admin
password: as printed above
$ argocd account update-password
```
#### Synchronizing application
```
argocd app create kube-app -repo \
https:/github.com/sandervanvugt/kube-app -path. -dest-server \
https:/kubernetes.default.svc -dest-namespace default
argocd app get kube-app
argocd app list
argocd app sync kube-app
kubectl get all
```
#### Modifing repo
```
argocd app diff kube-app --refresh  # show changes in repo
argocd app get kube-app             # show status  Sync Status: Out of Sync
argocd app sync kube-app
kubectl get deploy sampleginex -o yaml|less # show synch deployment
```
#### Web Interface
* Argo CD comes with a web interface
* This interface can be accessed on the Argo CD port that is exposed
* For easy access, use ``kubectl port-foward`` to define a port on the kubect client machine
* Alternatively, use the Nodeport Service type to define a port on the cluster nodes

