Documentation
* * https://doc.rust-lang.org/reference/

Online books
* https://doc.rust-lang.org/book/
* https://effective-rust.com/

Video tutorials
* https://www.youtube.com/c/JonGjengset

Blogs
* https://www.scotto.me/blog/rust-101/
* https://google.github.io/comprehensive-rust/
* https://rustfordata.com/

* https://darkcoding.net/software/a-very-small-rust-binary-indeed/

* https://www.sheshbabu.com/posts/rust-error-handling/
* https://www.sheshbabu.com/posts/rust-module-system/

#### learning excercise
* [https://github.com/rust-lang/rustlings](https://github.com/rust-lang/rustlings)
* https://rust-exercises.com/
* https://anssipiirainen.com/post/learning-rust/
* https://github.com/LukeMathWalker

#### Library 
* nom - rust parser - https://github.com/rust-bakery/nom
* https://iximiuz.com/en/posts/rust-writing-parsers-with-nom/




#### Rust
* DARPA converter C na Rust
* Rust in Linux Kernel - wojna o formatowanie include w jednej linijce
* Garbage Collector - micro freezy np java minecraft zaleznie od ramu moze byc agresywniejszy
* C problemy seg fault wiszace wskazniki dungling pointer
* Memory safety
* Zero-Cost Abstraction - dostep od abstrakcji wysokiego poziomu do poziomu hardware wiec tez do systemow embeded. Mozna odrzucic biblioteke standardowa i pisac w stm32
* Thread safety - ownership model - data race, zaglodzenia watkow
* Performance
* od 2015
```
rustc --version
cargo --version
```
* https://doc.rust-lang.org/book/
* https://doc.rust-lang.org/cargo/
* https://rust-lang.org/ - oficjalna strona
* https://doc.rust-lang.org/std/ - biblioteka standardowa
* https://doc.rust-lang.org/nomicon/intro.html - Rustonomicon - unsafe Rust
* https://doc.rust-lang.org/rust-by-example/ - Zestaw informacji dla poszczególnych elementów języka, dokumentacja z przykładami
* rustc - kompilator → https://doc.rust-lang.org/rustc/
* cargo - manager pakietów → https://doc.rust-lang.org/cargo/
* rust-lang.orgrust-lang.org
* [Rust Programming Language](https://rust-lang.org/) A language empowering everyone to build reliable and efficient software. doc.rust-lang.orgdoc.rust-lang.org
* [std - Rust](https://doc.rust-lang.org/std/) The Rust Standard Library
* doc.rust-lang.orgdoc.rust-lang.org
* [Introduction - The Rustonomicon](https://doc.rust-lang.org/nomicon/intro.html) The Dark Arts of Advanced and Unsafe Rust Programming
doc.rust-lang.orgdoc.rust-lang.org
* [Introduction - Rust By Example](https://doc.rust-lang.org/rust-by-example/) Rust by Example (RBE) is a collection of runnable examples that illustrate various Rust concepts and standard libraries.  Bardzo dobry material !!!

Stacjait
* https://github.com/ragnarlodbrok1992/rust-szkolenie-2025


Cargo.toml
Edytion =2025  - wersja jezyka

* https://crates.io/crates/tokio - aynchroniczne operacjie i/O
* https://crates.io/
* https://lib.rs/ - z machine learning mathematic numeric np tch-rs dla pytorch


Cargo.lock - nie modyfikujemy

```
cargo run  - kompiluje i uruchamia od razu -- odpalanie binarki
cargo run hello_world -- podajemy nawe binarki zdefiniowanej w Cargo.toml
```
```
cargo run hello_world
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.05s   <-- profil
     Running `target\debug\hello_world.exe hello_world`
Hello, world!
Result of addition is: 69
```
