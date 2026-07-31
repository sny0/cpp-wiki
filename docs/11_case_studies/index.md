# 第11部: ケーススタディ

ここまでの知識を「**実際のゲーム機能の設計判断**」として使う章です。各ケースは共通の型で進みます:

1. **素朴な実装**(まず動くもの)
2. **機能追加で破綻する過程**(何が要求されると崩れるか)
3. **複数の設計案**(継承案/コンポジション案/パターン適用案/パターンを使わない簡潔案)
4. **利点と欠点の比較**
5. **規模別の判断**(小=ジャム・プロト/中=数人・数ヶ月/大=チーム・長期運用)

「正解」は規模と要求で変わります。**どの案も選べる状態**になることがこの章のゴールです。

## ケース一覧

| ケース | 主に効いてくる知識 |
|---|---|
| [01. プレイヤー入力](01_player_input.md) | [Command](../03_design_patterns/command.md)、[入力抽象化](../04_game_patterns/command_buffer_and_input.md)、[DIP](../02_solid/dip.md) |
| [02. 武器切り替え](02_weapon_switching.md) | [Strategy](../03_design_patterns/strategy.md)、[継承vsコンポジション](../01_design_basics/06_inheritance_delegation_composition.md) |
| [03. 敵AI](03_enemy_ai.md) | [FSM](../04_game_patterns/state_machines.md)、[BT](../04_game_patterns/behavior_tree_and_blackboard.md)、[Type Object](../04_game_patterns/type_object_and_sandbox.md) |
| [04. ステート異常](04_status_effects.md) | [Decorator](../03_design_patterns/decorator.md)、効果リスト、[State](../03_design_patterns/state.md) |
| [05. 実績システム](05_achievements.md) | [Observer](../03_design_patterns/observer.md)、[Pub/Sub](../04_game_patterns/event_queue_and_pubsub.md)、データ駆動 |
| [06. セーブデータ](06_save_data.md) | [Memento](../03_design_patterns/memento.md)、[SRP](../02_solid/srp.md)、バージョン互換 |
| [07. ダメージ計算](07_damage_calculation.md) | パイプライン、[Chain of Responsibility](../03_design_patterns/chain_of_responsibility.md)、純粋関数 |
| [08. UI通知](08_ui_notification.md) | [Observer](../03_design_patterns/observer.md)、[MVP](../04_game_patterns/mvc_mvp_mvvm.md)、[Event Queue](../04_game_patterns/event_queue_and_pubsub.md) |
| [09. オブジェクト生成](09_object_spawning.md) | [Factory](../03_design_patterns/factory_method.md)、[Prototype](../03_design_patterns/prototype.md)、[Object Pool](../04_game_patterns/object_pool.md) |
| [10. 画面遷移](10_screen_transition.md) | [State/Stack](../03_design_patterns/state.md)、[Facade](../03_design_patterns/facade.md) |
| [11. サウンド管理](11_sound_manager.md) | [Facade](../03_design_patterns/facade.md)、[Adapter](../03_design_patterns/adapter.md)、[Event Queue](../04_game_patterns/event_queue_and_pubsub.md) |
| [12. アイテム効果](12_item_effects.md) | [Type Object](../04_game_patterns/type_object_and_sandbox.md)、[Command](../03_design_patterns/command.md)、データ駆動 |
| [13. クエスト](13_quest_system.md) | [Composite](../03_design_patterns/composite.md)、[Observer](../03_design_patterns/observer.md)、[Interpreter](../03_design_patterns/interpreter.md) |
| [14. イベント通知](14_event_notification.md) | [Observer](../03_design_patterns/observer.md) vs [Queue](../04_game_patterns/event_queue_and_pubsub.md) vs Bus 総合判断 |
| [15. 照準制御](15_aim_control.md) | [Strategy](../03_design_patterns/strategy.md)、補正パイプライン、[Update順序](../04_game_patterns/game_loop_and_update.md) |

仕上げに [演習](exercises.md)。

## 読み方のコツ

- 自分のプロジェクトに近い規模の判断を最初に読む(全部の案を実装する必要はない)
- 「破綻する過程」が自分の経験と一致するかを確かめながら読む——**破綻を経験する前に設計を上げるのは早すぎる抽象化**([YAGNI](../01_design_basics/09_yagni_kiss_dry.md))になりがち

---

[全体目次](../index.md) | 次: [プレイヤー入力](01_player_input.md)
