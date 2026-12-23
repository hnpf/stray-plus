# stray plus

a secret-ish alphabet from stray, for daily use (=^･ω･^=)

![cheat sheet](assets/cheatsheet.png)

big is CAPS (filled), small grey is lowercase (hollow), blue is the latin letter.

## install

arch / any linux:

```sh
mkdir -p ~/.local/share/fonts
cp fonts/StrayPlus-Regular.otf ~/.local/share/fonts/
fc-cache -f
```

web:

```css
@font-face { font-family: "Stray Plus"; src: url("fonts/StrayPlus-Regular.woff2") format("woff2"); }
.stray { font-family: "Stray Plus", monospace; }
```

not monospace, so keep it out of your terminal.

## memorize it in families

* **two eyes on top:** L (bent neck), P (arch), X (cup)
* **legs:** N has two, M has three
* **the Γ twins:** A has one loose dot, R has two
* **sandwiches:** C has a dome filling, S has a dot
* **boxes:** O has a dot in the middle, G sits on a floor bar
* **easy ones:** I looks like an english "!" (the real ! has two stems), W is a little guy cheering, B is an upside down triangle with two dots

## numbers

count the filled cells in a 3x3 grid. 0 is a hollow 1: one cell with nothing in it.

## practice

read these, then check.

![practice](assets/practice.png)

<details><summary>answers</summary>

1. hello world
2. meow meow
3. the cat is sleepy
4. do not trust corporations
5. see u at 3am

</details>

## heads up!

this font is **not encryption**. the text underneath is still normal characters, and is just a simple cypher based on stray. so copy paste or a font swap reveals it. don't attempt to hide anything sensitive with this font.

## credits

original font by [starscope](https://starscope.design), thanks to V-Limit! "plus" adds zero, space, some punctuation and metric fixes. check starscope's terms before redistributing.
