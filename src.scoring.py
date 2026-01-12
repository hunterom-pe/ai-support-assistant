Last login: Mon Jan 12 11:12:24 on ttys001
  UW PICO 5.09                                              New Buffer




















































                                                   [ Read 1 line ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
[oh-my-zsh] Would you like to update? [Y/n] y
  UW PICO 5.09                                              New Buffer




















































                                                     [ New file ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
Updating Oh My Zsh
master

  UW PICO 5.09                                              New Buffer




















































                                                     [ New file ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
BREAKING CHANGES:

 - 871d4b9 [1password]

   `op` v1 support has been removed. Please migrate to v2 if you are affected by
   this change.

 - ed21aa1 [mise]

   Backwards compatibility for `rtx` has been removed. Please migrate to `mise`
   if you are affected by this change.

Features:

 - 35068db [jj]        Add alias for `jj abandon` (#13510)

Bug fixes:

 - 871d4b9 [1password] Remove v1 support (#13507)
 - ed21aa1 [mise]      Remove unneeded hook-env call (#13491)

Other changes:

 - a79b37b             Revert "fix(kubectl)!: change alias from `kl` to `klog` (#13204)"

You can see the changelog with `omz changelog`
         __                                     __
  ____  / /_     ____ ___  __  __   ____  _____/ /_
 / __ \/ __ \   / __ `__ \/ / / /  /_  / / ___/ __ \
/ /_/ / / / /  / / / / / / /_/ /    / /_(__  ) / / /
\____/_/ /_/  /_/ /_/ /_/\__, /    /___/____/_/ /_/
                        /____/

Hooray! Oh My Zsh has been updated!

To keep up with the latest news and updates, follow us on X: @ohmyzsh
Want to get involved in the community? Join our Discord: Discord server
Get your Oh My Zsh swag at: CommitGoods Shop
❯ ls
ai-integration           Documents                Music                    Public
Applications             Downloads                Parallels                venv
Applications (Parallels) Library                  Pictures
Desktop                  Movies                   prompt-projects
❯ cd ai-integratioin
cd: no such file or directory: ai-integratioin
❯ cd ai-integration
❯ ls
ai_support_kb         ai-support-assistant  support_rag_assistant
❯ cd ai-support-assistant
❯ touch scoring.py
❯ nano scoring.py
❯ nano policies.py
❯ mkdir tests
❯ cd tests
❯ nano test_scoring.py
❯ python3 test/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/ai-integration/ai-support-assistant/tests/test/test_scoring.py': [Errno 2] No such file or directory
❯ python3 tests/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/ai-integration/ai-support-assistant/tests/tests/test_scoring.py': [Errno 2] No such file or directory
❯ python3 test_scoring.py
Traceback (most recent call last):
  File "/Users/hunter/ai-integration/ai-support-assistant/tests/test_scoring.py", line 1, in <module>
    from scoring import calculate_confidence
ModuleNotFoundError: No module named 'scoring'
❯ python3 tests/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/ai-integration/ai-support-assistant/tests/tests/test_scoring.py': [Errno 2] No such file or directory
❯ cd
❯ python3 tests/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/tests/test_scoring.py': [Errno 2] No such file or directory
❯ python3 tests/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/tests/test_scoring.py': [Errno 2] No such file or directory
❯ cd
❯ ls
ai-integration           Documents                Music                    Public
Applications             Downloads                Parallels                venv
Applications (Parallels) Library                  Pictures
Desktop                  Movies                   prompt-projects
❯ cd ai_integration
cd: no such file or directory: ai_integration
❯ cd ai-integration
❯ ls
ai_support_kb         ai-support-assistant  support_rag_assistant
❯ cd ai-support-assistant
❯ ❯ python3 tests/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/tests/test_scoring.py': [Errno 2] No such file or directory
quote>
quote>
❯ cd ~/ai-support-assistant
cd: no such file or directory: /Users/hunter/ai-support-assistant
❯ cd ~/ai-support-assistant
cd: no such file or directory: /Users/hunter/ai-support-assistant
❯ python3 tests/test_scoring.py
Traceback (most recent call last):
  File "/Users/hunter/ai-integration/ai-support-assistant/tests/test_scoring.py", line 1, in <module>
    from scoring import calculate_confidence
ModuleNotFoundError: No module named 'scoring'
  UW PICO 5.09                                              New Buffer




















































                                                     [ New file ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
❯ python3 ~/ai-support-assistant/tests/test_scoring.py
  UW PICO 5.09                                              New Buffer




















































                                                   [ Read 1 line ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacO
  UW PICO 5.09                                              New Buffer




















































                                                   [ Read 1 line ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
S/Python: can't open file '/Users/hunter/ai-support-assistant/tests/test_scoring.py': [Errno 2] No such file or directory
❯ python3 ~/ai-support-assistant/tests/test_scoring.py
/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '/Users/hunter/ai-support-assistant/tests/test_scoring.py': [Errno 2] No such file or directory
❯ cd ~/ai-support-assistant
cd: no such file or directory: /Users/hunter/ai-support-assistant
❯ python3 tests/test_scoring.py
Traceback (most recent call last):
  File "/Users/hunter/ai-integration/ai-support-assistant/tests/test_scoring.py", line 1, in <module>
    from scoring import calculate_confidence
ModuleNotFoundError: No module named 'scoring'
❯ cd
❯ cd
❯ cd
❯ ls
ai-integration           Desktop                  Movies                   prompt-projects
ai-support-assistant     Documents                Music                    Public
Applications             Downloads                Parallels                venv
Applications (Parallels) Library                  Pictures
❯ cd ai-support-assistant
❯ python3 -m venv venv
❯ source venv/bin/activate
❯ pip install --upgrade pip
Requirement already satisfied: pip in ./venv/lib/python3.14/site-packages (25.3)
❯ pip install pytest
Collecting pytest
  Downloading pytest-9.0.2-py3-none-any.whl.metadata (7.6 kB)
  UW PICO 5.09                                              New Buffer




















































                                                   [ Read 1 line ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
Collecting iniconfig>=1.0.1 (from pytest)
  UW PICO 5.09                                              New Buffer




















































                                                   [ Read 2 lines ]
^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell
  UW PICO 5.09                                         File: src/scoring.py

def score_issue(text: str) -> int:
    return len(text)


















































^G Get Help        ^O WriteOut        ^R Read File       ^Y Prev Pg         ^K Cut Text        ^C Cur Pos
^X Exit            ^J Justify         ^W Where is        ^V Next Pg         ^U UnCut Text      ^T To Spell

