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


##### fn
* https://doc.rust-lang.org/std/primitive.fn.html
nie jest slowem kluczowym, jest function pointerem ale i typem. Rust posiada mozliwosc przekazywania funkcji i zwracania. Tworzenie funkcji w runtime.


### libs
Cargo.toml w katalogu biblioteki:
```
[package]
name = "my_libs"
version = "0.1.0"
edition = "2024"

[lib]
path = "my_libs.rs"

```
Uzycie w Cargo.toml aplikacji:

```
[dependencies]
my_libs = { path = "./libs" }
tokio = { version = "1.0", features = ["full"] }
```

```
version = "*"  - dowolana wersja biblioteki
```
```
#includemain(no_std) - nie includj biblioteki standardowej dla embeded  
```


#### println
* https://doc.rust-lang.org/std/macro.println.html
makro

#### mylibs to modul biblioteka

my_libs.rs
```
pub mod add;
pub mod sub;
```
add.rs
```
pub fn add(a: i32, b: i32) -> i32 {
    a + b
}

// Test with built-in test framework
// Run with: cargo test -p my_libs
//           cargo test --doc -p my_libs
#[cfg(test)]
mod tests {
    use super::*;  // super czyli z modulu nadrzednego bo moduly mozna zagniezdzac. Nie nalezy nadmiernie zagniezdzac moduly

    #[test]
    fn test_add() {
        assert_eq!(add(34, 35), 69);
    }

    #[test]
    fn test_add_neg() {
        assert_ne!(add(34, 35), 2137);
    }

    #[test]
    fn test_wrong() {
        assert_eq!(add(34, 35), -123);
    }
}
```

RUST_BACTRACE=1; cargo test -p my_libs    -pokazuje szczewgolowe inforacje - sprawdzic skladnie

doc testy
```
// Defining doc-test

/// Substraction - substract two numbers!
///
/// This function takes two arguments and substracts them from each other.
/// Code blocks start with tripe backquotes and have implicit
/// 'fn main()' inside and 'extern crate <createname>'.
/// So, for our example that will be 'my_libs' (look at Cargo.toml)
///
/// ```
/// let result = my_libs::sub::substract(35, 34);     <--- testy corner casy jak to dziala
/// assert_eq!(result, 1);
/// ```
///
pub fn substract(a: i32, b: i32) -> i32 {
    a - b
}
```

```
cargo test --doc -p my_libs
```

#### Iterferencja typow - jest w stanie wywnioskowac typ primityvwe_types.rs
```
let mut result = add(34, 35);

let x = 1234;

let y: i32 = 1234;  //integer
let z: u32 = 1234;  //unsign integer
```

```
cargo run --bin primitive_types
```
```
rustc --explain E0277
```

Funkcja pomocnicza do wypisania typu
```
fn print_type<T>(_: &T) {
    println!("{}", type_name::<T>());
}
```
* typy i8,i16,i32,i64,i128
* typy u8,u16,u32,u64,u128
* zmienopozycyjne f32,f64 

jakie defaultowe wartosci przypisuje

Stringi formatujace
```
    println!("robot_check: {}", robot_check);
    println!("robot_check: {:.20}", robot_check);   --20 miejsc po przecinku
```
##### Typy znakowe
kodowane jako utf8 4bajty

##### bool type standard

##### unit type typ jednostkowy
```
let unit = ();
```
funkcja ktora nie zwraca niczego zwraca unit type


Dopisanie typu do wartosci
```
let elem = 5.0f32; -- kolejny sposob definiowana typow let f32 elem = 5.0;
ptzydatne dla tego ponizej
let elem = {
if x<2 {
5.0f32
} else {
6.0f64
}
}
```
#### vector odpowiednik listy w pythoniew
* przypomina std vector z c++
* https://doc.rust-lang.org/std/vec/struct.Vec.html
```
           ptr      len  capacity
       +--------+--------+--------+
       | 0x0123 |      2 |      4 |
       +--------+--------+--------+
            |
            v
Heap   +--------+--------+--------+--------+
       |    'a' |    'b' | uninit | uninit |
       +--------+--------+--------+--------+
```


```
let elem = 5.0f32;
let mut vec = Vec::new();  // Empty vector (growable array)
vec.push(elem); // Try commenting this line
println!("{:?}", vec);
println!("{:?}", vec_as_ptr);
```
dodajac pierwszy element definjujemy typ vectora
dane vectora londuja na heap
```
cargo run --bin types_continued
```
```
 println!("{}", vec);
   |               --   ^^^ `Vec<f32>` cannot be formatted with the default formatter
   |               |
   |               required by this formatting parameter
   |
   = help: the trait `std::fmt::Display` is not implemented for `Vec<f32>`
```

#### shadowing 
wykorzystywanie tej samej nazwy a nie aliasowanie czy nadpisywanie
```
 // Shadowing
    let some_variable = 1;

    {
        println!("{}", some_variable);

        let some_variable = "abc";

        println!("{:?}", some_variable);
    }
    println!("{:?}", some_variable);

    let some_variable = 3;

    println!("{:?}", some_variable);
```

#### Aliasing
* okreslanie czesci pamiecie jako inna nazwa
* dla typow prymitywnych jest to kopia


* wiele mutowalnych borowo i nic wiecej
* albo jeden mutowalny


W rust mamy zmienna jezeli sa jakies dane to tzw barrow - pozyczenie czyli jakas zmienna moze byc niemutowalnie pozyczana ile razy chcemy
Ale jesli mamy choc jedno takie pozyczenie to niemozemy stworzyc pozyczenia mutowalnego
```
// Aliasing
// 1. Data can be immutably borrowed any number of times, but while that
// 1a. It cannot be mutably borrowed.
// 2. Only ONE mutable borrow is allowed at a time.
// Original value can be borrowed again
```


* barrow checker


#### unsafe
```
unsafe {

}
wewnatrz barow checket nie dziala



