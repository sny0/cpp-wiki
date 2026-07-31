# 学習ロードマップ

自分の目的に合ったルートを選んでください。どのルートも「全部読む」必要はありません。各ページは独立して読めるように書かれており、未説明の用語には[用語集](glossary.md)やリンク先ページへの参照があります。

## ルート0: まず全員に勧める最短コース(約10ページ)

「設計もC++もまだ自信がない」状態から、このWiki全体の見取り図を作るためのコースです。

1. [設計とは何を決める行為なのか](01_design_basics/01_what_is_design.md)
2. [凝集度と結合度](01_design_basics/03_cohesion_and_coupling.md)
3. [継承・委譲・コンポジション](01_design_basics/06_inheritance_delegation_composition.md)
4. [SRP: 単一責任の原則](02_solid/srp.md)
5. [Observer](03_design_patterns/observer.md)(Unityのeventの正体)
6. [State](03_design_patterns/state.md)(ゲームで最頻出)
7. [値型と参照・ポインタ・参照](05_cpp_language/01_values_pointers_references.md)
8. [RAII](05_cpp_language/06_raii.md)
9. [main.cpp から CPU命令までの旅](06_cpp_internals/01_build_pipeline_journey.md)
10. [ケーススタディ: 武器切り替え](11_case_studies/02_weapon_switching.md)

## ルート1: 初心者向け(設計もC++も基礎から)

順番に読むと、前のページの知識だけで次が読めるように並べています。

1. 第1部を順番に: [設計とは](01_design_basics/01_what_is_design.md) → [責務](01_design_basics/02_responsibility_and_separation.md) → [凝集度と結合度](01_design_basics/03_cohesion_and_coupling.md) → [依存](01_design_basics/04_dependency.md) → [抽象化](01_design_basics/05_abstraction_encapsulation.md) → [継承とコンポジション](01_design_basics/06_inheritance_delegation_composition.md) → [ポリモーフィズム](01_design_basics/07_polymorphism_interface.md) → [品質特性](01_design_basics/08_quality_attributes.md) → [YAGNI/KISS/DRY](01_design_basics/09_yagni_kiss_dry.md) → [技術的負債](01_design_basics/10_tech_debt_and_refactoring.md)
2. [第1部演習](01_design_basics/exercises.md) を解く
3. 第2部 SOLID を [SRP](02_solid/srp.md) から順に
4. 第3部は全部ではなく、まず [Observer](03_design_patterns/observer.md) / [State](03_design_patterns/state.md) / [Strategy](03_design_patterns/strategy.md) / [Command](03_design_patterns/command.md) / [Factory Method](03_design_patterns/factory_method.md) / [Singleton](03_design_patterns/singleton.md) の6つ
5. 第5部を 01 から順に(1日1〜2ページ)
6. 第11部のケーススタディを2〜3題読み、[判断ガイド](12_decision_guides/index.md)で締める

## ルート2: Unity経験者向けC++ルート

「C#は書けるがC++が分からない」人向け。C#との対比を軸に進みます。

1. [ポインタと参照型 / 値セマンティクス](09_unity_and_csharp/02_pointers_references_value_semantics.md) — C#のclass/structとの対応から入る
2. [値型と参照・ポインタ・参照](05_cpp_language/01_values_pointers_references.md)
3. [コンストラクタ・デストラクタ・コピー・ムーブ](05_cpp_language/05_ctor_dtor_copy_move.md)
4. [RAII](05_cpp_language/06_raii.md) → [デストラクタとDispose / RAIIとusing](09_unity_and_csharp/01_destructor_dispose_raii_using.md)
5. [スマートポインタ](05_cpp_language/16_smart_pointers.md) → [所有権と借用](07_memory_and_runtime/02_ownership_and_borrowing.md)
6. [継承・仮想関数](05_cpp_language/07_inheritance_and_virtual.md) → [仮想関数とvirtual/override](09_unity_and_csharp/04_virtual_and_polymorphism.md)
7. [テンプレートとconcepts](05_cpp_language/09_templates_and_concepts.md) → [テンプレートとジェネリック](09_unity_and_csharp/03_templates_vs_generics.md)
8. [ラムダ式・関数ポインタ・std::function](05_cpp_language/10_lambdas_and_functions.md) → [関数ポインタとdelegate](09_unity_and_csharp/05_delegates_events_function_pointers.md)
9. [main.cpp から CPU命令までの旅](06_cpp_internals/01_build_pipeline_journey.md) → [翻訳単位とヘッダー](06_cpp_internals/02_translation_units_and_headers.md) → [ヘッダー分割とAssembly Definition](09_unity_and_csharp/06_headers_vs_asmdef.md)
10. [手動メモリ管理とGC](09_unity_and_csharp/08_memory_management_vs_gc.md) → [GCとの違い](07_memory_and_runtime/07_gc_and_csharp_comparison.md)
11. [ネイティブビルドとIL2CPP](09_unity_and_csharp/07_il2cpp.md)
12. 仕上げに [第5部演習](05_cpp_language/exercises.md) と [第9部演習](09_unity_and_csharp/exercises.md)

