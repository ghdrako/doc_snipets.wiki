![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/460c8ab1-7653-4fcb-83c0-ad629552b945)


![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/053538ea-66ef-4261-b104-d4d608d09812)

####  Changing the image for Pods in the Deployment results in a new ReplicaSet

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/c90071ef-6416-4b97-bf8a-377cf7e35a4e)


 A rollout strategy is defined in the Deployment spec:
![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/f1cac85e-c348-4233-82cd-de2f528ca857)

If you wanted to change the strategy to **recreate**, you would
change the type from rollingUpdate to Recreate and delete
the lines that start with rollingUpdate, maxSurge, and
maxUnavailable. A recreate strategy is good for many
Deployments because it offers the fastest rollout strategy, but  will be downtime.