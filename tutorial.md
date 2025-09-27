# Self-Modifying Code Tutorial: Building the save_contacts() Function

## Overview

This tutorial will teach you how to create **self-modifying code** - a program that can edit its own source code while running! You'll learn advanced Python concepts including file I/O, text parsing, and dynamic code generation.

## The Three Versions

### **src-v1.py - Basic Version**
- Complete contact manager with Rich formatting
- The `save_contacts()` function only contains `pass`
- Changes are **not saved** - when you restart the program, any added contacts disappear
- Perfect baseline to see the difference

### **src-v2.py - Tutorial Template**
- Same contact manager functionality
- The `save_contacts()` function has **detailed comments** but no code
- This is your **working file** - you'll add code here following this tutorial
- Currently behaves like v1 (no persistence)

### **src-v3.py - Complete Implementation**
- Full self-modifying `save_contacts()` function
- Changes **persist permanently** by rewriting the source code
- Your **reference file** - copy code snippets from here
- The final goal of this tutorial

---

### Prerequisites

Please install the Rich Python library with the following comment.   Rich is not really necessary for this project, but it does provide a colourful interface for the user. If it weren't present, the application would still work and the tutorial would still be meaningful, however, it makes the application appear more professional.

```bash
pip install rich
```

## Part 1: Testing the Versions

### Step 1: Test src-v1.py (Basic Version)
```bash
python src-v1.py
```

1. **Add a new contact** (option 2) - try adding yourself
2. **View all contacts** (option 1) - see your new contact listed
3. **Exit the program** (option X)
4. **Run it again** - notice your contact is **gone**!

This shows that without persistence, data only exists in memory while the program runs.

### Step 2: Test src-v3.py (Complete Version)
```bash
python src-v3.py
```

1. **Add a new contact** (option 2) - add the same person again
2. **View all contacts** (option 1) - see your contact listed
3. **Exit the program** (option X)
4. **Run it again** - your contact is **still there**!
5. **Open src-v3.py in a text editor** - you'll see your contact is now permanently written into the Python code!

This demonstrates the power of self-modifying code - the program rewrites itself to save data.

---

## Part 2: Implementation Tutorial

Now you'll implement the self-modifying functionality step by step in src-v2.py.

**IMPORTANT:** Keep src-v3.py open in another window/tab for reference. You'll be copying code from v3 into v2.

### Step 1: Get the File Path

**Find this comment in src-v2.py:**
```python
# Get the full path to the currently running Python file
# __file__ is a built-in variable that contains the path to the current script
```

**Copy this line from src-v3.py and paste it under the comment:**
```python
file_full_path = os.path.abspath(__file__)
```

**What this does:**
- `__file__` is a special Python variable that contains the path to the current script
- `os.path.abspath()` converts it to a full absolute path (like `/Users/name/src/src-v2.py`)
- We store this in `file_full_path` so we know exactly which file to modify
- This is crucial because the program needs to edit itself!

**Why we need this:** The program must know its own location to read and rewrite its source code.

---

### Step 2: Read the Python File

**Find this comment in src-v2.py:**
```python
# Read the current Python file content
```

**Copy these lines from src-v3.py:**
```python
try:
    # Read the current Python file content
    with open(file_full_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
```

