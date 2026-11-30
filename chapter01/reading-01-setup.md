# Chapter 1: Setup

**In this chapter:** [Prerequisites](#prerequisites)
· [Step 1: Install Visual Studio Code](#step-1-install-visual-studio-code)
· [Step 2: Install VS Code Extensions](#step-2-install-vs-code-extensions)
· [Step 3: Set Up GitHub Copilot](#step-3-set-up-github-copilot)
· [Step 4: Configuring Python in VS Code](#step-4-configuring-python-in-vs-code)
· [Step 5: Check Python in the Terminal](#step-5-check-python-in-the-terminal)
· [Step 6: Test Your Python Setup](#step-6-test-your-python-setup)
· [Step 7: Test Your Copilot Setup](#step-7-test-your-copilot-setup)
· [Additional Resources](#additional-resources) · [Summary Checklist](#summary-checklist)
· [Attribution](#attribution)

This chapter gets your machine, editor, and coding assistant ready. After it, you'll start writing your first Python in [Chapter 2](../chapter02/reading-02-programming-as-a-way-of-thinking.md).

## Prerequisites

Before you begin, you'll need:

- A computer with internet access
- Basic computer literacy
- A GitHub account (for GitHub Copilot access)

## Step 1: Install Visual Studio Code

Download and install VS Code from the official [VS Code website](https://code.visualstudio.com/). Follow the platform-specific installation instructions for [Windows](https://code.visualstudio.com/docs/setup/windows), [macOS](https://code.visualstudio.com/docs/setup/mac), or [Linux](https://code.visualstudio.com/docs/setup/linux).

## Step 2: Install VS Code Extensions

Open VS Code and install the following extensions:

### Automatic Extension Recommendations

This workspace includes a `.vscode/extensions.json` file that automatically recommends all necessary extensions. When you open this project in VS Code:

1. You'll see a notification panel suggesting extensions
2. Click "Install All" to install all recommended extensions at once
3. This ensures you have all the tools needed for this project

The recommended extensions include:
- Python language support and debugging
- Pylance for fast IntelliSense

> **Note:** In current VS Code builds, GitHub Copilot Chat is bundled, so you usually do not need to install it separately. You'll sign in to it in Step 3.

## Step 3: Set Up GitHub Copilot

### Sign Up for GitHub Copilot

1. **GitHub Education Students:** Access GitHub Copilot for free through [GitHub Education](https://education.github.com/)
2. **Individual Users:** Sign up at [github.com/features/copilot](https://github.com/features/copilot)
3. **Open Source Contributors:** Apply through the [GitHub Copilot for Open Source program](https://github.com/features/copilot#open-source)

### Configure Copilot in VS Code

Follow the official [VS Code Copilot setup guide](https://code.visualstudio.com/docs/setup/copilot) for detailed instructions on:
- Installing the GitHub Copilot extension
- Signing in with your GitHub account

If your VS Code version already includes GitHub Copilot Chat, focus on signing in and enabling features rather than installing Chat separately.

There are many alternatives to GitHub Copilot for LLM coding assistance; feel free to use your favorite, but this text assumes the use of GitHub Copilot.

## Step 4: Configuring Python in VS Code

Follow the official [VS Code Python Quick Start guide](https://code.visualstudio.com/docs/python/python-quick-start) for detailed instructions on setting up Python on your machine and surveying the relevant features in VS Code.

## Step 5: Check Python in the Terminal

Open VS Code's integrated terminal (menu: Terminal → New Terminal, or press ``Ctrl+` ``). Then check that Python is installed and on your PATH:

```bash
python3 --version
```

You should see a line like `Python 3.12.4`. (On Windows, the command may be `python --version` instead.) If you get "command not found" or "'python3' is not recognized", follow the [VS Code Python Quick Start](https://code.visualstudio.com/docs/python/python-quick-start) again, or use the Python extension's interpreter picker (run the "Python: Select Interpreter" command from the Command Palette).

While you're there, try the interactive interpreter (the REPL): type `python3` and press Enter, then try evaluating `1 + 1`. Exit the REPL with `Ctrl + D` (on Windows, `Ctrl + Z` followed by Enter).

## Step 6: Test Your Python Setup

1. Open the test script in VS Code: [chapter01/test_setup.py](test_setup.py)
2. Run the script by clicking the run button in the upper right corner
3. A turtle graphics window should appear with the drawing
4. Close the turtle window when done

If no window appears but the terminal check in Step 5 worked, you may be on a machine without a graphical display (for example, a remote or headless system). Python itself is fine — turtle simply needs a display to draw in.

## Step 7: Test Your Copilot Setup

1. With the test script still open in VS Code: [chapter01/test_setup.py](test_setup.py)
2. Open the Copilot Chat panel (press `Ctrl+I` — the older `Ctrl+Alt+I` still works in some builds — or click the Chat icon in the Activity Bar).
3. Type a question like: "What does this file do?" and press Enter.
4. If Copilot responds with an explanation of the script, your setup is working.

If Copilot does not respond, check that you are signed in to your GitHub account in VS Code and that the Copilot extension is enabled.

## Additional Resources

- [VS Code Python Documentation](https://code.visualstudio.com/docs/python/python-tutorial)
- [Python Official Documentation](https://docs.python.org/3/)
- [GitHub Copilot Documentation](https://docs.github.com/en/copilot)

## Summary Checklist

- [ ] VS Code installed and running
- [ ] Python installed and accessible (verified in the terminal)
- [ ] Python extension installed in VS Code
- [ ] GitHub Copilot installed and signed in
- [ ] Ran `test_setup.py` and saw the turtle window
- [ ] Asked Copilot a question and got an answer

---

[Chapter guide](../README.md#chapter-guide) · [Next: Chapter 2: Programming as a Way of Thinking →](../chapter02/reading-02-programming-as-a-way-of-thinking.md)

## Attribution

This chapter was written for this edition and is not derived from the original book.

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Copyright 2026 [Titus Klinge](https://titusklinge.com)
