### Pub/Sub Concepts
* Publishers
* Message attributes
Optional pieces of information that the publisher may send along
with the actual message to the topic and subscribers. A message attribute is a key-value
pair. Developers can also use custom attributes when publishing messages.

Important note
If a message itself has no data then it must contain a message attribute (either a
message attribute or non-empty data is required for a message to be published).

* Topics
* Subscriptions

There are two ways in which a subscriber can receive messages from the subscription.
First, the service can **push** the message to the subscriber, known as the **push method**.
Second, the subscriber application can **pull** the message from Cloud Pub/Sub (that is,
from the subscription itself). Finally, a pull subscription acknowledgment is in the form
of receiving a HTTP 200 status, unlike with a pull model, where subscribers need to
acknowledge them explicitly.

### Pub/Sub model – fan-in and fan-out
* fan-in design - When multiple message sources or publishers send messages to a single consumer or subscriber
* fan-out desig -  single publisher sends messages to multiple subscribers

Client library  eight available options (Python, C++, C#, Go, Java, Node.js, PHP, and Ruby).

Cloud Pub/Sub has a maximum message size of 10 megabytes (MB) with no upper limit on maximum delivery rate

```
gcloud services enable pubsub.googleapis.com
```

```
gcloud pubsub topics create myTopic
gcloud pubsub topics list
gcloud pubsub topics delete Test1
```

```
gcloud  pubsub subscriptions create --topic myTopic mySubscription
gcloud pubsub topics list-subscriptions myTopic
gcloud pubsub subscriptions delete Test1
```

```
gcloud pubsub topics publish myTopic --message "Hello"
gcloud pubsub subscriptions pull mySubscription --auto-ack


```
Using the pull command without any flags will output only one message, even if you are subscribed to a topic that has more held in it.
    Once an individual message has been outputted from a particular subscription-based pull command, you cannot access that message again with the pull command.

```
gcloud pubsub topics publish myTopic --message "Publisher is starting to get the hang of Pub/Sub"
gcloud pubsub topics publish myTopic --message "Publisher wonders if all messages will be pulled"
gcloud pubsub topics publish myTopic --message "Publisher will have to test to find out"

gcloud pubsub subscriptions pull mySubscription --auto-ack --limit=3
```
* ```--auto-ack``` part of the pull command is a flag that has been formatting your messages into the neat boxes that you see your pulled messages in.

* ```limit``` is another flag that sets an upper limit on the number of messages to pull.

```
gcloud pubsub topics add-iam-policy-binding iot-topic \
--member=serviceAccount:cloud-iot@system.gserviceaccount.com --role='roles/pubsub.publisher'
```


### Schemas
A schema is a format that the message [data](https://cloud.google.com/pubsub/docs/reference/rpc/google.pubsub.v1#google.pubsub.v1.PubsubMessage.FIELDS.bytes.google.pubsub.v1.PubsubMessage.data) field must follow, creating a contract between publisher and subscriber that Pub/Sub will enforce. They also facilitate inter-team consumption of data streams in your organization by creating a central authority for message types and permissions.

A Pub/Sub schema defines the names and data types of fields in a message's data field. You can create schemas as standalone versioned resources, associate schemas with multiple Pub/Sub topics, and use them to validate the structure of published messages.
```
gcloud pubsub schemas create SCHEMA_ID \
        --type=SCHEMA_TYPE \
        --definition=SCHEMA_DEFINITION
```
Schema types

You can create a schema using the following frameworks:
    * [Apache Avro](https://avro.apache.org/docs/current/spec.html#schemas)
    * [Protocol Buffer](https://developers.google.com/protocol-buffers/docs/overview)


```
#Avro
{
 "type" : "record",
 "name" : "Avro",
 "fields" : [
   {
     "name" : "StringField",
     "type" : "string"
   },
   {
     "name" : "FloatField",
     "type" : "float"
   },
   {
     "name" : "BooleanField",
     "type" : "boolean"
   },
 ]
}
```
```
# Protocol Buffer
syntax = "proto3";
message ProtocolBuffer {
  string string_field = 1;
  float float_field = 2;
  bool boolean_field = 3;
}
```

```
gcloud pubsub schemas describe SCHEMA_NAME # Getting schema details
gcloud pubsub schemas list # Listing schemas
gcloud pubsub schemas delete SCHEMA_NAME # Deleting schemas
```

```
# Validating message schemas
gcloud pubsub schemas validate-message \
        --type=SCHEMA_TYPE \
        --definition=SCHEMA_DEFINITION \
        --message-encoding=MESSAGE_ENCODING \
        --message=MESSAGE
# validate a message against an existing schema
gcloud pubsub schemas validate-message \
        --message-encoding=MESSAGE_ENCODING \
        --message=MESSAGE \
        --schema-name=SCHEMA_NAME
```

