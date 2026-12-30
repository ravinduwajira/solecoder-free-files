# Homework: ten minutes, one conflict

Do it once with your own hands, and you will never be afraid of it again.

First time with Git on this computer? Tell it who you are:

    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"

**1. Make a folder, and save.** Write three of your favorite songs into `songs.txt`, one in each line.

    mkdir songs
    cd songs
    git init -b main
    git add songs.txt
    git commit -m "Add three songs"

**2. Make a branch.** Change the second song in the file. Save. Then:

    git switch -c loud
    git commit -am "Louder second song"

**3. Go back to main,** and change the same song to something different.

    git switch main
    git commit -am "Calmer second song"

**4. Merge.** There is going to be a conflict. That is the plan!

    git merge loud

**5. Solve it.** Open `songs.txt`. Keep the song you like, and delete the three lines with `<<<<<<<`, `=======` and `>>>>>>>`. Then:

    git add songs.txt
    git commit -m "Merge loud: keep the best song"
    git log --oneline --graph --all

**6. Lose everything, and get it back.** (Only do this in your practice folder.)

    git reset --hard HEAD~1
    git reflog
    git reset --hard HEAD@{1}

Look into the file. It is all there again.

---

## Answer: who did it?

Commit "Nicer color for the title", by Zoe. The message only talks about a color, but the commit also changed the opening hours. Two lessons: one topic for each commit, and look at `git diff --staged` before you save. A revert would also take back the nice color, so here it is better to fix the line and make a new commit.
