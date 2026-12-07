# kanji-syubetu — 漢字の種別

字・語・文を入れると、漢字1字ずつが次のどれに当たるかを出すページ。

- 常用漢字表
- 人名用漢字
- 表外漢字字体表の印刷標準字体
- 表外漢字字体表の簡易慣用字体
- 上記以外

公開先: <https://bookopub.github.io/kanji-syubetu/>

通信はしない。字の表はページの中に入っている。

## 断り

開発の必要に迫られて急ぎ作ったもので、不正確さを残している。
字の表のうち3つは Wikipedia の一覧から取り、告示や答申の原本と1字ずつ照らしていない。
確かな判断には、原本に当たること。
誤りや漏れは、Issue か、ページの下に書いた宛先へ。

## 字の表の出どころ

| 表 | 原本 | 字の一覧を取った先 |
|---|---|---|
| 常用漢字表（2136字） | 平成22年内閣告示第2号。[文化庁の PDF](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/joyokanjihyo_20101130.pdf) | Wikipedia「[常用漢字一覧](https://ja.wikipedia.org/wiki/%E5%B8%B8%E7%94%A8%E6%BC%A2%E5%AD%97%E4%B8%80%E8%A6%A7)」（2026-09-20） |
| 人名用漢字（864字） | 戸籍法施行規則の別表第二。[法務省の案内](https://www.moj.go.jp/MINJI/minji86.html) | Wikipedia「[人名用漢字](https://ja.wikipedia.org/wiki/%E4%BA%BA%E5%90%8D%E7%94%A8%E6%BC%A2%E5%AD%97)」（2026-09-20） |
| 表外漢字字体表の印刷標準字体（1022字） | 国語審議会答申（平成12年12月8日）。[文化庁の PDF](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kakuki/22/pdf/jitaihyo.pdf) | Wikipedia「[表外漢字字体表の漢字一覧](https://ja.wikipedia.org/w/index.php?title=%E8%A1%A8%E5%A4%96%E6%BC%A2%E5%AD%97%E5%AD%97%E4%BD%93%E8%A1%A8%E3%81%AE%E6%BC%A2%E5%AD%97%E4%B8%80%E8%A6%A7&oldid=106766921)」の 2025-10-09 の版（2026-12-06） |
| 表外漢字字体表の簡易慣用字体（22字） | 同じ答申 | 文化庁の PDF の全18ページを目で読んで書き写した（2026-12-01） |

字の表は、校正エンジン [makoto](https://github.com/BookoPub/makoto) の `src/makoto/select/data/` にあるものを写した。
表ごとの詳しい出どころは、makoto の `src/makoto/select/data/README.md` にある。

## 作り直し方

`index.html` は、`template.html` に字の表を埋め込んで作る。

```bash
python3 build.py <makoto の src/makoto/select/data のパス>
```

画面や注を直すときは `template.html` を直し、上のコマンドで `index.html` を作り直す。
`index.html` を直接書きかえない。

## ライセンス

- プログラムは Apache License 2.0（`LICENSE`）。© 2026 ビブリオブッコ合同会社
- 表外漢字字体表の字は、文化庁の資料をもとに、ビブリオブッコ合同会社が編集・加工して作成した
- Wikipedia から取った字の一覧は、[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.ja) のもとで提供する

## AI の関与

このページとリポジトリのファイルは、小形克宏の指示のもとで Claude Code が書いた。

Assisted-by: Claude Code:claude-fable-5-2
