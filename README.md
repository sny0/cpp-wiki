# 設計原則・デザインパターン・C++の仕組み Wiki

Unity/C# の実務経験があるゲームプログラマ(実務2年目前後)向けの日本語技術Wikiです。

用語の暗記ではなく、次の状態を目指します。

- なぜその設計原則やパターンが必要なのかを自分で説明できる
- どんな問題に適用し、コードがどう変わるかを判断できる
- **いつ使わない方がよいか**を判断できる
- C++ のコードがコンパイル・実行時に何をしているかを説明できる
- Unity/C#、Unreal Engine/C++ でそれぞれどう現れるかを対応づけられる

## 読み方

1. 入口は [docs/index.md](docs/index.md)(全体目次)です。
2. 自分に合った順番で読みたい場合は [docs/roadmap.md](docs/roadmap.md)(学習ロードマップ)から始めてください。
   - 初心者向け / Unity経験者向けC++ / 設計重点 / Unreal Engine向け / グラフィックス志望向け の5ルートがあります。
3. 知らない用語に出会ったら [docs/glossary.md](docs/glossary.md)(用語集)を引いてください。各用語から詳細ページへリンクしています。
4. 各ページの末尾には「前へ / 次へ / カテゴリ目次」のリンクと関連ページへのリンクがあります。
5. 理解度を確認したいときは各カテゴリの `exercises.md` と、総合演習 [docs/exercises/index.md](docs/exercises/index.md) を使ってください。

## 全体構成

| ディレクトリ | 内容 |
|---|---|
| [docs/01_design_basics/](docs/01_design_basics/index.md) | 設計の基礎(責務、凝集度と結合度、依存、抽象化、継承とコンポジション など) |
| [docs/02_solid/](docs/02_solid/index.md) | SOLID原則(SRP / OCP / LSP / ISP / DIP) |
| [docs/03_design_patterns/](docs/03_design_patterns/index.md) | GoFデザインパターン23種 |
| [docs/04_game_patterns/](docs/04_game_patterns/index.md) | ゲームプログラミング頻出パターン(Game Loop、ECS、Object Pool、FSM など) |
| [docs/05_cpp_language/](docs/05_cpp_language/index.md) | C++の言語機能(ポインタ、ムーブ、RAII、テンプレート、スマートポインタ など) |
| [docs/06_cpp_internals/](docs/06_cpp_internals/index.md) | C++の内部の仕組み(コンパイル、リンク、vtable、メモリレイアウト、CPU など) |
| [docs/07_memory_and_runtime/](docs/07_memory_and_runtime/index.md) | メモリと実行時(寿命、所有権、メモリバグ、アロケータ、GCとの比較) |
| [docs/08_build_system/](docs/08_build_system/index.md) | ビルドとライブラリ(CMake、ビルド構成、リンクエラー、静的解析) |
| [docs/09_unity_and_csharp/](docs/09_unity_and_csharp/index.md) | Unity/C# との対応(RAIIとusing、テンプレートとジェネリック、IL2CPP など) |
| [docs/10_unreal_engine/](docs/10_unreal_engine/index.md) | Unreal Engine との対応(UObject、GC、リフレクション、UBT など) |
| [docs/11_case_studies/](docs/11_case_studies/index.md) | ケーススタディ(武器切り替え、敵AI、セーブデータ など15題) |
| [docs/12_decision_guides/](docs/12_decision_guides/index.md) | 判断ガイド(継承かコンポジションか、Singletonを許容できるか など) |

補助ページ:

- [docs/glossary.md](docs/glossary.md) — 用語集
- [docs/references.md](docs/references.md) — 参考文献・参考リソース
- [docs/exercises/index.md](docs/exercises/index.md) — 総合演習
- [docs/exercises/answers.md](docs/exercises/answers.md) — 総合演習の解答

## このWikiの方針

- **用語集にしない。** 各項目は「困りごと → 素朴な実装 → 問題点 → 改善 → 失ったもの → 使う場面 → 使わない場面」の順で説明します。
- **トレードオフを重視する。** SOLID や GoF パターンは絶対的な規則としては扱いません。「常に使えばよい」ものは1つもありません。
- **標準と処理系依存を区別する。** C++標準で保証されることと、MSVC / Clang / GCC の典型的な実装は区別して書きます。
- **Unreal Engine 独自仕様と標準C++を混同しない。**
- コード例は原則 **C++20**、コンパイル可能な最小コードにします。省略した場合は省略箇所を明記します。

## コード例の検証

`samples/` に主要なコード例を独立した .cpp として置いてあります。ローカル検証は MinGW GCC 9.2 (`-std=c++2a`) で行いました。

```
g++ -std=c++2a -Wall -Wextra -o out samples/XXX.cpp
```

- GCC 9.2 は C++20 を部分サポートのため、concepts / ranges / `std::format` / `std::span` を使う例は構文レビューのみです(該当ページに明記)。
- C# 例はコンパイラ未導入環境のため構文レビューのみです。

## 更新方法

1. 該当カテゴリのディレクトリにある Markdown を編集します(新規ページはカテゴリの `index.md` と [docs/index.md](docs/index.md) にもリンクを追加)。
2. ページは可能な限り共通フォーマット(一言で言うと → 解決したい問題 → … → 使わない場面 → 関連項目 → 理解度チェック → 演習)に従ってください。
3. C++ コードを追加・変更したら、対応する `samples/` のファイルも更新してコンパイル確認してください。
4. 用語を新しく導入したら [docs/glossary.md](docs/glossary.md) に追加してください。
5. リンク切れ確認は、`docs/` 内の相対リンクを対象に機械的に確認してください。

## 公開したい場合(手順のみ・このリポジトリでは未実施)

このWikiはローカル成果物であり、Git コミットや外部公開は行っていません。公開する場合の一般的な手順:

1. `git init && git add . && git commit` でコミットを作成する。
2. GitHub にリポジトリを作成し `git push` する。
3. GitHub Pages を使う場合は、MkDocs (`mkdocs.yml` を追加して `mkdocs gh-deploy`) や、リポジトリ設定の Pages で `docs/` を公開ソースに指定する。
4. 認証情報の管理はローカルの credential manager に任せ、トークンをファイルに書かない。
