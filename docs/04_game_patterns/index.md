# 第4部: ゲームプログラミングで頻出するパターン

GoF(第3部)が汎用の設計語彙だとすれば、この章は**ゲーム開発の現場で生まれた実戦パターン**です。多くはRobert Nystrom『Game Programming Patterns』で整理されたもので、パフォーマンス(毎フレーム動く・大量に出る)とワークフロー(企画が調整する)というゲーム特有の圧力から生まれています。

## ページ一覧

| ページ | 扱うパターン |
|---|---|
| [Game Loop と Update Method](game_loop_and_update.md) | ゲームの心臓部。固定/可変タイムステップ |
| [Component と ECS](component_and_ecs.md) | Component、Entity Component System、継承方式との比較、GameObject/MonoBehaviour方式との比較 |
| [Event Queue・Message Bus・Pub/Sub](event_queue_and_pubsub.md) | Observerとの比較を含む通知の全体地図 |
| [Service Locator と DI](service_locator_and_di.md) | 依存の配り方2方式の比較 |
| [Object Pool](object_pool.md) | 通常のnew/deleteとの比較 |
| [最適化系パターン](optimization_patterns.md) | Dirty Flag、Spatial Partition、Data Locality、Double Buffer |
| [Type Object・Subclass Sandbox・Bytecode](type_object_and_sandbox.md) | データ駆動設計の3段階 |
| [ステートマシン(FSM/HSM)](state_machines.md) | 有限/階層型ステートマシン、State と Strategy の比較 |
| [Behavior Tree と Blackboard](behavior_tree_and_blackboard.md) | AIの構造化 |
| [Command Buffer と入力処理](command_buffer_and_input.md) | Commandパターンとの関係、描画コマンドバッファ |
| [MVC・MVP・MVVM](mvc_mvp_mvvm.md) | UIアーキテクチャ3方式の比較 |
| [Reactive Programming](reactive_and_message_bus.md) | R3/UniRx、データフローの考え方 |

仕上げに [演習](exercises.md) を解いてください。

## この章の読み方

- 各パターンは**UnityとUnreal Engineのどこに現れるか**を必ず書いています。「自作する」より「エンジンが実装済みのものを正しく使う」場面の方が多いためです。
- 最適化系パターン(Object Pool、Data Locality等)は**計測とセット**で使うもの。計測なしの適用は[早すぎる最適化](../01_design_basics/09_yagni_kiss_dry.md)です。

## 主要な比較(このカテゴリの核)

- [Observer vs Event Queue vs Pub/Sub](event_queue_and_pubsub.md)
- [State vs Strategy](state_machines.md)
- [Component方式 vs 継承方式 / ECS vs MonoBehaviour](component_and_ecs.md)
- [Service Locator vs DI](service_locator_and_di.md)
- [Object Pool vs new/delete](object_pool.md)
- [MVC vs MVP vs MVVM](mvc_mvp_mvvm.md)

---

[全体目次](../index.md) | 次: [Game Loop と Update Method](game_loop_and_update.md)
