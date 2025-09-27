#!/usr/bin/env python3
"""
SRC.PY - Simple Contact Manager with Rich Formatting

A beautiful command-line contact management application demonstrating:
- Basic Python dictionary operations (CRUD)
- Rich library for beautiful terminal formatting
- Menu-driven user interface
- Input validation and error handling

REQUIREMENTS:
    pip install rich

The Rich library provides:
- Colored text and styling
- Beautiful tables
- Bordered panels
- Enhanced input prompts
- Professional terminal formatting

Author: Created for educational purposes
"""

# Rich library imports - these provide beautiful terminal formatting
from rich.console import Console  # Main console object for printing rich content
from rich.table import Table      # Creates formatted tables with borders and colors
from rich.panel import Panel      # Creates bordered boxes/panels for content
from rich.prompt import Prompt    # Enhanced input prompts with validation
from rich.text import Text        # Styled text objects
from rich import box              # Different border styles (ROUNDED, DOUBLE_EDGE, etc.)

# Standard library imports for file operations
import os                         # Operating system interface
import sys                        # System-specific parameters and functions

# Create the main console object - this handles all Rich output
console = Console()

# Sample contact data - dictionary with nested dictionaries
# Key = lowercase name for easy lookups, Value = contact info dictionary
contacts = {
    "alice": {"first_name": "Alice", "phone": "555-0101", "email": "alice@email.com"},
    "bob": {"first_name": "Bob", "phone": "555-0102", "email": "bob@email.com"},
    "charlie": {"first_name": "Charlie", "phone": "555-0103", "email": "charlie@email.com"},
    "diana": {"first_name": "Diana", "phone": "555-0104", "email": "diana@email.com"},
    "evan": {"first_name": "Evan", "phone": "555-0105", "email": "evan@email.com"}
}

