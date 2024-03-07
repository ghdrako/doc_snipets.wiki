* https://argo-cd.readthedocs.io/en/stable/
* https://collabnix.com/getting-started-with-argocd-on-docker-desktop/
* https://github.com/argoproj/argocd-example-apps
* https://argoproj.github.io/argo-workflows/argo-server-sso-argocd/

#### Architecture
* https://argo-cd.readthedocs.io/en/stable/operator-manual/architecture/

#### Docs
* https://argo-cd.readthedocs.io/en/stable/getting_started/
* https://argo-cd.readthedocs.io/en/stable/user-guide/application_sources/

#### Integration ADFS
* https://github.com/argoproj/argo-cd/issues/9579

#### CLI
* https://codefresh.io/learn/argo-cd/argo-cd-cli-commands-and-best-practices/

#### Wersje
* https://argo-cd.readthedocs.io/en/stable/operator-manual/installation/#supported-versions

Argo CD is a declarative, GitOps continuous delivery tool for Kubernetes. One of the core components of Argo CD is called application controller, which in practice observes continuously the running applications and compares the current application state against the desired target state, for which the source of
truth is a Git repository. The following uses cases are empowered with Argo CD:
• Automated deployment: After any Git commit action, or CI pipeline run and a manual sync
trigger, the Argo CD controller will push the desired state from the Git repository into the cluster
in an automated manner. This is achieved while using the Argo Events automation framework
(https://argoproj.github.io/argo-events/) or a manual user request.
• Observability: Argo CD offers a UI, CLI, and Argo CD Notifications engine (https://
argocd-notifications.readthedocs.io/en/stable/) with which we can
identify whether the state of the application state is in sync with the desired state in Git.
• Multi-tenancy: The ability to manage and deploy to multiple clusters with Role Based Access
Control (RBAC) policies for authorization.
The Argo project is a family of many tools, as you saw previously, which includes the following:
* Argo CD (https://argoproj.github.io/cd )
* Argo Rollouts (https://argoproj.github.io/rollouts)
* Argo Events (https://argoproj.github.io/events)
* Argo Workflows (https://argoproj.github.io/workflows)
All of them are components are complementary to each other which form some of the great GitOps and DevOps cultures and practices.

##### Argo CD reconciliation
Argo CD, as described previously, has a duty to match the desired state described in a Git repository
with the live state in the cluster and deliver it in the environment of our preference. This is called
reconciliation, and Argo CD is in a reconciling loop from the Git repository to Kubernetes.

Argo CD watches the Git repository  and compares them with the desired state in the cluster, which is
called **sync status**.
If Argo CD identifies any differences, then the templated files will be applied with
`kubectl apply` and change accordingly the Kubernetes desired state, which can be automated
or done manually. Also, Argo CD watches the live Kubernetes objects and compares them to the
Kubernetes desired state, which is called the health status of the application.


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

