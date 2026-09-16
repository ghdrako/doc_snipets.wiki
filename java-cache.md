---
tags:
  - backend
  - java
  - jvm
---

# Java cache

* https://blog.devops.dev/easy-to-use-caffeine-cache-1-3db5861f6f39
* https://github.com/ben-manes/caffeine/wiki
* https://www.baeldung.com/guava-cache


#### Wykorzystanie biblioteki Caffeine

Wydajna implementacja cache.

Caffeine zapewnia kilka strategii (eviction policy):

* [warianty bazującą na czasie](https://github.com/ben-manes/caffeine/wiki/Eviction#time-based), co widzieliśmy m. in. poprzez expireAfterWrite(),
* metody [oparte o wielkość](https://github.com/ben-manes/caffeine/wiki/Eviction#size-based) i częstotliwość trafień w cache,
* bazujące na [referencjach](https://github.com/ben-manes/caffeine/wiki/Eviction#reference-based) (week reference),
* Pozwala na [powiadomienia](https://github.com/ben-manes/caffeine/wiki/Removal), gdy np. dany element zostanie z cache usunięty.
* Możliwe jest [propagowanie zapisów](https://github.com/ben-manes/caffeine/wiki/Writer) do zapisów do zewnętrznych repozytoriów.
* Dostępny jest mechanizm zbierania [statystyk](https://github.com/ben-manes/caffeine/wiki/Statistics).
* Pozwala na asynchroniczne [odświeżanie](https://github.com/ben-manes/caffeine/wiki/Refresh) cache poprzez refreshAfterWrite() ← tego nam brakuje w EhCache.

Strategię działania ustala się podczas tworzenia cache. Tu na przykład dla lib-iko-admin należałoby wskazać:
```
LoadingCache<Key, Val> graphs = Caffeine.newBuilder()
    .maximumSize(10_000)
    .refreshAfterWrite(1, TimeUnit.MINUTES)
    .build(key -> createVal(key));
```

Here we should understand a difference between expireAfter and refreshAfter. When the expired entry is requested, an execution blocks until the new value would have been calculated by the build Function.  But if the entry is eligible for the refreshing, then the cache would return an old value and asynchronously reload the value. https://www.baeldung.com/java-caching-caffeine#refreshing

#### Wykorzystanie biblioteki Guava

Jest wolniejsza i nie jest tak zoptymalizowana jak implementacja Caffeine. Wykorzystuje mniej wydajne algorytmy.