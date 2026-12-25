# Cookie Clicker Bot

This is a small Selenium bot I wrote for fun while learning browser automation. It plays the Cookie Clicker game by itself: it keeps clicking the big cookie, and every few seconds it checks the store and buys the most expensive upgrade it can afford.

The bot runs for 5 minutes and then prints how many cookies per second it reached. Watching it play faster than I ever could by hand was very satisfying.

This project taught me how to read numbers from a web page, clean them up (removing commas and splitting the text), and make decisions based on them in a loop.

## How to run it

You need Python and Google Chrome:

```
pip install selenium
python python.py
```

The bot will open the game in Chrome and start clicking. Just watch it play.

Fuad Tafese — github.com/fuad-tafese-dev