## ルート3: 設計重点ルート

「動くコードは書けるが、設計判断に自信がない」人向け。

1. 第1部を通読([カテゴリ目次](01_design_basics/index.md))
2. 第2部 SOLID を通読([カテゴリ目次](02_solid/index.md))— 各ページの「適用しすぎた場合の弊害」を飛ばさないこと
3. 第3部から: [Strategy](03_design_patterns/strategy.md) / [State](03_design_patterns/state.md) / [Observer](03_design_patterns/observer.md) / [Command](03_design_patterns/command.md) / [Factory Method](03_design_patterns/factory_method.md) / [Decorator](03_design_patterns/decorator.md) / [Facade](03_design_patterns/facade.md) / [Adapter](03_design_patterns/adapter.md)
4. 第4部から: [Component と ECS](04_game_patterns/component_and_ecs.md) / [Event Queue と Pub/Sub](04_game_patterns/event_queue_and_pubsub.md) / [Service Locator と DI](04_game_patterns/service_locator_and_di.md) / [ステートマシン](04_game_patterns/state_machines.md)
5. 第11部ケーススタディを全題([カテゴリ目次](11_case_studies/index.md))— 設計案の比較こそがこのルートの本体
6. 第12部 判断ガイドを通読([カテゴリ目次](12_decision_guides/index.md))
7. [第3部演習](03_design_patterns/exercises.md) / [第11部演習](11_case_studies/exercises.md) / [第12部演習](12_decision_guides/exercises.md)

## ルート4: Unreal Engine向けルート

UnityからUEへ移る人、UE案件が始まる人向け。C++の土台 → UE独自仕様の順で進みます。

1. ルート2の 1〜6 をまず終える(UEのC++は標準C++の上に載っている)
2. [static・inline・friend](05_cpp_language/14_static_inline_friend.md) と [キャスト](05_cpp_language/15_casts.md)
3. [翻訳単位とヘッダー](06_cpp_internals/02_translation_units_and_headers.md) → [シンボルとリンケージ](06_cpp_internals/03_symbols_and_linkage.md)(UEのビルドエラーを読むための基礎)
4. 第10部を順に: [UObject・Actor・ActorComponent](10_unreal_engine/01_uobject_actor_component.md) → [GCとUPROPERTY](10_unreal_engine/02_gc_and_object_pointers.md) → [リフレクションとUHT](10_unreal_engine/03_reflection_and_uht.md) → [UBTとModule](10_unreal_engine/04_build_system_ubt.md) → [TSharedPtrなど](10_unreal_engine/05_smart_pointers.md) → [DelegateとInterface](10_unreal_engine/06_delegates_and_interfaces.md) → [Gameplay Framework](10_unreal_engine/07_gameplay_framework.md)
5. [第10部演習](10_unreal_engine/exercises.md)
6. ケーススタディの [敵AI](11_case_studies/03_enemy_ai.md) と [画面遷移](11_case_studies/10_screen_transition.md) をUE前提で読み直す

## ルート5: グラフィックス志望向けルート

描画・エンジン内部・最適化に進みたい人向け。メモリとCPUの理解を最優先します。

1. [値型と参照・ポインタ・参照](05_cpp_language/01_values_pointers_references.md) → [配列と文字列](05_cpp_language/03_arrays_and_strings.md) → [STLコンテナ](05_cpp_language/17_stl.md)
2. [メモリレイアウト・パディング・アラインメント](06_cpp_internals/08_memory_layout.md)
3. [関数呼び出しとCPU](06_cpp_internals/09_function_calls_and_cpu.md) → [キャッシュ・分岐予測・SIMD](06_cpp_internals/10_cache_branch_simd.md)
4. [キャッシュ局所性と AoS/SoA](07_memory_and_runtime/05_cache_locality_aos_soa.md) → [Data Localityなど最適化系パターン](04_game_patterns/optimization_patterns.md)
5. [placement new・allocator・pool](07_memory_and_runtime/06_allocators_and_pools.md)
6. [コンパイラ最適化とUB](06_cpp_internals/11_optimization_and_ub.md) → [未定義動作](05_cpp_language/18_undefined_behavior.md)
7. [Object Pool](04_game_patterns/object_pool.md) / [Double Buffer(最適化系パターン内)](04_game_patterns/optimization_patterns.md) / [Command Buffer](04_game_patterns/command_buffer_and_input.md)
8. [ビルド構成](08_build_system/04_build_configurations.md) と [サニタイザ](08_build_system/06_debugging_and_analysis.md)
9. [第6部演習](06_cpp_internals/exercises.md) と [第7部演習](07_memory_and_runtime/exercises.md)

## 進め方のコツ

- 1ページ読んだら、そのページの「理解度チェック」に口頭で答えてみる。答えられなければ読み直すのではなく、**手を動かす**(演習をやる)。
- パターンのページは「使わない場面」を読むまでが1ページ。
- C++のページで分からない用語が出たら、その場で[用語集](glossary.md)を引き、深追いは後回しにする。

---

[目次に戻る](index.md)
