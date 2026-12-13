**EXTRACTOR**
A clicker game where you extract juice, kinda :D

This game is the complete build and most of the features have already been implemented. 
The game is running on web via pygbag module.

**Installation**

You need Python 3 (tested with 3.12) and Git.
'''
git clone <https://github.com/ZETA-Samuel/extractor.git> extractor
cd extractor
pip install pygame-ce
python main.py
'''

**Building for the browser**

The browser version is built with pygbag. Pygbag packs everything inside the game folder, so keep virtual environments (such as .venv) outside it.

From the extractor folder:
'''
pip install pygbag
cd ..
python -m pygbag extractor
'''
Then open http://localhost:8000.


Inspiration:
I was inspired to make this game after I got addicted to a game like this in crazygames. 
I feel like the game is pretty enjoyable even though it ends pretty quickly. I like how the artwork came together.
I could add like a progression bar to show how far the player has gotton and I could also add sound effects but I don't have time left.

**Publish with GitHub Pages**

Push to the `main` branch and the workflow in `.github/workflows/pages.yml` will build and deploy the game. In the repository's **Settings → Pages**, set **Build and deployment → Source** to **GitHub Actions**. The published game is at <https://zeta-samuel.github.io/extractor/>; the GitHub repository URL itself displays this README.

PyTMX 3.32 is included in the repository under pytmx/ because Pygbag's browser package catalog does not provide it. Its LGPL license is included in PyTMX-3.32.dist-info/.

**GAMEPLAY**:
![counter+Game](assets/proof_1.png)
![GAMEPLAY](assets/proof_2.png)


**CONTROLS**
Mouse-click: For literally everything!

**GOAL**
Reach max level!!!

Note: Those are all the features that I have added. If you have any advise or suggestion, feel free to reach out.
You can also use the assets or the code copyright free as this preject consists of MIT lisence.

Theme: Juicy
