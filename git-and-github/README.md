# Git and GitHub in 1 Hour: free files

These files go with the SoleCoder video "Git and GitHub in 1 Hour".

| File | What is inside |
| --- | --- |
| `summary-sheet.pdf` | Every command of the hour on two pages, ready to print |
| `practice-questions.pdf` | 26 questions, with the answers on the second page |
| `homework.md` | Your ten-minute homework, step by step |
| `practice-folder/` | A small website with a real history, and a bug in it |

**Get the practice folder from the zip:** download [git-and-github-files.zip](git-and-github-files.zip?raw=true) and unpack it. The folder has its own Git history, so GitHub can't show it here.

You need Git (free, from git-scm.com). On Windows, open the folder, right-click, and choose "Open Git Bash here".

## Who did it?

The shelter's page says that it's open from 9 am to 5 am. That can't be right. Open a terminal in `practice-folder`, and find out:

1. What has happened so far? `git log --oneline`
2. Who changed that line, and in which commit? `git blame visit.txt`
3. Or search for the text: `git log -S"5 am"`
4. What else was in that commit? `git show` and its number
5. Fix it without rewriting history: change the line, and commit. (Or try `git revert`. What else does it take back?)

The answer is at the bottom of `homework.md`. Don't peek!

Broke something? Nothing is lost. Take a fresh copy.

## You may use all of it

The files were made for this video. Use them, change them, show them to your friends.

## Want to go on?

I'm building SoleCoder, an Android app where you learn by playing. It has a course for Python, and a course for SQL. The first parts of every course are free, and one payment unlocks the rest. The video's description has the latest news about it.

Know the why. Master the how.
