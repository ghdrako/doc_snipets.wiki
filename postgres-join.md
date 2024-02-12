#### Nested Loop Join 
* no parallel-aware mode
#### Merge Join
#### hash join
Think of Hash Join as a kind of Nested Loop Join that builds its own index up front every time, which makes it good for joins against things you don't have an index for or joins against whole tables where sequential access beats random access. 
##### parallel hash join 11+
* https://www.enterprisedb.com/postgres-tutorials/parallel-hash-joins-postgresql-explained
* [Parallel Join Algorithms (Hashing)](https://www.youtube.com/watch?v=R_FhR1Qr3Vs&index=18&list=PLSE8ODhjZXjYgTIlqf4Dy9KQpQ7kn1Tl0) (or just [the slides](http://15721.courses.cs.cmu.edu/spring2017/slides/18-hashjoins.pdf))
```
enable_parallel_hash = [on|off]
```