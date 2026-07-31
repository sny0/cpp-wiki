# 第9部: Unity/C#との対応

C++の各概念を、Unity/C#経験者の既存知識に**対応づけて**理解する章です。合言葉は「**似ているが同じではない**」——対応表の「≒」の裏にある差分こそが、C++で事故る場所です。

## ページ一覧

1. [デストラクタと Dispose / RAII と using](01_destructor_dispose_raii_using.md)
2. [ポインタと参照型 / 値セマンティクスと class・struct](02_pointers_references_value_semantics.md)
3. [テンプレートとジェネリック](03_templates_vs_generics.md)
4. [仮想関数と virtual/override / コンパイル時多態と実行時多態](04_virtual_and_polymorphism.md)
5. [関数ポインタと delegate / Observer と event](05_delegates_events_function_pointers.md)
6. [ヘッダー分割と Assembly Definition](06_headers_vs_asmdef.md)
7. [ネイティブビルドと IL2CPP](07_il2cpp.md)
8. [手動メモリ管理と GC](08_memory_management_vs_gc.md)
9. [C++例外と C#例外](09_exceptions_comparison.md)

仕上げに [演習](exercises.md)。

## 対応表(この章の地図)

| C#/Unity | C++ | 対応の質 |
|---|---|---|
| class(参照型) | クラス+ポインタ/参照(自分で選ぶ) | 要注意(既定が逆) |
| struct(値型) | クラス/構造体の値使用 | 近い |
| using / IDisposable | RAII / デストラクタ | C++の方が強い |
| ジェネリック | テンプレート | 見た目だけ似ている |
| delegate / event | 関数ポインタ+std::function+自作リスト | C#の方が言語サポート厚い |
| Assembly Definition | ヘッダー+ライブラリ分割 | 目的は同じ、仕組みは別物 |
| GC | 所有権+スマートポインタ | 哲学が異なる |
| 例外(常用) | 例外(選択制) | 文化が異なる |

---

[全体目次](../index.md) | 次: [デストラクタとDispose / RAIIとusing](01_destructor_dispose_raii_using.md)
