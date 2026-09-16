---
tags:
  - backend
  - java
  - jvm
---

# Java collection framework jcf

![obraz](https://github.com/ghdrako/doc_snipets/assets/5157184/1d79538b-b6a2-47a6-85c6-09f593b3e516)
 The root classes are _java.util.Collection_ and _java.util.Map_. While maps do contain collection-view operations, which enable them to be manipulated as collections, from a technical point of view, maps are not collections in Java.

The interface _java.util.Collection_ is not implemented directly, rather Java has implementations of its sub interfaces. This interface is typically used to pass collections around and manipulate them with max degree of generality.

#### Insert elements into a collection
 _java.util.Collection_ permits us to insert elements in these ways:
* _boolean add(Element e)_ adds a new element E and ensures collection contains the specified element. So it returns either true or false depending if this collection changed as a result of the call.
* _boolean addAll(Collection c)_ inserts all elements from collection C to the collection. Note, that this method also returns boolean value, which stands true if this collection changed as a result of the call

Note, that both of these methods are defined as optional. methods From a technical point of view, that concrete implementations are permitted to not perform one or more of these operations (in such cases they throw _UnsupportedOperationException_ when such operation is performed).

