# Chapter 1: Setup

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
- GitHub Copilot for AI assistance

Note: In current VS Code builds, GitHub Copilot Chat is bundled, so you usually do not need to install it separately.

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

There are many alternatives to Github Copilot for LLM coding assistance; feel free to use your favorite, but this text assumes the use of Github Copilot.

## Step 4: Configuring Python in VS Code

Follow the official [VS Code Python Quick Start guide](https://code.visualstudio.com/docs/python/python-quick-start) for detailed instructions on setting up Python on your machine and surveying the relevant features in VS Code.

## Step 5: Test Your Python Setup

1. Open the test script in VS Code: [chapter01/test_setup.py](test_setup.py)
2. Run the script by clicking the run button in the upper right corner
3. A turtle graphics window should appear with the drawing
4. Close the turtle window when done

## Step 6: Test Your Copilot Setup

1. Reopen the test script in VS Code: [chapter01/test_setup.py](test_setup.py)
2. Open the Copilot Chat panel (press `Ctrl + Alt + I` or click the Chat icon in the Activity Bar).
3. Type a question like: "What does this file do?" and press Enter.
4. If Copilot responds with an explanation of the script, your setup is working.

If Copilot does not respond, check that you are signed in to your GitHub account in VS Code and that the Copilot extension is enabled. 

## Additional Resources

- [VS Code Python Documentation](https://code.visualstudio.com/docs/python/python-tutorial)
- [Python Official Documentation](https://docs.python.org/3/)
- [GitHub Copilot Documentation](https://docs.github.com/en/copilot)

## Summary Checklist

- [ ] VS Code installed and running
- [ ] Python installed and accessible
- [ ] Python extension installed in VS Code
- [ ] GitHub Copilot installed and signed in

## Attribution

Original copyright: Copyright 2024 [Allen B. Downey](https://allendowney.com)

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
