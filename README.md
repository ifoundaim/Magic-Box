# Magic Box 📦

A teaching tool that demonstrates the concept of **scope** and **encapsulation** through a playful metaphor of a box with secrets.

## What It Does

The magic box tells a story in 4 steps:

1. **Public Label** - Shows data that anyone can read
2. **Opening the Box** - Reveals a secret with a fresh timestamp (proves it's created new each time)
3. **Inside vs Outside** - Demonstrates how the same thing can look different depending on where you are
4. **Temporary Moments** - Shows data that only exists during a single moment in time

## Running the Magic Box

### Run Full Demo
```bash
python3 magic_box.py              # Shows complete workflow with state changes
```

### Individual Commands
```bash
python3 magic_box.py label        # Read the box label (always works)
python3 magic_box.py open         # Open the box
python3 magic_box.py close        # Close the box
python3 magic_box.py secret       # Read the secret (only works if box is open)
python3 magic_box.py inside       # Inside vs outside scope demo
python3 magic_box.py moment       # Temporary moment demo
python3 magic_box.py help         # Show available commands
```

### Chain Multiple Commands (State Persists!)
```bash
python3 magic_box.py open secret                  # Open, then read secret
python3 magic_box.py label open secret close      # Multiple commands in order
python3 magic_box.py secret                       # Try to read (fails - closed)
```

**Important**: Each separate program run creates a fresh box. To maintain state, chain commands together in one invocation!

### Interactive Python Demo
```bash
python3 interactive_demo.py       # Shows real state management in action
```

The default run shows all steps in order, demonstrating:
- The difference between public and private data
- Real state management (open/closed)
- How function scope works (inside vs outside)
- Temporal scope (data that exists only during execution)

## Key Learning Points

- **Public data**: The box label is always visible
- **Private data**: The secret can only be read when the box is open
- **State management**: The box tracks whether it's open or closed
- **Function scope**: Variables inside functions have their own world
- **Graceful handling**: Trying to access unavailable data shows a friendly message, never crashes

## How It Works

The `MagicBox` class maintains real state:
- Starts **closed** when created
- `open_box()` changes state to **open**
- `read_secret()` only works when the box is **open**
- `close_box()` changes state back to **closed**
- Each operation provides clear feedback

This teaches the concept of **encapsulation** - the box controls access to its private data (the secret) through its public methods.

## Example Output

### Full Demo Run
```
=== Welcome to the Magic Box ===

Box label: Vibe

Trying to read secret while box is closed:
Secret is not available outside

Box 'Vibe' is now open

Reading secret while box is open:
Box: Vibe — Secret: you're doing great (17:35:18)

Inside label: Inner Vibe
Outside label: Vibe

Moment note: This note only exists right now! ✨
The moment has passed - note is no longer available

Box 'Vibe' is now closed

Trying to read secret after closing:
Secret is not available outside

=== Magic Box session complete ===
```

### Individual Command Examples
```bash
$ python3 magic_box.py secret
Secret is not available outside

$ python3 magic_box.py open
Box 'Vibe' is now open
```

