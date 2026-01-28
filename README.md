# SHADOW SELF-ADAPTIVE FIGHTER

An experimental Python fighter game where the opponent AI learns from the player's patterns and adapts its tactics over time. Each round the AI analyzes player actions (movement, attack timing, preferred moves) and adjusts behavior to present a tougher challenge.

## Features
- Self-adaptive enemy AI that learns from player patterns and increases difficulty each round
- Multiple move types and basic combo interactions
- Lightweight, single-file entrypoint for quick testing and iteration

## Technologies Used
- Python 3.10+
- Pygame — game loop, rendering, input and audio (uses `pygame.mixer` for background music)
- pyttsx3 — offline text-to-speech for spoken announcements
- Python standard library: `random`, `collections.Counter` for simple analytics

Note: the prototype uses simple rectangle placeholders for characters and plays `background_music.wav` if present.

## Getting Started

Prerequisites:
- Python 3.10 or newer

Install required libraries

```bash
pip install -r requirements.txt
```

Running the game:

Open a terminal in the project folder (for example, right-click the folder and choose "Open in Terminal"), then run:

```bash
python myy.py
```

If your system uses a different Python executable, call that instead (for example `python3`).

## How the Adaptive AI Works
- The AI observes the player's inputs and actions across rounds (e.g., frequent punches, dodges, predictable movement).
- It updates internal weights or behavior probabilities to counter common player strategies.
- Over successive rounds the opponent becomes more likely to block or punish repeated player actions, forcing the player to vary tactics.

## Controls
- Punch: `P` 
- Kick: `K` 
- Block: `B` 
- Special: `S`
You can also perform moves by clicking the on-screen `Punch`, `Kick`, `Block`, and `Special` buttons with the mouse.


## Development
- Edit the game logic in `myy.py`. Keep AI logic modular so learning rules and tuning parameters are easy to adjust.
- Consider exposing a `--debug` mode to log AI decision data for tuning.


## Gameplay Notes
- Characters and effects are represented by simple rectangles in this prototype — there are no character sprites or bundled screenshots.
- The opponent AI learns from your play patterns (movement and move choices) and adapts each round to become more challenging.


## License

This project is created for educational and academic purposes as part of a university Theory Of Programming Languages (TPL) course. 


## Author

**Maha Sajid Khan**  
BS Computer Science Student
