#!/usr/bin/env python3
"""
Interactive demo showing real state management of the Magic Box
"""

from magic_box import MagicBox
import time


def demo_real_behavior():
    """Demonstrate that the box has real state that persists."""
    print("=== Real Program Behavior Demo ===\n")
    
    # Create a box - it starts closed
    box = MagicBox("Vibe")
    
    # 1. Read label (always works)
    print("Step 1: Read the label")
    box.read_label()
    print()
    
    # 2. Try to read secret while closed (should fail)
    print("Step 2: Try to read secret (box is closed)")
    box.read_secret()
    print()
    
    # 3. Open the box
    print("Step 3: Open the box")
    box.open_box()
    print()
    
    # 4. Now read secret successfully (shows shadowing & temporary moment)
    print("Step 4: Read secret (box is open)")
    box.read_secret()
    print()
    
    # 5. Read secret again - timestamp updates!
    time.sleep(1)
    print("Step 5: Read secret again (notice timestamp changes)")
    box.read_secret()
    print()
    
    # 6. Close the box
    print("Step 6: Close the box")
    box.close_box()
    print()
    
    # 7. Try to read secret again (should fail)
    print("Step 7: Try to read secret (box is closed again)")
    box.read_secret()
    
    print("\n=== Demo Complete ===")
    print("The box maintains real state throughout the program!")


if __name__ == "__main__":
    demo_real_behavior()