DMA - hardware - pisanie do pamieci bezposrednio to unsafe
```
let mut point = Point {x: 0, y: 1, z: 2};

let borrowed_point = &point;
let another_borrow = &point;

println!("Point has coordinates --> {} {} {}", borrowed_point.x, another_borrow.y, point.z);
```

```
 let mut point = Point {x: 0, y: 1, z: 2};

    let borrowed_point = &point;
    let another_borrow = &point;

    println!("Point has coordinates --> {} {} {}", borrowed_point.x, another_borrow.y, point.z);

    //let mutable_borrow = &mut point; // Uncomment

    println!("Point has coordinates --> {} {} {}", borrowed_point.x, another_borrow.y, point.z);

    let mutable_borrow = &mut point;
```

* to pierwsze mutowane zakomentowane nie mozemy zrobic bo po tym uzywamy pozyczonej wartosci println!("Point has coordinates --> {} {} {}", borrowed_point.x, another_borrow.y, point.z);
* to drugie mutowane bo pozyczona zmienna niemutowalnie juz nie jest wykorzystywana i kompilator o tym wie i pozwala mutowalna zrobic


#### Rzutowanie
* https://doc.rust-lang.org/std/keyword.as.html
* https://doc.rust-lang.org/reference/
* as to slowo kluczowe
* Nie ma inplicit casting jak w C
```
 // Casting
    let decimal = 21.37_f32;

    // let integer: u8 = decimal; // NO IMPLICIT CASTING!
    // Uncomment ^

    let integer = decimal as u8;

    println!("Casting: {} -> {}", decimal, integer);

    println!("1000 as u16: {}", 1000 as u16);
    println!("1000 as u8:  {}", 1000 as u8); // Check "allow" attribute // Comment to see what
                                             // happens
    println!("-1 as u8:    {}", (-1i8) as u8);
```
```
Casting: 21.37 -> 21
1000 as u16: 1000
1000 as u8:  232   - zwrocil reszte
-1 as u8:    255
```

#### przypisanie z expresion - blok kodu
```
let zmienna = {

}
```
wyrazenia czyli rvalue ktore zwroci i przypisze do zmiennej lvalue


void w C typem ktory nic nie zawiera a w rust jest unit type ktory zawiera jedna wartosc ale czysty abstrac

#### Typy zlozone
* struktury
* kolekcje krotki(tuple),listy

Idiom wyswietla typ jak nie jestesmy pewni jaki jest
```
print_type(&some_tuple_1);   
```

Idiom `_` zignoruj
```
(_,_,trzeci) = funkcja_zwrac_trzy_wartosci();
```

wypisywane zagniezdzone `:?`
```
println!("{:?}", tablica);
```
#### Tablice
* https://doc.rust-lang.org/std/primitive.array.html
* typ prymitywny
```
let tablica: [u8; 4] = [0xCA, 0xFE, 0xBA, 0xBE];
    print_type(&tablica);
    println!("{:?}", tablica);
    
    println!("{}", tablica[2]);
    println!("{}", tablica[3]);
```
```
[u8; 4]
[202, 254, 186, 190]
186
190
```

##### iter
```
 print!("0x");
    for val in tablica.iter() {
        print!("{:X}", val);
    }
    println!();
```
na iteratorze jest metoda next ktora zwraca typ optional
```
let zeros_array: [u8; 256] = [0; 256];
println!("{:?}", zeros_array);
println!("Size of zeros_array: {}", size_of_val(&zeros_array));
println!("Length of zeros_array: {}", zeros_array.len());
```

defaultowo rust uzywa  int32 ale float64

w adresacji 64 bit wykorzystywane jest 48 bitow. I tak javascript uzywa tylko 48 i gdy bedzie wykorzystywac wszystkie to javascript przestanie dzialac

```
let zeros_array: [u8; 256] = [0; 256];  //wpisz 256 razy zero
    println!("{:?}", zeros_array);
    println!("Size of zeros_array: {}", size_of_val(&zeros_array));
    println!("Length of zeros_array: {}", zeros_array.len());
```

Niezainicjowana tablice da ale jako unsafe
```
unsafe  {
let buff_zero=[u128;4]; 4 wartosci u128
}
```

#### Slice
w python,go i jest tez cos w c++
w c++ jest manifest memory safety w c++ - presja rust-a

```
 // Panic example - also RUST_BACKTRACE
    let x = vec![1, 2, 3];
    let _ = &x[4..4];
```

Makro vec![1, 2, 3] makro kture pushuje wartosc zamiast  Vec::new()

### Stringi
* stringi maja wspaznik i alokowane na heap. Lifetime aby byl statyczny musi byc na heapie a zmiennna  to fat pointer do tego miejsca
* rustowe stringi to nie null terminated stringi - wskaznik na poczatek i dlugosc
```
let y: &str = "Hello!";

let mut something = "Hello!";
something = "Żółć!";
```

* https://doc.rust-lang.org/std/keyword.unsafe.html
```
let s = unsafe {
        // First, we build a &[u8]...
        let slice = slice::from_raw_parts(story.as_ptr(), story.len());

        // ... and then convert that slice into a string slice
        str::from_utf8(slice)
    };
```
#### Trait Size
* https://doc.rust-lang.org/std/marker/trait.Sized.html
