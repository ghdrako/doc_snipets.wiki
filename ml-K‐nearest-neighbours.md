### K-nearest neighbours
Algorytm k-najblizszych sąsiadów klasyfikuje cechy na podstawie ich odległosci od okreslonej liczby  k próbek treningowych. Nalezy do algorytmów odległosciowych ponieważ nie uczy sie tylko na podstawie tego parametru. Przyjmuje sie w nim załozenie, ze miara odległości jest wystarczajaca do wnioskowania. Nie sa przyjmowane zadne inne załozenia dotyczace wartosci i rozkladu danych. Najtrudniesza kwestia jest dobór włascwej wartosci k

Strengths | Weaknesses
----------- | ------------------
Simple and effective | Does not produce a model, limiting the ability to understand how the features are related to the class
Makes no assumptions about the underlying data distribution | Requires selection of an appropriate k
Fast training phase | Nominal features and missing data require additional processing

#### Measuring similarity with distance
Locating the tomato’s nearest neighbors requires a distance function, which is a formula that 
measures the similarity between two instances.
There are many ways to calculate distance. The choice of distance function may impact the model’s 
performance substantially, although it is difficult to know which to use except by comparing them 
directly on the desired learning task. Traditionally, the k-NN algorithm uses Euclidean distance, 
which is the distance one would measure if it were possible to use a ruler to connect two points. 
Euclidean distance is measured “as the crow flies,” which implies the shortest direct route.

Another common distance measure is Manhattan distance, which is based on the 
paths a pedestrian would take by walking city blocks.

Euclidean distance is specified by the following formula, where p and q are the examples to be 
compared, each having n features. The term p1 refers to the value of the first feature of example 
p, while q1 refers to the value of the first feature of example q:
dist(𝑝𝑝𝑝 𝑝𝑝) = √(𝑝𝑝1 − 𝑝𝑝1)2 + (𝑝𝑝2 − 𝑝𝑝2)2+. . . +(𝑝𝑝𝑛𝑛 − 𝑝𝑝𝑛𝑛)2 
The distance formula involves comparing the values of each example’s features. 


