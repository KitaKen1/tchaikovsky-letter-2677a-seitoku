# How to check the attribution

[English report](../README.md) · [日本語](../README.ja.md) · [Source register](sources.csv)

The attribution is a reading of historical sources. The code checks digital texts, the structure of a PDF and the geometry of its printed rules. It does not identify handwriting or authenticate a manuscript.

## Reproduce the checks

Use the seven source documents in [files.csv](files.csv), with their original URLs and local filenames in [sources.csv](sources.csv). The three letter pages must include the original French column. Web pages can change. The local research folder keeps the PDFs and HTML outside the public repository.

```sh
python3 -m pip install "pdfplumber==0.11.9" lxml
python3 verify.py /path/to/sources /tmp/letter-2677a-check --figures
```

Poppler’s pdftoppm is needed only for the optional figure extracts. Without `--figures` the same command writes the CSV results. Differences in web metadata or PDF rendering libraries can affect file hashes or rasterisation. Compare the relevant fields and the visible page as well.

## Evidence and controls

1. [letters.csv](letters.csv) tests literal strings in NFC-normalised lowercase French text only. The controls are the two other letters to the same actor listed in the [recipient index](https://en.tchaikovsky-research.net/pages/Lucien_Guitry#Correspondence_with_Tchaikovsky). The body excludes editorial notes and translations. The second letter also greets Madame Guitry. This common detail is a useful check against overidentifying a letter by name alone. Presence in a transcription does not mean that a word is legible in a photograph.
2. [Bulletin 1, p. 39](https://www.tchaikovsky-research.net/files/TRbulletin01.pdf#page=39) states that the editors used the facsimile. Page 40 marks the original four pages. Note 36 specifies an unnumbered plate between pp. 144 and 146 in Lorcey’s 1985 book. A comparison with the photographic plate itself is outstanding. The online entry and this transcription are related sources.
3. [underlines.csv](underlines.csv) lists horizontal rules below printed passages on manuscript pages 3 and 4 in the French transcription on PDF p. 40. Each rectangular rule is associated with the words above it by horizontal midpoint. Coordinates are in PDF points from the top left. The editorial spelling gloss on the final rule is not attributed to the composer. The two panels of the photographed sheet are assigned to manuscript pages 4 and 1 by a visual comparison, not an automated match.
4. [photos.csv](photos.csv) gives the dimensions of the entire embedded exhibit photographs, including the portrait. [regions.csv](regions.csv) gives the viewports used to render excerpts, in PDF points. Figures are direct renders of research documents, with no inferred strokes. Open the source PDF to see the full page and labels.
5. The Japanese opening runs across the boundary of pages 1 and 2 in the transcription. It cannot be treated as a literal reading of only the visible right panel. The underlines on the left give a separate check beyond the translated excerpt. Neither feature rules out a photographic copy of the same text.
6. [wayback.csv](wayback.csv) distinguishes an exact file comparison from a comparison of catalogue fields. The capture dates are not publication, sale or accession dates.

## 確認方法

[2011年の展示図版](https://www.seitoku.jp/lib/newhp/seitokumuseum/liszt.pdf#page=3)と[研究紀要40頁](https://www.tchaikovsky-research.net/files/TRbulletin01.pdf#page=40)を開く。右面の紋の下に宛名があり、左面に下線が見える。翻刻では第3頁にも役名が出るため、下線だけで頁を決めず、呼びかけと末尾の位置も合わせて読む。

`letters.csv` の 1 は目録のフランス語本文中で検索語が見つかったことを示す。手書き文字をOCRで読んだ値ではない。`underlines.csv` は活字の下線を拾う。原稿の筆跡・原紙の真贋・現在の所有者には判定を与えない。

## Checking public holdings

[Search log](seitoku-opac.csv) · [Counts by format](seitoku-formats.csv) · [Library search guide](https://www.seitoku.jp/lib/search01.html)

On December 26, 2026 (Japan time), the searches used the guest interface, normal search and the **本学所蔵** tab at Seitoku. Counts exclude results at other universities. The log distinguishes pages inspected from total pages. The catalogue is live and its counts can change.

For チャイコフスキー, Tchaikovsky and Чайковский, I read the titles, catalogue links and material types on all 36, 31 and 30 pages respectively, with ten results per full page. I counted each distinct catalogue record once using its volume URL without query parameters. These are records, not unique physical objects. The review covered the displayed results and could miss a letter described only in individual notes or in a separate register.

The public search for マーラー 自筆書簡 serves as a check on what a zero count means. [Yamamoto, p. 161](https://seitoku.repo.nii.ac.jp/record/2000049/files/2024023-161-175.pdf#page=1), reports a library record for one autograph letter by Mahler, even though this query found no local match. The test says nothing about the vendor, date or current location of Tchaikovsky’s letter.
