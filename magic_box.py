#!/usr/bin/env python3
"""
Magic Box - A teaching tool for understanding scope and encapsulation
"""

import sys
from datetime import datetime


class MagicBox:
    """A box with a public label and private secrets inside."""
    
    def __init__(self, label):
        self.label = label  # Public - everyone can read
        self._is_open = False  # Private state - tracks if box is open
        self._secret_message = "you're doing great"  # The secret inside
    
    def read_label(self):
        """Read the box label that everyone can see."""
        print(f"Box label: {self.label}")
    
    def open_box(self):
        """Open the box."""
        if self._is_open:
            print(f"Box '{self.label}' is already open")
        else:
            self._is_open = True
            print(f"Box '{self.label}' is now open")
    
    def close_box(self):
        """Close the box."""
        if not self._is_open:
            print(f"Box '{self.label}' is already closed")
        else:
            self._is_open = False
            print(f"Box '{self.label}' is now closed")
    
    def read_secret(self):
        """Read the secret - only works if box is open."""
        if self._is_open:
            # Demonstrate shadowing with label variable
            label = self.label  # Outer scope
            
            def inside_the_box():
                """Inside scope - label shadows the outer label."""
                label = f"Inner {self.label}"  # Inner scope shadows outer - this variable exists but isn't printed
                timestamp = datetime.now().strftime("%H:%M:%S")
                print(f"Box: {self.label} — Secret: {self._secret_message} ({timestamp})")
            
            # Read the secret inside the box (temporary moment)
            inside_the_box()
            
            # Outside the box - original label unchanged (outer 'label' is still self.label)
            print("Secret is not available outside this moment")
        else:
            print("Secret is not available outside the box")


def show_usage():
    """Show available commands."""
    print("Magic Box Commands:")
    print("  python3 magic_box.py                    - Run all steps (demo mode)")
    print("  python3 magic_box.py label              - Read the box label")
    print("  python3 magic_box.py open               - Open the box")
    print("  python3 magic_box.py close              - Close the box")
    print("  python3 magic_box.py secret             - Read the secret (only works if open)")
    print("  python3 magic_box.py help               - Show this help message")
    print()
    print("Chain multiple commands (state persists):")
    print("  python3 magic_box.py open secret        - Open then read secret")
    print("  python3 magic_box.py label open secret  - Full workflow")


def execute_command(box, command):
    """Execute a single command on the box."""
    command = command.lower()
    
    if command == "label":
        box.read_label()
    elif command == "open":
        box.open_box()
    elif command == "close":
        box.close_box()
    elif command == "secret":
        box.read_secret()
    elif command == "help":
        show_usage()
    else:
        print(f"Unknown command: {command}")
        return False
    return True


def main():
    """Run the magic box demonstration."""
    box = MagicBox("Vibe")
    
    # Check if commands were provided
    if len(sys.argv) > 1:
        commands = sys.argv[1:]
        
        # Execute each command in order
        for i, command in enumerate(commands):
            success = execute_command(box, command)
            if not success:
                print()
                show_usage()
                break
            # Add spacing between commands (but not after the last one)
            if i < len(commands) - 1:
                print()
    else:
        # No command provided - run all steps
        print("=== Welcome to the Magic Box ===\n")
        
        # Step 1: Read the public label
        box.read_label()
        print()
        
        # Step 2: Try to read secret while closed
        box.read_secret()
        print()
        
        # Step 3: Open the box
        box.open_box()
        print()
        
        # Step 4: Read the secret (shows timestamp, shadowing, and temporary moment)
        box.read_secret()
        
        print("\n=== Magic Box session complete ===")


if __name__ == "__main__":
    main()

