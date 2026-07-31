# 第7部: メモリと実行時

第6部が「コードがどう機械語になるか」なら、この章は「**実行中のメモリで何が起き、何が壊れるのか**」です。C#のGCが隠してくれていた世界を、寿命・所有権・バグのカタログ・アロケータ・GCとの比較の順で扱います。

## 読む順番

1. [記憶域期間とスコープ・寿命の違い](01_storage_duration_and_lifetime.md)
2. [所有権と借用](02_ownership_and_borrowing.md)
3. [メモリバグ図鑑(dangling・use-after-free・double free・leak・overflow)](03_memory_bugs.md)
4. [並行処理のバグ(data race・race condition・false sharing)](04_concurrency_bugs.md)
5. [キャッシュ局所性と AoS / SoA](05_cache_locality_aos_soa.md)
6. [placement new・allocator・memory pool・arena・fragmentation](06_allocators_and_pools.md)
7. [ガベージコレクションとの違い(C#管理ヒープ・UnityのGC Alloc)](07_gc_and_csharp_comparison.md)

仕上げに [演習](exercises.md)。

## 前提

- [値型と参照・ポインタ](../05_cpp_language/01_values_pointers_references.md)、[RAII](../05_cpp_language/06_raii.md)、[スマートポインタ](../05_cpp_language/16_smart_pointers.md)、[メモリレイアウト](../06_cpp_internals/08_memory_layout.md) を先に読むと繋がりが良いです。

---

[全体目次](../index.md) | 次: [記憶域期間とスコープ・寿命](01_storage_duration_and_lifetime.md)
