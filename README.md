# Chrono-Shaper

**A puzzle game where you don't find the solution—you reprogram it. Use fragments to rewrite the game's core physics and forge your own path.**

---

This project was developed for the **Code with Kiro Hackathon**.

## What is Chrono-Shaper?

Chrono-Shaper is a 2D physics-based puzzle platformer with a revolutionary core mechanic: the player invents their own solutions. Instead of finding a key for a door, the player finds "Fragments" that grant the ability to fundamentally alter the laws of physics in real-time. By activating these Fragments, the player can overcome seemingly impossible challenges in a near-infinite number of ways, limited only by their creativity.

## The Core Mechanic: Kiro-Powered Physics

This project is a testament to the power of Kiro's real-time hook feature. It is the central nervous system of the entire game.

When a player activates a Fragment at a console, they are not triggering a pre-scripted event. They are executing a **Kiro hook** that directly modifies the live Python code of the game engine itself. For example, the "Anti-Gravity" hook changes the global `GRAVITY_CONSTANT` from a positive to a negative value, causing all objects to float. This allows for truly emergent gameplay where the consequences of the player's actions are the direct result of a new physical reality.

## How to Run the Project

To run this game on your local machine, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/anything1234567890/KIRO-CHRONOSHAPER.git
    ```
2.  **Navigate into the project directory:**
    ```bash
    cd KIRO-CHRONOSHAPER
    ```
3.  **Install dependencies** (ensure you have Python 3 installed):
    ```bash
    pip install pygame
    ```
4.  **Run the game:**
    ```bash
    python main.py
    ```

## Built With

*   **Python**
*   **Pygame**
*   **Kiro**

## Video of the prototype
[Click here to watch the demo!](https://youtube.com/shorts/aQ12ox1YBzg)