**What this does:**
- `with open()` safely opens the Python file for reading
- `'r'` means read mode (we're not changing anything yet)
- `encoding='utf-8'` ensures proper handling of special characters and emojis
- `file.readlines()` reads the entire file and returns a list where each element is one line
- The `try:` starts error handling (we'll add the `except` later)

**Example:** If your file has 200 lines, `lines` will be a list with 200 elements like:
```python
lines[0] = "#!/usr/bin/env python3\n"
lines[1] = '"""\n'
lines[41] = 'contacts = {\n'
...
```

**Why this works:** By reading the source code as text, we can analyze and modify it like any other text file.

---

### Step 3: Initialize Search Variables

**Find this comment in src-v2.py:**
```python
# Find the start and end of the contacts dictionary
```

**Copy these lines from src-v3.py:**
```python
# Find the start and end of the contacts dictionary
start_line = None
end_line = None
brace_count = 0
in_contacts = False
```

**What each variable does:**
- `start_line = None`: Will store the line number where `contacts = {` appears
- `end_line = None`: Will store the line number where the dictionary ends with `}`
- `brace_count = 0`: Counts opening `{` minus closing `}` braces to track nesting
- `in_contacts = False`: Flag that tells us if we're currently inside the contacts dictionary

**Why we need these:** To replace just the contacts dictionary (not the entire file), we need to know exactly which lines contain it.

---

### Step 4: The Search Loop

**Find this comment in src-v2.py:**
```python
# Loop through each line of the Python file to find the contacts dictionary
# enumerate() gives us both the line number (i) and the line content (line)
# We need to find the START and END line numbers of the contacts dictionary
```

**Copy this code from src-v3.py:**
```python
for i, line in enumerate(lines):
    # Look for the contacts dictionary declaration line: "contacts = {"
    if line.strip().startswith('contacts = {'):
        # Found the start! Record this line number
        start_line = i
        in_contacts = True  # Flag that we're now inside the dictionary

        # Count braces on this line: opening braces (+) minus closing braces (-)
        # Example: "contacts = {" has 1 opening, 0 closing, so brace_count = 1
        brace_count = line.count('{') - line.count('}')

        # EDGE CASE: Check if it's a single-line dictionary (unlikely but possible)
        # Example: contacts = {"alice": {...}, "bob": {...}}
        # If brace_count is 0, all braces balanced on one line - we're done!
        if brace_count == 0:
            end_line = i
            break
        continue  # Move to next line to keep looking for the end

    # BRACE TRACKING: If we're inside the contacts dictionary, keep counting braces
    # We add the net braces from each line to our running total
    if in_contacts:
        brace_count += line.count('{') - line.count('}')

        # When brace_count reaches 0, we've found all matching braces
        # This means we've found the line with the final closing brace
        if brace_count == 0:
            end_line = i  # Record the line number where dictionary ends
            break         # Stop searching - we found what we needed!
```

**How the brace counting algorithm works:**

Let's trace through your file:
```python
Line 41: contacts = {              # brace_count = 1 (one { found)
Line 42:     "alice": {...},       # brace_count = 1 + 1 - 1 = 1 (still inside)
Line 43:     "bob": {...},         # brace_count = 1 + 1 - 1 = 1 (still inside)
Line 44:     "charlie": {...},     # brace_count = 1 + 1 - 1 = 1 (still inside)
Line 45:     "diana": {...},       # brace_count = 1 + 1 - 1 = 1 (still inside)
Line 46:     "evan": {...}         # brace_count = 1 + 1 - 1 = 1 (still inside)
Line 47: }                         # brace_count = 1 + 0 - 1 = 0 (END FOUND!)
```

**Why this works:** When `brace_count` returns to 0, all opening braces have been matched with closing braces, meaning we've found the complete dictionary.

**The `enumerate()` function:** This gives us both the line number (`i`) and the line content (`line`) in one loop, which is perfect for tracking positions in the file.

---

### Step 5: Error Checking

**Find this comment in src-v2.py:**
```python
# ERROR CHECKING: Make sure we found both the start AND end of the dictionary
# start_line = None means we never found "contacts = {"
# end_line = None means we found the start but never found the matching closing brace
# If either is missing, we cannot safely modify the file, so we abort
```

**Copy this code from src-v3.py:**
```python
if start_line is None or end_line is None:
    console.print("[red]❌ Error: Could not locate contacts dictionary in file![/red]")
    return  # Exit the function without modifying anything
```

**What this prevents:**
- **File corruption:** If we can't find the dictionary boundaries, we shouldn't modify anything
- **Infinite loops:** If the brace counting failed, we need to know about it
- **Silent failures:** Better to show an error than to appear to work but do nothing

**The two error conditions:**
1. `start_line is None`: We never found the line with `contacts = {`
2. `end_line is None`: We found the start but never found the matching closing brace

**Safety first:** This check ensures we never accidentally damage the source code.

---

### Step 6: Code Generation - Setup

**Find this comment in src-v2.py:**
```python
# CODE GENERATION PHASE: Create new Python dictionary code from current contacts data
# We build the dictionary as properly formatted Python source code strings
```

**Copy this code from src-v3.py:**
```python
new_contacts_lines = []  # List to hold each line of the new dictionary

# Start the dictionary with opening line and brace
new_contacts_lines.append("contacts = {\n")
```

**What we're building:** We're creating a list of strings that will become the new contacts dictionary in the Python file.

**Example of what `new_contacts_lines` will contain:**
```python
new_contacts_lines[0] = "contacts = {\n"
new_contacts_lines[1] = '    "alice": {"first_name": "Alice", "phone": "555-0101", "email": "alice@email.com"},\n'
new_contacts_lines[2] = '    "bob": {"first_name": "Bob", "phone": "555-0102", "email": "bob@email.com"},\n'
# ... more contacts
new_contacts_lines[-1] = "}\n"
```

---

### Step 7: Code Generation - Contact Loop

**Find this comment in src-v2.py:**
```python
# Loop through each contact and convert to Python code
# sorted() ensures contacts appear in alphabetical order (consistent output)
```

**Copy this code from src-v3.py:**
```python
for key in sorted(contacts.keys()):
    contact = contacts[key]  # Get the contact info dictionary

    # Build a properly formatted Python dictionary line with:
    # - 4 spaces for indentation
    # - Double quotes around strings (escaped as \" inside f-string)
    # - Proper dictionary syntax with nested braces {{ }}
    # - Trailing comma for clean formatting
    line = f'    "{key}": {{"first_name": "{contact["first_name"]}", "phone": "{contact["phone"]}", "email": "{contact["email"]}"}},\n'
    new_contacts_lines.append(line)
```

**Breaking down the f-string:**
```python
f'    "{key}": {{"first_name": "{contact["first_name"]}", "phone": "{contact["phone"]}", "email": "{contact["email"]}"}},\n'
```

**Part by part:**
- `f'...'`: f-string for variable substitution
- `    `: Four spaces for proper Python indentation
- `"{key}"`: The contact key (like "alice") in quotes
- `{{` and `}}`: Escaped braces that become literal `{` and `}` in the output
- `"first_name": "{contact["first_name"]}"`: Nested dictionary with actual values
- `,\n`: Trailing comma and newline for clean formatting

**Why we sort:** `sorted(contacts.keys())` ensures contacts appear alphabetically, making the generated code consistent and readable.

**Example output line:**
```python
    "alice": {"first_name": "Alice", "phone": "555-0101", "email": "alice@email.com"},
```

---

### Step 8: Code Generation - Finish Dictionary

**Find this comment in src-v2.py:**
```python
# Close the dictionary with the final closing brace
```

**Copy this code from src-v3.py:**
```python
new_contacts_lines.append("}\n")
```

**Simple but crucial:** This closes the Python dictionary syntax. Without it, the generated code would have invalid syntax.

---

### Step 9: File Reconstruction

**Find this comment in src-v2.py:**
```python
# FILE RECONSTRUCTION PHASE: Build the complete new file content
# We take 3 parts and combine them:
# 1. Everything BEFORE the contacts dictionary (lines 0 to start_line-1)
# 2. Our new contacts dictionary (the lines we just generated)
# 3. Everything AFTER the contacts dictionary (lines end_line+1 to end of file)
# This preserves all imports, functions, comments - only replacing the contacts
```

**Copy this code from src-v3.py:**
```python
new_file_content = lines[:start_line] + new_contacts_lines + lines[end_line + 1:]
```

**This is the magic line!** It combines three parts using list concatenation:

**Visual representation:**
```python
Original file:
lines[0:41]     ← Everything before contacts (imports, comments, etc.)
lines[41:47]    ← OLD contacts dictionary (we're replacing this)
lines[47:end]   ← Everything after contacts (all functions, main(), etc.)

New file:
lines[0:41]         ← Keep the beginning unchanged
new_contacts_lines  ← Insert our generated dictionary
lines[47:end]       ← Keep the end unchanged
```

**List slicing breakdown:**
- `lines[:start_line]`: From beginning to just before contacts dictionary
- `new_contacts_lines`: Our freshly generated dictionary
- `lines[end_line + 1:]`: From just after the old dictionary to the end

**Result:** A complete Python file with only the contacts dictionary updated!

---

### Step 10: Write the File

**Find this comment in src-v2.py:**
```python
# WRITE PHASE: Save the modified content back to the original Python file
# This overwrites the entire file with our reconstructed version
# 'w' mode truncates (empties) the file first, then writes new content
# encoding='utf-8' ensures proper handling of special characters
```

**Copy this code from src-v3.py:**
```python
with open(file_full_path, 'w', encoding='utf-8') as file:
    file.writelines(new_file_content)  # Write all lines at once
```

**What happens here:**
1. `with open(file_full_path, 'w')`: Opens the Python file for **writing** (this will erase the current contents!)
2. `'w'` mode: **Write mode** - truncates (empties) the file first, then writes new content
3. `file.writelines(new_file_content)`: Writes all lines from our list at once
4. `encoding='utf-8'`: Ensures emojis and special characters are handled correctly

**The moment of truth:** This is where the program actually modifies itself! After this line executes, the Python source code file contains the updated contacts.

**Safety note:** This completely replaces the file content, which is why our reconstruction in Step 9 was so important.

---

### Step 11: Success Message

**Find this comment in src-v2.py:**
```python
# SUCCESS! The Python file now contains the updated contacts dictionary
# Next time the program runs, it will load the modified contacts
# Note: This is advanced/experimental - normally you'd save to a separate data file
```

This comment explains what just happened - no code needed here!

---

### Step 12: Exception Handling

**Find this comment in src-v2.py:**
```python
# EXCEPTION HANDLING: Catch any errors that might occur during file operations
# Possible errors include:
# - FileNotFoundError: The Python file was deleted/moved while running
# - PermissionError: No write permission to modify the file
# - IOError: Disk full, network drive disconnected, etc.
# - Any other unexpected error during parsing or file operations
```

**Copy this code from src-v3.py:**
```python
except Exception as e:
    # Display a user-friendly error message instead of crashing the program
    # str(e) converts the exception to a readable error message
    console.print(f"[red]❌ Error saving contacts: {str(e)}[/red]")
    # Note: The function exits here, so contacts remain in memory but unsaved
```

**Why exception handling matters:**
- **File operations can fail:** No disk space, no permissions, file locked by another program
- **Graceful degradation:** Instead of crashing, show an error and continue
- **User experience:** The program keeps working even if saving fails
- **Debugging:** `str(e)` shows the actual error message for troubleshooting

**What `Exception as e` catches:**
- `FileNotFoundError`: Someone deleted the file while the program was running
- `PermissionError`: No write permission (common on shared systems)
- `IOError`: Disk full, network issues, hardware problems
- Any other unexpected error during file operations

---

### Step 13: Remove the pass Statement

**Find this line at the end of the save_contacts function:**
```python
pass
```

**Delete it!** We now have actual code, so we don't need the placeholder anymore.

---

## Part 3: Testing Your Implementation

### Test Your Work

1. **Save src-v2.py** with all your changes
2. **Run your version:**
   ```bash
   python src-v2.py
   ```
3. **Add a contact** and exit
4. **Run it again** - your contact should persist!
5. **Open src-v2.py in a text editor** - you should see your contact written into the code!

### Troubleshooting

**If it doesn't work:**
- Compare your src-v2.py with src-v3.py line by line
- Check indentation (Python is picky about spaces)
- Look for missing colons `:` or brackets
- Make sure you removed the `pass` statement

**If you see error messages:**
- Read the error carefully - it usually tells you the line number
- Check that all quotes are properly matched
- Verify all parentheses and braces are balanced

---

## Conclusion

Congratulations! You've just implemented **self-modifying code** - one of the most advanced programming concepts. Your program can now:

1. **Read its own source code** as text
2. **Parse and understand** the structure
3. **Generate new Python code** dynamically
4. **Rewrite itself** to persist data

### Key Concepts You Learned

- **File I/O:** Reading and writing files with Python
- **Text Processing:** Parsing source code and finding patterns
- **String Manipulation:** Building formatted code with f-strings
- **List Operations:** Slicing, concatenation, and manipulation
- **Error Handling:** Graceful failure and user feedback
- **Python Introspection:** Using `__file__` and `os.path`

### Why This Matters

While self-modifying code is rare in production (usually data goes in databases or JSON files), this exercise teaches crucial programming skills:

- **Problem decomposition:** Breaking complex tasks into steps
- **Algorithm design:** Creating systematic approaches to problems
- **Debugging:** Working through complex interactions
- **Code organization:** Managing multi-step processes
- **Safety considerations:** Preventing data corruption

### Next Steps

Try enhancing your implementation:
- Add backup functionality before modifying the file
- Implement version control for the contacts
- Add data validation before writing
- Create a rollback feature if something goes wrong

You now understand one of the most fascinating aspects of programming - code that writes code!