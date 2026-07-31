# 目次 — 設計原則・デザインパターン・C++の仕組み

このページから全カテゴリ・全ページへ移動できます。学習順に迷ったら [学習ロードマップ](roadmap.md) へ。

- [学習ロードマップ](roadmap.md) / [用語集](glossary.md) / [参考文献](references.md) / [総合演習](exercises/index.md) / [総合演習の解答](exercises/answers.md)

## 第1部: 設計の基礎 — [カテゴリ目次](01_design_basics/index.md)

- [設計とは何を決める行為なのか](01_design_basics/01_what_is_design.md)
- [責務と関心の分離](01_design_basics/02_responsibility_and_separation.md)
- [凝集度と結合度(比較)](01_design_basics/03_cohesion_and_coupling.md)
- [依存関係と依存の方向](01_design_basics/04_dependency.md)
- [抽象化・カプセル化・情報隠蔽](01_design_basics/05_abstraction_encapsulation.md)
- [継承・委譲・コンポジション(比較)](01_design_basics/06_inheritance_delegation_composition.md)
- [ポリモーフィズムとインターフェース](01_design_basics/07_polymorphism_interface.md)
- [設計の品質特性(変更容易性・テスト容易性・拡張性・可読性・保守性・再利用性)](01_design_basics/08_quality_attributes.md)
- [YAGNI・KISS・DRY と早すぎる抽象化・早すぎる最適化](01_design_basics/09_yagni_kiss_dry.md)
- [技術的負債・コードの臭い・リファクタリング](01_design_basics/10_tech_debt_and_refactoring.md)
- [演習](01_design_basics/exercises.md)

## 第2部: SOLID原則 — [カテゴリ目次](02_solid/index.md)

- [SRP: 単一責任の原則](02_solid/srp.md)
- [OCP: 開放閉鎖の原則](02_solid/ocp.md)
- [LSP: リスコフの置換原則](02_solid/lsp.md)
- [ISP: インターフェース分離の原則](02_solid/isp.md)
- [DIP: 依存性逆転の原則](02_solid/dip.md)
- [演習](02_solid/exercises.md)

## 第3部: GoFデザインパターン — [カテゴリ目次(分類の説明)](03_design_patterns/index.md)

生成:
[Factory Method](03_design_patterns/factory_method.md) /
[Abstract Factory](03_design_patterns/abstract_factory.md) /
[Builder](03_design_patterns/builder.md) /
[Prototype](03_design_patterns/prototype.md) /
[Singleton](03_design_patterns/singleton.md)

構造:
[Adapter](03_design_patterns/adapter.md) /
[Bridge](03_design_patterns/bridge.md) /
[Composite](03_design_patterns/composite.md) /
[Decorator](03_design_patterns/decorator.md) /
[Facade](03_design_patterns/facade.md) /
[Flyweight](03_design_patterns/flyweight.md) /
[Proxy](03_design_patterns/proxy.md)

振る舞い:
[Chain of Responsibility](03_design_patterns/chain_of_responsibility.md) /
[Command](03_design_patterns/command.md) /
[Interpreter](03_design_patterns/interpreter.md) /
[Iterator](03_design_patterns/iterator.md) /
[Mediator](03_design_patterns/mediator.md) /
[Memento](03_design_patterns/memento.md) /
[Observer](03_design_patterns/observer.md) /
[State](03_design_patterns/state.md) /
[Strategy](03_design_patterns/strategy.md) /
[Template Method](03_design_patterns/template_method.md) /
[Visitor](03_design_patterns/visitor.md)

- [演習](03_design_patterns/exercises.md)

## 第4部: ゲームプログラミング頻出パターン — [カテゴリ目次](04_game_patterns/index.md)

- [Game Loop と Update Method](04_game_patterns/game_loop_and_update.md)
- [Component と Entity Component System(継承方式・MonoBehaviour方式との比較)](04_game_patterns/component_and_ecs.md)
- [Event Queue・Message Bus・Publish/Subscribe(Observerとの比較)](04_game_patterns/event_queue_and_pubsub.md)
- [Service Locator と Dependency Injection(比較)](04_game_patterns/service_locator_and_di.md)
- [Object Pool(通常のnew/deleteとの比較)](04_game_patterns/object_pool.md)
- [最適化系パターン: Dirty Flag・Spatial Partition・Data Locality・Double Buffer](04_game_patterns/optimization_patterns.md)
- [Type Object・Subclass Sandbox・Bytecode](04_game_patterns/type_object_and_sandbox.md)
- [有限ステートマシンと階層型ステートマシン(State と Strategy の比較)](04_game_patterns/state_machines.md)
- [Behavior Tree と Blackboard](04_game_patterns/behavior_tree_and_blackboard.md)
- [Command Buffer と入力処理(Commandとの関係)](04_game_patterns/command_buffer_and_input.md)
- [MVC・MVP・MVVM(比較)](04_game_patterns/mvc_mvp_mvvm.md)
- [Reactive Programming](04_game_patterns/reactive_and_message_bus.md)
- [演習](04_game_patterns/exercises.md)

