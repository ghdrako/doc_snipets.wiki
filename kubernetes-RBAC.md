Role-based access control (RBAC) is a method of regulating access to computer or network resources based on the roles of individual users within your organization.

### Role and ClusterRole
A **Role** always sets permissions within a particular [namespace](https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces); when you create a Role, you have to specify the **namespace** it belongs in.

```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  namespace: default
  name: pod-reader
rules:
- apiGroups: [""] # "" indicates the core API group
  resources: ["pods"]
  verbs: ["get", "watch", "list"]
```


**ClusterRole**, by contrast, is a **non-namespaced resource**. The resources have different names (Role and ClusterRole) because a Kubernetes object always has to be either **namespaced** or **not namespaced**; it can't be both.

```
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  # "namespace" omitted since ClusterRoles are not namespaced
  name: secret-reader
rules:
- apiGroups: [""]
  #
  # at the HTTP level, the name of the resource for accessing Secret
  # objects is "secrets"
  resources: ["secrets"]
  verbs: ["get", "watch", "list"]
```

### RoleBinding and ClusterRoleBinding

#### Referring to resources

#### Referring to subjects
#### Aggregated ClusterRoles