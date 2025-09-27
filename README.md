# Self-Modifying Code Tutorial

Learn how to create programs that can modify their own source code! This educational project demonstrates advanced Python concepts through a contact manager application that saves data by rewriting itself.

## What You'll Learn

- **Self-modifying code** - Programs that edit their own source files
- **File I/O and introspection** - Reading and writing Python files programmatically
- **Text parsing** - Finding and modifying specific code sections
- **Rich terminal formatting** - Beautiful command-line interfaces
- **Error handling** - Safe file operations and graceful failure
- **Code generation** - Dynamically creating valid Python syntax

## Getting Started

### Prerequisites

Please install the Rich Python library with the following comment.   Rich is not really necessary for this project, but it does provide a colourful interface for the user. If it weren't present, the application would still work and the tutorial would still be meaningful, however, it makes the application appear more professional.

```bash
pip install rich
```

### Project Structure

This tutorial uses three progressive versions:

- **`src-v1.py`** - Complete contact manager with beautiful UI, but no data persistence
- **`src-v2.py`** - Tutorial template with detailed comments - **this is where you'll work**
- **`src-v3.py`** - Complete implementation showing the final solution

### How to Use This Tutorial

1. **Read and explore** `src-v1.py` and `src-v3.py` to understand the difference between non-persistent and persistent versions
2. **Don't modify** these reference files - they show the before and after states
3. **Work in** `src-v2.py` - this is your coding file with step-by-step comments
4. **Follow** the detailed guide in `tutorial.md` for implementation steps
5. **Reference** `explanation.md` for technical deep-dive into how it works

### Quick Demo

**Test the basic version (no persistence):**
```bash
python src-v1.py
# Add a contact, exit, run again - contact is gone!
```

**Test the complete version (with persistence):**
```bash
python src-v3.py
# Add a contact, exit, run again - contact persists!
# Check the source file - your contact is written into the code!
```

**Your mission:**
Make `src-v2.py` work like `src-v3.py` by implementing the `save_contacts()` function following the tutorial guide.

## The Challenge

The core challenge is implementing a `save_contacts()` function that:
- Reads its own Python source code
- Locates the contacts dictionary in the code
- Replaces it with updated contact data
- Safely rewrites the file

This creates a program that permanently saves data by modifying its own source code!

## Educational Value

While self-modifying code is rarely used in production (data typically goes in databases or JSON files), this project teaches valuable programming concepts:

- **Problem decomposition** - Breaking complex tasks into manageable steps
- **Algorithm design** - Creating systematic approaches to file parsing
- **Safety considerations** - Preventing data corruption through careful validation
- **Advanced Python features** - File introspection, dynamic code generation
- **Error handling** - Robust file operations with graceful failure modes

## Getting Help

- **Stuck?** Compare your `src-v2.py` with the complete `src-v3.py`
- **Want details?** Read `explanation.md` for line-by-line breakdown
- **Need guidance?** Follow `tutorial.md` for step-by-step instructions

Happy coding! 🚀