## 第5部: C++の言語機能 — [カテゴリ目次](05_cpp_language/index.md)

- [値型と参照・ポインタ・参照](05_cpp_language/01_values_pointers_references.md)
- [const と const correctness](05_cpp_language/02_const_correctness.md)
- [配列と文字列](05_cpp_language/03_arrays_and_strings.md)
- [構造体・クラス・アクセス指定子](05_cpp_language/04_structs_and_classes.md)
- [コンストラクタ・デストラクタ・コピー・ムーブ(Rule of Zero/Three/Five)](05_cpp_language/05_ctor_dtor_copy_move.md)
- [RAII](05_cpp_language/06_raii.md)
- [継承・仮想関数・抽象クラス・override/final](05_cpp_language/07_inheritance_and_virtual.md)
- [関数オーバーロードと演算子オーバーロード](05_cpp_language/08_overloading.md)
- [テンプレートと concepts](05_cpp_language/09_templates_and_concepts.md)
- [ラムダ式・関数ポインタ・std::function](05_cpp_language/10_lambdas_and_functions.md)
- [enum・enum class・namespace](05_cpp_language/11_enums_and_namespaces.md)
- [例外](05_cpp_language/12_exceptions.md)
- [auto・decltype・constexpr・consteval(型推論)](05_cpp_language/13_auto_and_constexpr.md)
- [static・inline・friend](05_cpp_language/14_static_inline_friend.md)
- [キャスト](05_cpp_language/15_casts.md)
- [スマートポインタ](05_cpp_language/16_smart_pointers.md)
- [STLコンテナ・イテレータ・アルゴリズム・ranges](05_cpp_language/17_stl.md)
- [未定義動作・実装定義・未規定動作](05_cpp_language/18_undefined_behavior.md)
- [演習](05_cpp_language/exercises.md)

## 第6部: C++の内部的な仕組み — [カテゴリ目次](06_cpp_internals/index.md)

- [main.cpp から CPU命令までの旅(ビルドパイプライン全体)](06_cpp_internals/01_build_pipeline_journey.md)
- [翻訳単位・ヘッダー・include・前方宣言・ODR](06_cpp_internals/02_translation_units_and_headers.md)
- [シンボル・名前修飾・リンケージ・ABI](06_cpp_internals/03_symbols_and_linkage.md)
- [オブジェクトファイル・実行ファイル・静的/動的ライブラリ・DLL](06_cpp_internals/04_object_files_and_libraries.md)
- [テンプレートの実体化と inline の実際](06_cpp_internals/05_template_instantiation_and_inline.md)
- [vtable・vptr・仮想関数呼び出し](06_cpp_internals/06_vtable_and_virtual_calls.md)
- [RTTI・dynamic_cast・例外処理の仕組み](06_cpp_internals/07_exceptions_and_rtti_impl.md)
- [メモリレイアウト・パディング・アラインメント・エンディアン](06_cpp_internals/08_memory_layout.md)
- [関数呼び出し・コールスタック・呼出規約・レジスタ](06_cpp_internals/09_function_calls_and_cpu.md)
- [キャッシュ・分岐予測・SIMD](06_cpp_internals/10_cache_branch_simd.md)
- [コンパイラ最適化・未定義動作の影響・Debug/Release・ゼロコスト抽象化](06_cpp_internals/11_optimization_and_ub.md)
- [演習](06_cpp_internals/exercises.md)

## 第7部: メモリと実行時 — [カテゴリ目次](07_memory_and_runtime/index.md)