def save_contacts():
    """Save contacts back to the Python file itself - self-modifying code!"""
    # Get the full path to the currently running Python file
    # __file__ is a built-in variable that contains the path to the current script
    file_full_path = os.path.abspath(__file__)

    try:
        # Read the current Python file content
        with open(file_full_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        # Find the start and end of the contacts dictionary
        start_line = None
        end_line = None
        brace_count = 0
        in_contacts = False

        # SEARCH PHASE: Lines 67-85 find where the contacts dictionary begins and ends
        # We scan through every line looking for "contacts = {" and then track braces
        # to find the matching closing brace - this gives us the line numbers to replace

        # Loop through each line of the Python file to find the contacts dictionary
        # enumerate() gives us both the line number (i) and the line content (line)
        # We need to find the START and END line numbers of the contacts dictionary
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

        # ERROR CHECKING: Make sure we found both the start AND end of the dictionary
        # start_line = None means we never found "contacts = {"
        # end_line = None means we found the start but never found the matching closing brace
        # If either is missing, we cannot safely modify the file, so we abort
        if start_line is None or end_line is None:
            console.print("[red]❌ Error: Could not locate contacts dictionary in file![/red]")
            return  # Exit the function without modifying anything

        # CODE GENERATION PHASE: Create new Python dictionary code from current contacts data
        # We build the dictionary as properly formatted Python source code strings
        new_contacts_lines = []  # List to hold each line of the new dictionary

        # Start the dictionary with opening line and brace
        new_contacts_lines.append("contacts = {\n")

        # Loop through each contact and convert to Python code
        # sorted() ensures contacts appear in alphabetical order (consistent output)
        for key in sorted(contacts.keys()):
            contact = contacts[key]  # Get the contact info dictionary

            # Build a properly formatted Python dictionary line with:
            # - 4 spaces for indentation
            # - Double quotes around strings (escaped as \" inside f-string)
            # - Proper dictionary syntax with nested braces {{ }}
            # - Trailing comma for clean formatting
            line = f'    "{key}": {{"first_name": "{contact["first_name"]}", "phone": "{contact["phone"]}", "email": "{contact["email"]}"}},\n'
            new_contacts_lines.append(line)

        # Close the dictionary with the final closing brace
        new_contacts_lines.append("}\n")

        # FILE RECONSTRUCTION PHASE: Build the complete new file content
        # We take 3 parts and combine them:
        # 1. Everything BEFORE the contacts dictionary (lines 0 to start_line-1)
        # 2. Our new contacts dictionary (the lines we just generated)
        # 3. Everything AFTER the contacts dictionary (lines end_line+1 to end of file)
        # This preserves all imports, functions, comments - only replacing the contacts
        new_file_content = lines[:start_line] + new_contacts_lines + lines[end_line + 1:]

        # WRITE PHASE: Save the modified content back to the original Python file
        # This overwrites the entire file with our reconstructed version
        # 'w' mode truncates (empties) the file first, then writes new content
        # encoding='utf-8' ensures proper handling of special characters
        with open(file_full_path, 'w', encoding='utf-8') as file:
            file.writelines(new_file_content)  # Write all lines at once

        # SUCCESS! The Python file now contains the updated contacts dictionary
        # Next time the program runs, it will load the modified contacts
        # Note: This is advanced/experimental - normally you'd save to a separate data file

    # EXCEPTION HANDLING: Catch any errors that might occur during file operations
    # Possible errors include:
    # - FileNotFoundError: The Python file was deleted/moved while running
    # - PermissionError: No write permission to modify the file
    # - IOError: Disk full, network drive disconnected, etc.
    # - Any other unexpected error during parsing or file operations
    except Exception as e:
        # Display a user-friendly error message instead of crashing the program
        # str(e) converts the exception to a readable error message
        console.print(f"[red]❌ Error saving contacts: {str(e)}[/red]")
        # Note: The function exits here, so contacts remain in memory but unsaved

def show_all_contacts():
    """Display all contacts in a beautiful Rich table"""
    # Check if dictionary is empty
    if not contacts:
        # Rich colored text: [color]text[/color] format
        console.print("[yellow]No contacts found![/yellow]")
        return

    # Create a Rich Table with title and rounded borders
    # box.ROUNDED gives nice curved corner borders
    table = Table(title="📞 All Contacts", box=box.ROUNDED)

    # Add columns with colors and fixed widths
    # style parameter colors the entire column
    table.add_column("#", style="cyan", width=3)        # Row number
    table.add_column("Name", style="magenta", width=12)  # First name
    table.add_column("Phone", style="green", width=14)   # Phone number
    table.add_column("Email", style="blue", width=25)    # Email address

    # Iterate through dictionary items with enumerate for numbering
    # enumerate(iterable, start=1) gives us (1, item), (2, item), etc.
    # We use _ for the key since we don't need it, only the contact data
    for i, (_, contact) in enumerate(contacts.items(), 1):
        # Add each contact as a table row
        table.add_row(
            str(i),                    # Convert number to string
            contact['first_name'],     # Access nested dictionary values
            contact['phone'],
            contact['email']
        )

    # Print the completed table to console
    console.print(table)

def add_contact():
    """Add a new contact to the dictionary"""
    # Rich Panel creates a bordered box with title and styling
    # style="bold green" makes the border green and bold
    console.print(Panel("➕ Add New Contact", style="bold green"))

    # Rich Prompt.ask() is like input() but with Rich formatting
    first_name = Prompt.ask("Enter first name").strip()
    if not first_name:
        # Rich markup: [red] makes text red, ❌ is an emoji
        console.print("[red]❌ First name cannot be empty![/red]")
        return

    # Create dictionary key by converting to lowercase for consistency
    key = first_name.lower()

    # Check if contact already exists using 'in' operator
    if key in contacts:
        # f-string with Rich color markup
        console.print(f"[red]❌ {first_name} already exists![/red]")
        return

    # Get additional contact information
    phone = Prompt.ask("Enter phone number").strip()
    email = Prompt.ask("Enter email address").strip()

    # Add new contact to dictionary using key-value assignment
    # Value is a nested dictionary with contact details
    contacts[key] = {"first_name": first_name, "phone": phone, "email": email}

    # Save changes to persistent storage
    save_contacts()

    # Success message with green text and checkmark emoji
    console.print(f"[green]✅ {first_name} added successfully![/green]")

def edit_contact():
    """Edit an existing contact by number or name"""
    console.print(Panel("✏ Edit Contact", style="bold yellow"))
    show_all_contacts()

    # Allow selection by either number (1-6) or name (alice, bob, etc.)
    choice = Prompt.ask("\nEnter the number OR first name to edit").strip()

    # Initialize variables to store found contact
    contact_key = None
    contact = None

    try:
        # Try to convert input to integer (for number selection)
        num = int(choice)
        # Convert dictionary to list of (key, value) pairs for indexing
        contact_list = list(contacts.items())
        # Check if number is in valid range (1 to number of contacts)
        if 1 <= num <= len(contact_list):
            # Get contact by index (subtract 1 since list is 0-based)
            contact_key, contact = contact_list[num - 1]
        else:
            console.print("[red]❌ Invalid number! Please try again.[/red]")
            return
    except ValueError:
        # If int() fails, input wasn't a number - treat as name
        name_key = choice.lower()
        if name_key in contacts:
            contact_key = name_key
            contact = contacts[name_key]
        else:
            console.print("[red]❌ Contact not found![/red]")
            return

    # Create a Rich Panel to display current contact information
    # Uses f-strings with Rich color markup inside the panel
    info_panel = Panel(
        f"Name: [magenta]{contact['first_name']}[/magenta]\n"
        f"Phone: [green]{contact['phone']}[/green]\n"
        f"Email: [blue]{contact['email']}[/blue]",
        title="📋 Current Information",
        style="dim"  # Makes the panel slightly faded/dimmed
    )
    console.print(info_panel)

    # Rich Prompt with default values - shows current value as default
    # User can press Enter to keep current value or type new value
    new_phone = Prompt.ask(f"Enter new phone", default=contact['phone']).strip()
    new_email = Prompt.ask(f"Enter new email", default=contact['email']).strip()

    # Update the contact dictionary with new values
    contact['phone'] = new_phone
    contact['email'] = new_email

    # Save changes to persistent storage
    save_contacts()

    console.print(f"[green]✅ {contact['first_name']} updated successfully![/green]")

def delete_contact():
    """Delete a contact from the dictionary (with confirmation)"""
    console.print(Panel("🗑 Delete Contact", style="bold red"))
    show_all_contacts()

    # Same dual-selection logic as edit_contact function
    choice = Prompt.ask("\nEnter the number OR first name to delete").strip()

    # Find the contact using same logic as edit function
    contact_key = None
    contact = None

    try:
        # Try number selection first
        num = int(choice)
        contact_list = list(contacts.items())
        if 1 <= num <= len(contact_list):
            contact_key, contact = contact_list[num - 1]
        else:
            console.print("[red]❌ Invalid number! Please try again.[/red]")
            return
    except ValueError:
        # Fall back to name selection
        name_key = choice.lower()
        if name_key in contacts:
            contact_key = name_key
            contact = contacts[name_key]
        else:
            console.print("[red]❌ Contact not found![/red]")
            return

    # Store name for confirmation message
    deleted_name = contact['first_name']

    # Rich Prompt with choices validation and default value
    # choices=["y", "n"] restricts input to only these options
    # default="n" means pressing Enter selects "n" (safer default)
    confirm = Prompt.ask(f"Are you sure you want to delete [red]{deleted_name}[/red]?", choices=["y", "n"], default="n")

    if confirm.lower() == "y":
        # Use del keyword to remove dictionary entry
        del contacts[contact_key]

        # Save changes to persistent storage
        save_contacts()

        console.print(f"[red]🗑 {deleted_name} deleted successfully![/red]")
    else:
        console.print("[yellow]❌ Deletion cancelled[/yellow]")

def search_contacts():
    """Search for contacts by partial name match"""
    console.print(Panel("🔍 Search Contacts", style="bold blue"))

    # Get search term and convert to lowercase for case-insensitive search
    search_term = Prompt.ask("Enter partial name to search").strip().lower()

    # Validate that user entered something
    if not search_term:
        console.print("[red]❌ Search term cannot be empty![/red]")
        return

    # Create list to store matching contacts
    found = []

    # Iterate through all contacts and check for matches
    # Use .lower() to make search case-insensitive
    for _, contact in contacts.items():
        if search_term in contact['first_name'].lower():
            found.append(contact)

    # Display results if any contacts were found
    if found:
        # Create Rich table similar to show_all_contacts
        # f-string in title shows search term and count
        table = Table(title=f"🔍 Search Results for '{search_term}' ({len(found)} found)", box=box.ROUNDED)
        table.add_column("#", style="cyan", width=3)
        table.add_column("Name", style="magenta", width=12)
        table.add_column("Phone", style="green", width=14)
        table.add_column("Email", style="blue", width=25)

        # Add matching contacts to table with new numbering (1, 2, 3...)
        for i, contact in enumerate(found, 1):
            table.add_row(
                str(i),
                contact['first_name'],
                contact['phone'],
                contact['email']
            )

        console.print(table)
    else:
        # No matches found
        console.print("[yellow]❌ No contacts found matching your search.[/yellow]")

def show_menu():
    """Display the main menu with Rich formatting"""
    # Create a Rich Text object for the menu title
    menu_text = Text()
    # Add styled text to the Text object
    menu_text.append("📱 SRC.PY Contact Manager 📱", style="bold cyan")

    # Create a Rich Panel (bordered box) containing the menu options
    # Rich color markup: [cyan]text[/cyan] colors just that text
    menu_panel = Panel(
        "[cyan]1.[/cyan] 📞 Show all contacts\n"
        "[cyan]2.[/cyan] ➕ Add new contact\n"
        "[cyan]3.[/cyan] ✏  Edit contact\n"
        "[cyan]4.[/cyan] 🗑  Delete contact\n"
        "[cyan]5.[/cyan] 🔍 Search contacts\n"
        "[cyan]X.[/cyan] 🚪 Exit",
        title=menu_text,           # Use the styled Text object as title
        style="bold white",        # Panel border style
        box=box.ROUNDED,          # Rounded corners for the border
        width=60                  # Fixed width to prevent stretching
    )

    console.print(menu_panel)

def main():
    """Main program loop - handles menu navigation and user interaction"""
    # Rich console.clear() clears the terminal screen for a clean start
    console.clear()

    # Create welcome panel using Rich Panel with styling
    welcome_panel = Panel(
        "🎉 Welcome to SRC.PY - Your Beautiful Contact Manager! 🎉\n"
        "Manage your contacts with style using Rich formatting!",
        style="bold green",    # Green border with bold text
        box=box.ROUNDED,      # Rounded corner borders
        width=80              # Fixed width
    )
    console.print(welcome_panel)

    # Main program loop - continues until user chooses to exit
    while True:
        console.print()  # Add blank line for spacing
        show_menu()

        # Rich Prompt.ask() with validation - only accepts specific choices
        # choices parameter restricts input to valid menu options
        # show_choices=False hides the choice list from prompt
        choice = Prompt.ask(
            "\n[bold cyan]Enter your choice[/bold cyan]",
            choices=["1", "2", "3", "4", "5", "X", "x"],
            show_choices=False
        ).upper()  # Convert to uppercase for consistency

        console.print()  # Add spacing after choice

        # Standard if-elif-else chain for menu navigation
        if choice == "1":
            show_all_contacts()
        elif choice == "2":
            add_contact()
        elif choice == "3":
            edit_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            search_contacts()
        elif choice == "X":
            # Create goodbye panel with different styling
            goodbye_panel = Panel(
                "👋 Thank you for using SRC.PY!\n"
                "Your contacts are safe and sound! 💾",
                style="bold magenta",  # Magenta/purple border
                box=box.ROUNDED,
                width=80
            )
            console.print(goodbye_panel)
            break  # Exit the while loop and end program

# Standard Python idiom - only run main() if this file is executed directly
# (not imported as a module)
if __name__ == "__main__":
    main()