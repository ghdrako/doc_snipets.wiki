Cloud Functions uses containers to set an isolated environment for your function. These are called Cloud Functions instances. If multiple functions are
executed in parallel, multiple instances are created.

Cloud Functions characteristics
* Serverless - underlying infrastructure is abstracted from the end user.
* Event-driven
* Stateless - do not store state nor data
* Autoscaling

Runtime environments
* Node.js 10, 12, and 14
* Python 3.7, 3.8, and 3.9
* Go 1.11 and 1.13
* Java 11
* .NET Core 3.1
* Ruby 2.6 and 2.7
* PHP 7.4

Each function is single-threaded and is run in an isolated environment with the intended context.

When you define a function, you can also define the requirements or dependencies file in which you state which modules or libraries your function is dependent on. Libraries will be loaded when your function is executed. This causes delays in terms of execution. 

### There are two types of Cloud Functions: 
* **HTTP functions** - invoked by HTTP(S) requests. The ```POST, PUT, GET, DELETE,``` and ```OPTIONS``` HTTP methods are accepted. Arguments can be provided to the function using the request body. The invocation can be defined as synchronous as it can return a response that's been
constructed within the function. Cloud Functions handles HTTP requests using common frameworks. For Node.js, this is Express 4.16.3, for Python, this is Flask 1.0.2, and for Go, this is the standard http.HadlerFunc interface.
* **background functions** -  are invoked by events such as changes in the Cloud Storage bucket, messages in the Cloud Pub/Sup topic, or one of the supported Firebase events

### Events
Events can be defined as things happening in or outside the GCP environment. When
they occur, you might want certain actions to be triggered.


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