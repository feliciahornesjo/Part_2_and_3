# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Felicia Hornesjö*
- **Email:** *felicia.hornesjo@stud.hkr.com*
- **Education program:** *Bahclor program in Software Development*
- **Group in Assignment 2:** *11 a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

I think clean code is code that is easy to read and understand. It should not be more complicated than necessary. It should also be easy to test and debug. I think it is important to avoid repeating the same code and that every class and method should have a clear responsibility.

For me, good code is not just about making a program work, but also about making it easy for other people (and myself) to understand and work with it.

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

## 2 The project and its tools

- **uv:** Completely new to me. I have started to get an idea of what it is used for in a Python project, but I do not fully understand it yet.
- **poe:** New to me. I have seen how it can be used to run project tasks, but I am still learning how it works.
- **ruff:** New to me. I have got a basic idea of what it does, but I do not know all its features.
- **pytest:** I have started to understand how automated tests work and how they can be used to check the code.
- **Test coverage:** New to me. I have started to understand what it means, but I am still not completely familiar with it.
- **Markdown:** New to me. I have tried using headings, lists, code blocks and images, but I am still learning the syntax.
- **Git Bash:** Very new to me. I have started learning basic commands, such as adding files, committing and pushing changes.

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did
During the project, I used several tools to write, test and check my Python code. I used uv to run Python commands and manage the project. I used poe to run tasks such as checking the code and measuring test coverage.

I used pytest to run my tests and check that the code worked as expected. Ruff helped me find formatting problems in my code. For example, I sometimes got messages saying that my code was not formatted correctly, and Ruff helped me identify these problems.

I also used Git Bash to manage my work with Git, such as committing and pushing changes, and Markdown to write my report.
### An open question
Which tools would I keep using in my next project, and are there any tools I would replace with alternatives?

### What I think now
I would keep using pytest because it helps me check that my code works and find problems. I would also keep using Ruff because it helps me find formatting problems and keep the code consistent.

I am still learning how uv and poe work, but I can see that they make it easier to manage and run tasks in a Python project. No tool caused major problems for me, but some of them took time to understand because they were new to me.

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did

- I wrote unit tests for the Pig game using pytest, fixtures, parametrization and pytest.raises.

- I used FakeDie to control the dice rolls and test different game situations.

- My tests reached 100% line and branch coverage for src/pig/game.py.

- Despite full coverage, I found a bug when testing a score exactly equal to the goal. The game used > instead of >=. I wrote a test that failed before fixing the condition in PigGame.hold().

src/pig/game.py: if self.scores[self.player] >= self.goal

### An open question
Why can a program have 100% test coverage even though a bug still exists?

### What I think now

I learned that 100% test coverage does not mean that the code is free from bugs. It only means that all lines and branches have been tested. It does not guarantee that the tests check every possible situation or that the expected results are correct.

In my own tests, I had 100% line and branch coverage for src/pig/game.py, but there was still a bug. The game did not recognise a score exactly equal to the goal because it used > instead of >=. I only found this when I added a test for that exact situation.

This taught me that it is important to think about what the tests actually check, not just how much code they cover. I think coverage is useful, but it should not be the only way to decide if the tests are good.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did
I used Test-Driven Development (TDD) when I created the computer player for the Pig game. I worked with the three steps: Red, Green and Refactor.

First, I wrote a test to describe what the computer player should do. I used xfail for tests that were expected to fail because the functionality was not implemented yet. After that, I changed the code to make the test pass and removed the xfail mark.

I also had some tests that passed immediately. For example, some of the tests for HoldAt already passed with the existing code. To check that these tests were useful, I temporarily changed the code to make sure the tests failed when the behaviour was wrong.

After the first seven tests, I refactored the code. I gave the conditions clearer names, combined some tests using parametrization and added type hints and docstrings.

Later, I added tests for play_turn, which controls the computer player's turn. One example was testing that the computer stops rolling when it rolls a 1. Another test checked that it returns all the values rolled.

My Git history shows the different steps I took, for example the first Red commit.

### An open question
Is TDD always a good way to develop software, or can it sometimes slow down the work?

Writing the tests first helped me understand what the code should do. But sometimes it took extra time to write a test before I could start working on the actual code. I also noticed that some tests passed directly, so I had to check them in another way.

### What I think now
I think TDD is a useful way to develop software, especially when the requirements are clear. Writing the tests first helped me focus on what the program should do instead of only focusing on how to write the code.

I also think the Red, Green and Refactor steps made it easier to work in small steps. When a test failed, I could see what was missing. When it passed, I knew that the new behaviour worked for that test.

At the same time I don't think TDD is always the fastest way to get work done. It takes time to write and understand the tests, especially when you are still learning. For me the process was useful because it helped me understand both the tests and the code better.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
