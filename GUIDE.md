# How to work on your project

- **Part 1:** set up your team. Please notice that only one person has to do this.
- **Part 2:** get the code. Everyone does this.
- **Part 3:** finish a card! Try to parallelize work and pair-program (two people, one laptop, one card). You will merge your work.

## What is in this repo

| File | What it's for |
|---|---|
| `README.md` | Your project and a list of card ideas |
| `parts/` | **You work here.** One file for each card |
| `style.css` | How the page looks |
| `test_parts.py` | Your tests |
| `page.py` | Puts all the parts together |
| `data.py` | Gets the information. It's finished |
| `make_page.py` | Saves the page on your laptop, so you can look at it |
| `lambda_function.py` | For the cloud. You don't need to change it |

## Part 1: set up your team

One person clicks. Everyone else: read the cards in `README.md` together and choose the first three.

### 1. Make your team's repo

Open your project's page on GitHub. Click **Use this template**, then **Create a new repository**.

![Use this template menu with Create a new repository](guide/01-use-template.png)

- **Owner:** `BU-LEAP-2027`. IMPORTANT: Don't choose your own account, or your page can't go online.
- **Repository name:** pick a name for your team, for example `aurora-stargazers`. It has to start with `aurora-`. Tell me the name before you create the repo: I have to make your page on AWS first. It needs exactly the same name.
- Choose **Public** visibility. IMPORTANT: this means your code is publicly viewable. If you are using API keys (passwords for programs), do not push them to GitHub. There exist specific crawlers (bots that roam the internet) whose entire reason to exist is to find those keys and use them on your bill! Only applies if you are using API keys.

Then click **Create repository**.

![Organization, repository name and Public visibility](guide/02a-repository-details.png)
![Create repository button](guide/02b-create-repository.png)

### 2. Invite your teammates

In your new repo, click **Settings**, then **Collaborators and teams** on the left. Click **Add people**, type a teammate's GitHub username, choose the **Write** role and click **Add selection**. Do this for everyone.

![Settings, Collaborators and teams, Add people](guide/03-add-people.png)

![Write selected for octocat](guide/04-write-role.png)

Teammates: if you get an email or a notification from GitHub, accept the invitation.

### 3. Check that the tests are green

Click **Actions**. GitHub already ran the tests of your new repo. A green tick means that everything works. A yellow dot means wait.

![Green check beside the initial commit in Actions](guide/05-green-tests.png)

### 4. Protect `main`

`main` is the version that everybody sees. This rule makes sure that nobody breaks it by accident: every change needs green tests and one teammate who reads the changes and makes sure everything works as needed.

Due to the nature of this being a Day 3 project, you may use review from your teammate in order to get this approved. Usually the reviewer is someone who has a good idea of the code you changed but does not work with you specifically: this helps to avoid bias, and a fresh pair of eyes catches any questionable decisions. But today we are trying to move fast, so your pair programming teammate can approve your request. If you can, try to get someone else to review your code (e.g. two pairs finished at the same time). You do not have to review code in great detail, get the general picture, and move forward. DO NOT be scared to reject code: leave comments and explain why it is rejected. It's a normal part of engineering... just don't be tooooo pedantic!

1. Click **Settings**, then **Rulesets** on the left and **Rulesets** again below it. Click **New ruleset**, then **New branch ruleset**.
2. **Ruleset name:** `protect main`. **Enforcement status:** **Active**.
3. Under **Target branches**, click **Add target**, then **Include default branch**.
4. Tick **Require a pull request before merging** and set **Required approvals** to **1**.
5. Tick **Require status checks to pass**. Click **Add checks**, type `test` and choose it.
6. Click **Create** at the bottom.

![New branch ruleset in the New ruleset menu](guide/06-new-ruleset.png)

![Active protect main ruleset targeting the default branch](guide/07-protect-main.png)

![Pull requests require one approval](guide/08a-approval.png)
![Required status checks include test from GitHub Actions](guide/08b-status-check.png)

### 5. Make your Kanban board

1. In your repo, click **Projects**, then **New project**. Choose **Board** and name it after your team.
2. You get three columns: **Todo**, **In Progress** and **Done**.
3. If your teammates can't change the board: open it, click the three dots at the top right, then **Settings**, then **Manage access** and invite them with the **Write** role.

![New board named aurora-team-test](guide/09-new-board.png)

![Empty board with Add item under Todo](guide/10-empty-board.png)

### 6. Fill your board

Which cards did your team choose from `README.md`? Put them on the board and add your own.

