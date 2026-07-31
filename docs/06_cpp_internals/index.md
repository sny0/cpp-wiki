# 第6部: C++の内部的な仕組み

「書いたコードが、どうやって動く機械語になり、実行時に何が起きているのか」を扱う章です。UnityのC#では意識しなくてよかった層——だからこそUnity経験者のC++理解の穴になりやすい部分です。

## 読む順番

1. [main.cpp から CPU命令までの旅(全体像)](01_build_pipeline_journey.md) — **まずこれ。この章の地図**
2. [翻訳単位・ヘッダー・include・前方宣言・ODR](02_translation_units_and_headers.md)
3. [シンボル・名前修飾・リンケージ・ABI](03_symbols_and_linkage.md)
4. [オブジェクトファイル・実行ファイル・静的/動的ライブラリ・DLL](04_object_files_and_libraries.md)
5. [テンプレートの実体化と inline の実際](05_template_instantiation_and_inline.md)
6. [vtable・vptr・仮想関数呼び出し](06_vtable_and_virtual_calls.md)
7. [RTTI・dynamic_cast・例外処理の仕組み](07_exceptions_and_rtti_impl.md)
8. [メモリレイアウト・パディング・アラインメント・エンディアン](08_memory_layout.md)
9. [関数呼び出し・コールスタック・呼出規約・レジスタ](09_function_calls_and_cpu.md)
10. [キャッシュ・分岐予測・SIMD](10_cache_branch_simd.md)
11. [コンパイラ最適化・UBの影響・Debug/Release・ゼロコスト抽象化](11_optimization_and_ub.md)

仕上げに [演習](exercises.md)。

## この章の約束

- **標準の保証と典型実装を区別**します。「vtableで実装される」等は標準の要求ではなく主流実装(MSVC/GCC/Clang)の説明です(仮想関数の**意味**だけが標準で、**実装方法**は自由)
- 手元で確かめる道具: [Compiler Explorer (godbolt.org)](https://godbolt.org/) にコードを貼るとアセンブリが見えます。この章の内容はすべて自分の目で確認できます

---

[全体目次](../index.md) | 次: [main.cpp から CPU命令までの旅](01_build_pipeline_journey.md)
