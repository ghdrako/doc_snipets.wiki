
Use Case | Description
-- | --
Data Processing / ETL | Listen and respond to ***Cloud Storage  events such as when a file is created, changed, or removed***. Process  images, perform video transcoding, validate and transform data, and  invoke any service on the Internet from your Cloud Function.
Webhooks | Via a simple ***HTTP trigger***, respond to events originating from 3rd party systems like GitHub, Slack, Stripe, or from anywhere that can send HTTP requests.
Lightweight APIs | Compose applications from lightweight, loosely coupled bits of logic  that are quick to build and that scale instantly. Your functions can be  event-driven or invoked directly over HTTP/S.
Mobile Backend | Use Google's mobile platform for app developers, Firebase,  and write your mobile backend in Cloud Functions. ***Listen and respond to  events from Firebase Analytics, Realtime Database, Authentication, and  Storage***.
IoT | Imagine tens or hundreds of thousands of devices streaming data into  Cloud Pub/Sub, thereby launching Cloud Functions to process, transform  and store data. Cloud Functions lets you do in a way that's completely  serverless.





When deploying a new function, you must specify 
* ```--trigger-topic```, 
* ```--trigger-bucket```, 
* ```--trigger-http```. 

When deploying an update to an existing function, the function keeps the existing trigger unless otherwise specified


```
index.js:
/**
* Background Cloud Function to be triggered by Pub/Sub.
* This function is exported by index.js, and executed when
* the trigger topic receives a message.
*
* @param {object} data The event payload.
* @param {object} context The event metadata.
*/
exports.helloWorld = (data, context) => {
const pubSubMessage = data;
const name = pubSubMessage.data
    ? Buffer.from(pubSubMessage.data, 'base64').toString() : "Hello World";
console.log(`My Cloud Function: ${name}`);
};

```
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