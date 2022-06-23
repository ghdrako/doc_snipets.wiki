When deploying a new function, you must specify 
* ```--trigger-topic```, 
* ```--trigger-bucket```, 
* ```--trigger-http```. 

When deploying an update to an existing function, the function keeps the existing trigger unless otherwise specified

```
gcloud functions deploy helloWorld \
  --stage-bucket [BUCKET_NAME] \
  --trigger-topic hello_world \
  --runtime nodejs8
```

```
gcloud functions describe helloWorld
```
Test function
```
DATA=$(printf 'Hello World!'|base64) && gcloud functions call helloWorld --data '{"data":"'$DATA'"}'
```
The cloud tool returns the execution ID for the function, which means a message has been written in the log.

View logs or go Logging > Logs Explorer
```
gcloud functions logs read helloWorld
```