1. At the bottom of **Todo**, click **Add item**. Type what the card is, for example `Show the speed` and press **Cmd+Enter** (on Windows: **Ctrl+Enter**). If you press only Enter, GitHub makes an issue. That works too.
2. Click the card and write when it's done. For example: "The page shows the speed in km/h."
3. Every pair takes **one** card: open it, put both names under **Assignees** and move it to **In Progress**.

![Show the speed with its completion condition and assignee](guide/11-speed-card.png)

![Three cards in Todo and Show the speed in In Progress](guide/12-in-progress.png)

A good card takes less than half an hour. If it's bigger, cut it into two.

## Part 2: get the code

Everyone does this on their own laptop.

1. On your team's page on GitHub, click the green **Code** button and copy the address.
2. In PyCharm: **File -> New -> Project from Version Control**. Paste the address and click **Clone**.
3. If PyCharm offers to create an environment, say yes.
4. Right-click `make_page.py` and choose **Run**. Then open `page.html` in your browser. You should see your project's page.

![Code menu with HTTPS and the copy button](guide/13-clone-https.png)

![Clone Repository with the HTTPS address and Clone button](guide/14-clone.png)

## Part 3: finish a card

**Work in pairs:** one of you types, the other reads along, looks for mistakes and asks the AI. Swap after every card! (A group of three works too.)

### 1. Get the newest code

Your teammates are changing the code too. In PyCharm, switch to `main`: click the branch name at the top, choose `main`, then **Checkout**. Then choose **Git -> Pull**.

### 2. Make a branch

Click the branch name at the top again, then **New Branch**. Name it after your card, for example `speed`. A branch is your own copy and you can't break anything for the others.

![Current branch in the top toolbar](guide/15a-branch-menu.png)
![New Branch in the branch menu](guide/15b-new-branch.png)

### 3. Do your card

Change your file, for example `parts/speed.py`. Run `make_page.py` and look at the page. Not happy? Change it again.

### 4. Commit and push

Choose **Git -> Commit**. Tick your file, write what you did and click **Commit and Push**.

![Only speed.py checked with Show the speed as the message](guide/16-commit.png)

### 5. Open a pull request

A pull request asks your team: can my branch go into `main`? Open your repo on GitHub. Click **Compare & pull request** in the yellow bar, write one sentence about your change and click **Create pull request**.

![Compare & pull request beside the recent push](guide/17-compare.png)

![Pull request from speed into main with its description](guide/18-pull-request.png)

### 6. A teammate reads it

Ask your partner, or even better, someone from another pair. They open the pull request on their own laptop and click **Files changed**. Red lines are old and green lines are new. If they understand it and like it, they click the green **Submit review** button at the top right, choose **Approve** and submit.

You can't approve your own pull request.

![Files changed with the speed.py diff and Submit review](guide/19-files-changed.png)

### 7. Merge it

When the tests are green and a teammate approved it, click **Merge pull request**, then **Confirm merge**. After a minute or two, your page is updated. The address is in **Actions**: click the newest run and look at the summary.

![Passing test and Merge pull request button](guide/20-merge.png)

### 8. Move your card

Drag it to **Done**. Tell your team and take the next card. Don't forget to swap!

## Want to use a library?

A library is code that somebody else wrote and you can import it. Some come with Python, like `json` and `datetime`: just import those. For any other library, for example `requests`:

1. Add its name on a new line in `requirements.txt`. GitHub reads this file and sends the library to AWS together with your code.
2. Install it on your laptop: open the **Terminal** in PyCharm and run `python -m pip install -r requirements.txt`.
3. Commit `requirements.txt` together with your code and open a pull request as always. Don't forget to tell your teammates: after they pull, they have to do step 2 too.

Ask me before you use `pandas` or `matplotlib`: they are too big for our pages on AWS. For charts, maps and 3D, ask your AI for a JavaScript library that you add with a `<script>` line. The visitor's browser loads it, so you can skip these three steps.

## When something goes wrong

| What you see | What to do |
|---|---|
| **This branch has conflicts** | You and a teammate changed the same line. Raise your hand the first time and we solve it together |
| A red cross next to the tests | Click it and find the line that starts with `E`. Fix it, then commit and push again. The pull request updates itself |
| GitHub refuses your push to `main` | That's the rule from Part 1. Make a branch and commit there |
| Your page doesn't change online | Look in **Actions**, specifically in the `deploy` task. A yellow dot means wait and a red cross means nothing went online |