- [記憶域期間とスコープ・寿命の違い](07_memory_and_runtime/01_storage_duration_and_lifetime.md)
- [所有権と借用](07_memory_and_runtime/02_ownership_and_borrowing.md)
- [メモリバグ図鑑(dangling pointer・use-after-free・leak・overflow)](07_memory_and_runtime/03_memory_bugs.md)
- [並行処理のバグ(data race・race condition・false sharing)](07_memory_and_runtime/04_concurrency_bugs.md)
- [キャッシュ局所性と AoS / SoA](07_memory_and_runtime/05_cache_locality_aos_soa.md)
- [placement new・allocator・memory pool・arena・fragmentation](07_memory_and_runtime/06_allocators_and_pools.md)
- [ガベージコレクションとの違い(C#管理ヒープ・UnityのGC Alloc)](07_memory_and_runtime/07_gc_and_csharp_comparison.md)
- [演習](07_memory_and_runtime/exercises.md)

## 第8部: ビルドとライブラリ — [カテゴリ目次](08_build_system/index.md)

- [ビルドとは何か(コンパイラとビルドシステムの違い)](08_build_system/01_what_is_build.md)
- [三大コンパイラ: MSVC・Clang・GCC](08_build_system/02_compilers.md)
- [ビルドツール: CMake・Visual Studio・Make・Ninja(CMakeサンプル付き)](08_build_system/03_build_tools_cmake.md)
- [ビルド構成: Debug/Development/Release/Shipping・PDB・デバッガ](08_build_system/04_build_configurations.md)
- [ビルド時間: incremental build・PCH・Unity Build・遅くなる理由](08_build_system/05_build_speed.md)
- [品質のための道具: 静的解析・サニタイザ・警告レベル・CI](08_build_system/06_debugging_and_analysis.md)
- [リンクエラー: 未解決外部シンボル・多重定義・ABI互換性](08_build_system/07_link_errors.md)
- [演習](08_build_system/exercises.md)

## 第9部: Unity/C#との対応 — [カテゴリ目次](09_unity_and_csharp/index.md)

- [デストラクタと Dispose / RAII と using](09_unity_and_csharp/01_destructor_dispose_raii_using.md)
- [ポインタと参照型 / 値セマンティクスと class・struct](09_unity_and_csharp/02_pointers_references_value_semantics.md)
- [テンプレートとジェネリック](09_unity_and_csharp/03_templates_vs_generics.md)
- [仮想関数と virtual/override / コンパイル時多態と実行時多態](09_unity_and_csharp/04_virtual_and_polymorphism.md)
- [関数ポインタと delegate / Observer と event](09_unity_and_csharp/05_delegates_events_function_pointers.md)
- [ヘッダー分割と Assembly Definition](09_unity_and_csharp/06_headers_vs_asmdef.md)
- [ネイティブビルドと IL2CPP](09_unity_and_csharp/07_il2cpp.md)
- [手動メモリ管理と GC](09_unity_and_csharp/08_memory_management_vs_gc.md)
- [C++例外と C#例外](09_unity_and_csharp/09_exceptions_comparison.md)
- [演習](09_unity_and_csharp/exercises.md)

## 第10部: Unreal Engineとの対応 — [カテゴリ目次](10_unreal_engine/index.md)

- [UObject・Actor・ActorComponent](10_unreal_engine/01_uobject_actor_component.md)
- [UEのガベージコレクションと UPROPERTY・TObjectPtr・TWeakObjectPtr](10_unreal_engine/02_gc_and_object_pointers.md)
- [リフレクション: UCLASS・UFUNCTION・Unreal Header Tool](10_unreal_engine/03_reflection_and_uht.md)
- [Unreal Build Tool・Module・Build.cs・Target.cs](10_unreal_engine/04_build_system_ubt.md)
- [UEのスマートポインタ: TSharedPtr・TUniquePtr・TSoftObjectPtr](10_unreal_engine/05_smart_pointers.md)
- [UEの Delegate と Interface](10_unreal_engine/06_delegates_and_interfaces.md)
- [Gameplay Framework・Subsystem・Slate/UMG・DataAsset/DataTable](10_unreal_engine/07_gameplay_framework.md)
- [演習](10_unreal_engine/exercises.md)

## 第11部: ケーススタディ — [カテゴリ目次](11_case_studies/index.md)

- [プレイヤー入力](11_case_studies/01_player_input.md)
- [武器切り替え](11_case_studies/02_weapon_switching.md)
- [敵AI](11_case_studies/03_enemy_ai.md)
- [ステート異常(状態異常)](11_case_studies/04_status_effects.md)
- [実績システム](11_case_studies/05_achievements.md)
- [セーブデータ](11_case_studies/06_save_data.md)
- [ダメージ計算](11_case_studies/07_damage_calculation.md)
- [UI通知](11_case_studies/08_ui_notification.md)
- [オブジェクト生成](11_case_studies/09_object_spawning.md)
- [画面遷移](11_case_studies/10_screen_transition.md)
- [サウンド管理](11_case_studies/11_sound_manager.md)
- [アイテム効果](11_case_studies/12_item_effects.md)
- [クエスト](11_case_studies/13_quest_system.md)
- [イベント通知](11_case_studies/14_event_notification.md)
- [照準制御](11_case_studies/15_aim_control.md)
- [演習](11_case_studies/exercises.md)

## 第12部: 判断ガイド — [カテゴリ目次](12_decision_guides/index.md)

- [クラスを分けるべきか](12_decision_guides/01_split_class.md)
- [インターフェースを作るべきか](12_decision_guides/02_create_interface.md)
- [継承かコンポジションか](12_decision_guides/03_inheritance_or_composition.md)
- [抽象化すべきか・デザインパターンを使うべきか](12_decision_guides/04_abstraction_and_patterns.md)
- [イベント・依存性注入・Singleton の判断](12_decision_guides/05_events_di_singleton.md)
- [C++の選択: テンプレートか仮想関数か・値渡しか参照渡しか・unique_ptrかshared_ptrか・配列かvectorか・構造体かクラスか](12_decision_guides/06_cpp_choices.md)
- [最適化すべきか・リファクタリングすべきか](12_decision_guides/07_optimize_or_refactor.md)
- [演習](12_decision_guides/exercises.md)
