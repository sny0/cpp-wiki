# 第5部: C++の言語機能

C++の言語機能を「構文」ではなく「**仕組みと目的**」から説明する章です。各ページに必ず、**C#との違い/Unity開発者が誤解しやすい点/ゲーム開発での使用例/メモリ上で起きること**を含めています。

コード例は原則 **C++20** です(検証環境: MinGW GCC 9.2、C++20部分サポート。concepts/rangesの例は構文レビューのみ — 各ページに明記)。

## 読む順番(前提の少ない順)

1. [値型と参照・ポインタ・参照](01_values_pointers_references.md) — **最重要。C#との世界観の違いの核心**
2. [const と const correctness](02_const_correctness.md)
3. [配列と文字列](03_arrays_and_strings.md)
4. [構造体・クラス・アクセス指定子](04_structs_and_classes.md)
5. [コンストラクタ・デストラクタ・コピー・ムーブ(Rule of Zero/Three/Five)](05_ctor_dtor_copy_move.md)
6. [RAII](06_raii.md) — **C++の設計思想の核**
7. [継承・仮想関数・抽象クラス・override/final](07_inheritance_and_virtual.md)
8. [関数オーバーロードと演算子オーバーロード](08_overloading.md)
9. [テンプレートと concepts](09_templates_and_concepts.md)
10. [ラムダ式・関数ポインタ・std::function](10_lambdas_and_functions.md)
11. [enum・enum class・namespace](11_enums_and_namespaces.md)
12. [例外](12_exceptions.md)
13. [auto・decltype・constexpr・consteval](13_auto_and_constexpr.md)
14. [static・inline・friend](14_static_inline_friend.md)
15. [キャスト](15_casts.md)
16. [スマートポインタ](16_smart_pointers.md)
17. [STLコンテナ・イテレータ・アルゴリズム・ranges](17_stl.md)
18. [未定義動作・実装定義・未規定動作](18_undefined_behavior.md)

仕上げに [演習](exercises.md)。

## C#経験者への注意(この章全体の前提)

- C++には**GCがない**。誰がいつメモリを解放するか(所有権)を常にコードで表現する
- C++の変数は既定で**値**(コピーされる実体)。C#のclassのような「参照の共有」はポインタ/参照で明示する
- C++は「間違ったコードはコンパイルエラー」とは限らず、**未定義動作**として静かに壊れることがある(→ [18](18_undefined_behavior.md))

---

[全体目次](../index.md) | 次: [値型と参照・ポインタ・参照](01_values_pointers_references.md)
