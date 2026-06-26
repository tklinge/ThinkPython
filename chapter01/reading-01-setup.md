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

## Step 3: Set Up GitHub Copilot

### Sign Up for GitHub Copilot

1. **GitHub Education Students:** Access GitHub Copilot for free through [GitHub Education](https://education.github.com/)
2. **Individual Users:** Sign up at [github.com/features/copilot](https://github.com/features/copilot)
3. **Open Source Contributors:** Apply through the [GitHub Copilot for Open Source program](https://github.com/features/copilot#open-source)

### Configure Copilot in VS Code

Follow the official [VS Code Copilot setup guide](https://code.visualstudio.com/docs/setup/copilot) for detailed instructions on:
- Installing the GitHub Copilot extension
- Signing in with your GitHub account

There are many alternatives to Github Copilot for LLM coding assistance; feel free to use your favorite, but this text assumes the use of Github Copilot.

## Step 4: Configuring Python in VS Code

Follow the official [VS Code Python Quick Start guide](https://code.visualstudio.com/docs/python/python-quick-start) for detailed instructions on setting up Python on your machine and surveying the relevant features in VS Code.

## Step 5: Test Your Setup

1. Open the test script in VS Code: [thinkpython/test_turtle.py](../thinkpython/test_turtle.py)
2. Run the script by clicking the run button in the upper right corner
3. Choose a test (square, spiral, or both)
4. A turtle graphics window should appear with the drawing
5. Close the turtle window when done

**Note:** Turtle graphics require a GUI window. If you're using a remote server or headless environment, this test may not work properly.

## Next Steps

Once your setup is complete and tested:

1. **Review the Introduction** - Read [Chapter 0](00-introduction.md) to understand the learning approach
2. **Start with Chapter 1** - Begin working through the first chapter
3. **Explore the Repository** - Familiarize yourself with the notebook structure and helper modules

## Additional Resources

- [VS Code Python Documentation](https://code.visualstudio.com/docs/python/python-tutorial)
- [Python Official Documentation](https://docs.python.org/3/)
- [GitHub Copilot Documentation](https://docs.github.com/en/copilot)

## Summary Checklist

- [ ] VS Code installed and running
- [ ] Python installed and accessible
- [ ] Python extension installed in VS Code
- [ ] GitHub Copilot installed and signed in

Congratulations! You're now ready to start learning Python with Think Python and GitHub Copilot!